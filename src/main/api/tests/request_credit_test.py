import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrudDb as Credit


@pytest.mark.api
class TestRequestCredit:
    @pytest.mark.parametrize(
        "amount",
        [
            5000,
            15000
        ],
    )
    def test_request_credit_valid(self, db_session: Session, api_manager, create_credit_user_request, credit_account, amount):
        response = api_manager.user_steps.request_credit(
            credit_account.id,
            amount,
            12,
            create_credit_user_request
        )
        assert response.amount == amount
        assert response.balance == amount

        credit_from_db = Credit.get_credit_by_id(db_session, response.creditId)
        assert credit_from_db is not None, 'Кредит не найден в бд'
        assert credit_from_db.amount == response.amount, f"Сумма одобренного кредита({response.amount}) не совпадает с бд({credit_from_db.amount})"
        assert credit_from_db.balance == -response.amount, f"Сумма долга по кредиту({-response.amount}) не совпадает с бд({credit_from_db.balance})"

    @pytest.mark.parametrize(
        "amount",
        [
            4999,
            15001
        ],
    )
    def test_request_credit_invalid(self, db_session: Session, api_manager, create_credit_user_request, credit_account, amount):
        response = api_manager.user_steps.request_credit_invalid(
            credit_account.id,
            amount,
            12,
            create_credit_user_request
        )

        assert "Amount must be between 5000 and 15000" in response.text

        credit_from_db = Credit.get_credit_by_account_id(db_session, credit_account.id)
        assert credit_from_db is None, 'Кредит создался в БД, ошибка'
