from typing import Optional
from pydantic import BaseModel, Field, EmailStr


class WalletAdd(BaseModel):
    amount: float
    description: str

class TransactionCreate(BaseModel):
    user_id: int
    transaction_type: str
    amount: float
    description: str



class TransactionResponse(BaseModel):
    id: int
    amount: float
    transaction_type: str
    reciepient_user_id: int
    new_balance: Optional[float] = Field(None)


    class Config:
        from_attributes=True