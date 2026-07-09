import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestRepayCredit:
    def test_repay_credit_valid(self, db_session: Session, api_manager, create_credit_user_request, credit_account, credit):
        response = api_manager.user_steps.repay_credit(
            credit.creditId,
            credit_account.id,
            credit.amount,
            create_credit_user_request
        )

        assert response.amountDeposited == credit.amount

        repay_credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert repay_credit_from_db is not None, 'Кредит не найден в бд'
        assert repay_credit_from_db.balance == 0, f"Кредит не погашен"


    def test_repay_credit_invalid(self, db_session: Session, api_manager, create_credit_user_request, credit_account, credit):
        response = api_manager.user_steps.repay_credit_invalid(
            credit.creditId,
            credit_account.id,
            credit.amount - 1000,
            create_credit_user_request
        )

        assert f"The amount is not enough. Credit balance: -{credit.amount}" in response.text

        repay_credit_from_db = Credit.get_credit_by_id(db_session, credit.creditId)
        assert repay_credit_from_db.balance == -credit.amount, f'Баланс изменился ({repay_credit_from_db.balance}), хотя погашение не прошло'
