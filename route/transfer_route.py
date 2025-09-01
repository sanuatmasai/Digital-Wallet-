from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field, validator
from datetime import datetime, timezone

from database import get_db
from model import User, Transaction

router = APIRouter(
    prefix="/transfer",
    tags=["Transfer"]
)

# -----------------------------
# Schemas
# -----------------------------
class TransferSchema(BaseModel):
    sender_id: int = Field(..., description="ID of the user sending money")
    recipient_id: int = Field(..., description="ID of the user receiving money")
    amount: float = Field(..., gt=0, description="Amount to transfer")
    description: str | None = None

    @validator("recipient_id")
    def sender_and_recipient_must_differ(cls, recipient_id, values):
        if "sender_id" in values and recipient_id == values["sender_id"]:
            raise ValueError("Sender and recipient cannot be the same")
        return recipient_id


class TransferResponse(BaseModel):
    transfer_id: int
    sender_user_id: int
    recipient_user_id: int
    amount: float
    description: str | None
    status: str
    created_at: datetime


# -----------------------------
# POST /transfer
# -----------------------------
@router.post("/", summary="Transfer money between users", response_model=TransferResponse)
def transfer_money(payload: TransferSchema, db: Session = Depends(get_db)):
    sender = db.query(User).filter(User.id == payload.sender_id).first()
    recipient = db.query(User).filter(User.id == payload.recipient_id).first()

    if not sender:
        raise HTTPException(status_code=404, detail="Sender not found")
    if not recipient:
        raise HTTPException(status_code=404, detail="Recipient not found")
    if sender.balance < payload.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")

    # Deduct & Add balance
    sender.balance -= payload.amount
    recipient.balance += payload.amount

    # Create transaction record
    transaction = Transaction(
        amount=payload.amount,
        transaction_type="transfer",
        description=payload.description or f"Transfer from {sender.username} to {recipient.username}",
        created_at=datetime.now(timezone.utc),
        user_id=sender.id,
        reciepient_user_id=recipient.id
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    return TransferResponse(
        transfer_id=transaction.id,
        sender_user_id=transaction.user_id,
        recipient_user_id=transaction.reciepient_user_id,
        amount=transaction.amount,
        description=transaction.description,
        status="completed",
        created_at=transaction.created_at
    )


# -----------------------------
# GET /transfer/{transfer_id}
# -----------------------------
@router.get("/{transfer_id}", summary="Get transfer details", response_model=TransferResponse)
def get_transfer(transfer_id: int, db: Session = Depends(get_db)):
    transaction = db.query(Transaction).filter(Transaction.id == transfer_id).first()
    if not transaction:
        raise HTTPException(status_code=404, detail="Transfer not found")

    return TransferResponse(
        transfer_id=transaction.id,
        sender_user_id=transaction.user_id,
        recipient_user_id=transaction.reciepient_user_id,
        amount=transaction.amount,
        description=transaction.description,
        status="completed",
        created_at=transaction.created_at
    )
