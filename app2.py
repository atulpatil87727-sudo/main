from fastapi import FastAPI, Depends, Header, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import redis
import os

from database import get_db
from models import Transaction
from ml.rules_engine import apply_rules
from ml.model import get_risk_score

# -------------------------------------------------
# App Configuration
# -------------------------------------------------
app = FastAPI(
    title="SentinelStream",
    description="Real-time fraud detection using rules and ML risk scoring",
    version="1.0.0"
)

# -------------------------------------------------
# Environment & Redis
# -------------------------------------------------
API_KEY = os.getenv("API_KEY", "secret123")

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "127.0.0.1"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

# -------------------------------------------------
# API Key Security
# -------------------------------------------------
def verify_api_key(x_api_key: str = Header(..., description="API Key for authorization")):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

# -------------------------------------------------
# Transaction Endpoint
# -------------------------------------------------
@app.post(
    "/transaction",
    tags=["Fraud Evaluation"],
    summary="Evaluate transaction fraud risk"
)
async def create_transaction(
    user_id: str,
    amount: int,
    db: AsyncSession = Depends(get_db),
    _: str = Depends(verify_api_key)
):
    # Rule Engine
    rule_status = apply_rules(amount)

    # ML Risk
    risk_score = float(get_risk_score(amount))

    # Final Decision
    if risk_score > 0.7 or rule_status == "SUSPICIOUS":
        final_status = "HIGH_RISK"
    else:
        final_status = "NORMAL"

    # Cache Result
    redis_client.setex(user_id, 60, final_status)

    # Store in DB
    transaction = Transaction(
        user_id=user_id,
        amount=amount,
        status=final_status,
        risk_score=risk_score
    )

    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)

    return {
    "user_id": user_id,
    "amount": amount,
    "status": final_status,
    "risk_score": risk_score,
    "message": "Transaction processed successfully"
}


# -------------------------------------------------
# Health Check
# -------------------------------------------------
@app.get(
    "/health",
    tags=["System"],
    summary="Service health check"
)
def health():
    return {
        "service": "SentinelStream",
        "status": "OK"
    }
