from custom_exception import CustomException
from model import User
from schema.user_schema import UserCreate, UserUpdate


def get_user_by_id(user_id: int, db):
    user_in_db = db.query(User).filter(User.id == user_id).first()
    if user_in_db is None:
        raise CustomException(status_code=404, detail="user not found")
    return user_in_db

def add_user(user: UserCreate, db):
    user_in_db = User(**user.model_dump())
    db.add(user_in_db)
    db.commit()
    db.refresh(user_in_db)
    return user_in_db

def update_users(user_id: int, user: UserUpdate, db):
    user_in_db = get_user_by_id(user_id, db)

    if user.phone_number:
        user_in_db.phone_number = user.phone_number
    if user.username:
        user_in_db.username = user.username

    db.commit()
    db.refresh(user_in_db)
    return user_in_db

