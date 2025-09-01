from fastapi import APIRouter, Depends, HTTPException

from custom_exception import CustomException
from database import get_db
from schema.wallet_schema import WalletAdd, TransactionCreate
from service.transaction_service import create_new_transaction
from service.wallet_service import add_wallet, withdraw_from_wallet

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.post("")
def create_transaction(transaction: TransactionCreate, db= Depends(get_db)):
    try:
        return create_new_transaction(transaction, db)
    except Exception as e:
        print(str(e))
        if isinstance(e, CustomException):
            raise HTTPException(status_code=e.status_code, detail=e.detail)
        raise HTTPException(status_code=400, detail="something went wrong")