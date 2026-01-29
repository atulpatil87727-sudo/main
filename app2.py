from fastapi import FastAPI, Depends
from sqlalchemy.ext.asyncio import AsyncSession
import redis

from database import get_db
from models import Transaction
from ml.rules_engine import apply_rules
from ml.model import get_risk_score

app = FastAPI(title="SentinelStream Fraud Detection - Week 3")

redis_client = redis.Redis(
    host="127.0.0.1",
    port=6379,
    decode_responses=True
)

@app.post("/transaction")
async def create_transaction(
    user_id: str,
    amount: int,
    db: AsyncSession = Depends(get_db)
):
    # Rule Engine
    rule_status = apply_rules(amount)

    # ML Risk Score
    risk_score = get_risk_score(amount)

    # Final decision
    if risk_score > 0.7 or rule_status == "SUSPICIOUS":
        final_status = "HIGH_RISK"
    else:
        final_status = "NORMAL"

    # Cache risk in Redis
    redis_client.setex(user_id, 60, final_status)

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
        "risk_score": risk_score
    }

@app.get("/health")
def health():
    return {"status": "OK"}
