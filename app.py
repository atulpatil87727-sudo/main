from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from typing import List

# Create FastAPI app
app = FastAPI(title="SentinelStream - Week 1 Prototype")

# ---------- ROOT ENDPOINT ----------
@app.get("/")
async def root():
    return {
        "message": "SentinelStream API is running",
        "status": "OK"
    }

# ---------- DATA MODEL ----------
class Transaction(BaseModel):
    transaction_id: str
    amount: float
    currency: str
    timestamp: datetime

# ---------- IN-MEMORY STORAGE ----------
transactions: List[dict] = []

# Fraud rule threshold (Week-1 simple rule)
FRAUD_THRESHOLD = 10000.0

# ---------- CREATE TRANSACTION ----------
@app.post("/transactions/")
async def receive_transaction(tx: Transaction):
    status = "OK"
    if tx.amount > FRAUD_THRESHOLD:
        status = "SUSPICIOUS"

    record = {
        "transaction_id": tx.transaction_id,
        "amount": tx.amount,
        "currency": tx.currency,
        "timestamp": tx.timestamp.isoformat(),
        "status": status,
    }

    transactions.append(record)

    return {
        "message": "Transaction received successfully",
        "fraud_status": status
    }

# ---------- LIST TRANSACTIONS ----------
@app.get("/transactions/")
async def list_transactions():
    return {
        "count": len(transactions),
        "transactions": transactions
    }


# -------------------------------
# DELETE: Remove Transaction by ID
# -------------------------------

@app.delete("/transactions/{transaction_id}")
async def delete_transaction(transaction_id: str):
    for tx in transactions:
        if tx["transaction_id"] == transaction_id:
            transactions.remove(tx)
            return {
                "message": "Transaction deleted successfully",
                "transaction_id": transaction_id
            }

    return {
        "message": "Transaction not found",
        "transaction_id": transaction_id
    }

# ---------- HEALTH CHECK ----------
@app.get("/health/")
async def health_check():
    return {
        "service": "SentinelStream",
        "status": "alive",
        "time": datetime.utcnow().isoformat()
    }
