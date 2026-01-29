from sqlalchemy import Column, Integer, String, Float
from database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    amount = Column(Integer)
    status = Column(String)
    risk_score = Column(Float)   # ✅ REQUIRED FOR WEEK 3
