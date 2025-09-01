from custom_exception import CustomException
from model import Transaction
from schema.wallet_schema import WalletAdd, TransactionResponse
from service.user_service import get_user_by_id



def add_wallet(user_id:int, wallet: WalletAdd, db):
    user_from_db = get_user_by_id(user_id, db)
    user_from_db.balance += wallet.amount

    transaction = Transaction(
        amount=wallet.amount,
        description=wallet.description,
        transaction_type = 'CREDIT',
        reciepient_user_id=user_from_db.id
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    db.add(user_from_db)
    db.commit()
    db.refresh(user_from_db)

    transaction_response = TransactionResponse.from_orm(transaction)
    transaction_response.new_balance = user_from_db.balance

    return transaction_response


def withdraw_from_wallet(user_id:int, wallet: WalletAdd, db):
    user_from_db = get_user_by_id(user_id, db)

    if user_from_db.balance < wallet.amount:
        raise CustomException(status_code=400, detail="Insufficient balance")
    user_from_db.balance -= wallet.amount

    transaction = Transaction(
        amount=wallet.amount,
        description=wallet.description,
        transaction_type = 'DEBIT',
        reciepient_user_id=user_from_db.id
    )

    db.add(transaction)
    db.commit()
    db.refresh(transaction)

    db.add(user_from_db)
    db.commit()
    db.refresh(user_from_db)

    transaction_response = TransactionResponse.from_orm(transaction)
    transaction_response.new_balance = user_from_db.balance

    return transaction_response




