from sqlalchemy.orm import Session
from src.main.api.db.models.transaction_table import Transaction


class TransactionCrudDb:
    @staticmethod
    def get_transaction_by_from_account_id_and_amount(db: Session, from_account_id: int, amount: float) -> Transaction | None:
        return db.query(Transaction).filter_by(from_account_id=from_account_id, amount=amount).first()