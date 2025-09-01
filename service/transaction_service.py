from http.client import HTTPException

from custom_exception import CustomException
from model import Transaction
from schema.wallet_schema import TransactionCreate, TransactionResponse
from service.user_service import get_user_by_id


def create_new_transaction(transaction: TransactionCreate, db):
    values = ["CREDIT", "DEBIT"]
    if not (transaction.transaction_type == "CREDIT" or transaction.transaction_type == "DEBIT"):
        raise CustomException("Transaction type must be CREDIT or DEBIT")

    user_from_db = get_user_by_id(transaction.user_id, db)
    if transaction.transaction_type == "CREDIT":
        user_from_db.amount += transaction.amount
    elif transaction.transaction_type == "DEBIT":
        user_from_db.amount -= transaction.amount

    transaction = Transaction(**transaction.model_dump())

    try:
        db.add(user_from_db)
        db.commit()
        db.refresh(user_from_db)

        db.add(transaction)
        db.commit()
        db.refresh(transaction)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail="something went wrong")
    return transaction

def get_transaction_by_id(transaction_id: int, db):
    transaction_in_db = db.query(Transaction).filter(Transaction.id == transaction_id).first()
    if not transaction_in_db:
        raise CustomException("Transaction not found")

    transaction_response = TransactionResponse.from_orm(transaction_in_db)
    return transaction_response
