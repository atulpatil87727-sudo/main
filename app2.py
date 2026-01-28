from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import redis

from database import get_db
from models import Transaction

app = FastAPI(title="SentinelStream Fraud Detection")

# Redis connection (Memurai)
redis_client = redis.Redis(
    host="127.0.0.1",
    port=6379,
    decode_responses=True
)

THRESHOLD = 10000

# Request model
class TransactionCreate(BaseModel):
    user_id: str
    amount: int

# Response model
class TransactionResponse(BaseModel):
    id: int
    user_id: str
    amount: int
    status: str

# -------------------------
# POST: Create Transaction
# -------------------------
@app.post("/transaction", response_model=TransactionResponse)
async def create_transaction(
    data: TransactionCreate,
    db: AsyncSession = Depends(get_db)
):
    # Check Redis cache
    cached_status = redis_client.get(data.user_id)

    if cached_status:
        status = cached_status
    else:
        status = "SUSPICIOUS" if data.amount > THRESHOLD else "NORMAL"
        redis_client.setex(data.user_id, 60, status)  # cache for 60 seconds

    transaction = Transaction(
        user_id=data.user_id,
        amount=data.amount,
        status=status
    )

    db.add(transaction)
    await db.commit()
    await db.refresh(transaction)

    return transaction

# -------------------------
# GET: Fetch All Transactions
# -------------------------
@app.get("/transactions", response_model=list[TransactionResponse])
async def get_transactions(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Transaction))
    transactions = result.scalars().all()
    return transactions

# -------------------------
# Health Check
# -------------------------
@app.get("/health")
def health():
    return {"status": "OK"}
