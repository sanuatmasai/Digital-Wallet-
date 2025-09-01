from fastapi import APIRouter, Depends, HTTPException
from custom_exception import CustomException
from database import get_db
from schema.user_schema import UserCreate, UserUpdate
from service.user_service import add_user, update_users, get_user_by_id

router = APIRouter(prefix="/users", tags=["user"])

@router.post("")
def create_user(user: UserCreate, db=Depends(get_db)):
    try:
        return add_user(user, db)
    except Exception as e:
        print(str(e))
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=400, detail="something went wrong")

@router.put("/{user_id}")
def update_user(user_id: int, user: UserUpdate, db=Depends(get_db)):
    try:
        return update_users(user_id, user, db)
    except Exception as e:
        print(str(e))
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=400, detail="something went wrong")

@router.get("/{user_id}")
def update_user(user_id: int, db=Depends(get_db)):
    try:
        return get_user_by_id(user_id, db)
    except Exception as e:
        print(str(e))
        if isinstance(e, HTTPException):
            raise e
        raise HTTPException(status_code=400, detail="something went wrong")