from fastapi import APIRouter, Depends, HTTPException

from custom_exception import CustomException
from database import get_db
from schema.wallet_schema import WalletAdd
from service.wallet_service import add_wallet, withdraw_from_wallet

router = APIRouter(prefix="/wallet", tags=["Wallet"])

@router.post("/{user_id}")
def create_wallet(user_id: int, user: WalletAdd, db = Depends(get_db)):
    try:
        return add_wallet(user_id, user, db)
    except Exception as e:
        print(str(e))
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=400, detail="something went wrong")

@router.post("/{user_id}/withdraw")
def withdraw_wallet(user_id: int, user: WalletAdd, db = Depends(get_db)):
    try:
        return withdraw_from_wallet(user_id, user, db)
    except Exception as e:
        print(str(e))
        if isinstance(e, CustomException):
            raise HTTPException(status_code=e.status_code, detail=e.detail)
        raise HTTPException(status_code=400, detail="something went wrong")
