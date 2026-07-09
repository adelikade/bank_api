import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.account_crud import AccountCrudDb as Account

@pytest.mark.api
class TestTopUpDeposit:
    @pytest.mark.parametrize(
        "amount",
        [
            1000,
            9000
        ],
    )
    def test_fund_deposit_valid(self, db_session: Session, api_manager, create_user_request, account, amount):
        response = api_manager.user_steps.fund_deposit(account.id, amount, create_user_request)

        assert response.id == account.id
        assert response.balance == amount

        account_from_db = Account.get_account_by_id(db_session, response.id)
        assert account_from_db.id == response.id, 'Id аккаунта нет в бд'
        assert account_from_db.balance == response.balance, 'Баланс в бд не соответсвует сумме пополнения счета'

    @pytest.mark.parametrize(
        "amount",
        [
            999,
            9001
        ],
    )
    def test_fund_deposit_invalid(self, db_session: Session, api_manager, create_user_request, account, amount):
        response = api_manager.user_steps.fund_invalid_deposit(account.id, amount, create_user_request)

        assert "Amount must be between 1000 and 9000" in response.text

        account_from_db = Account.get_account_by_id(db_session, account.id)
        assert account_from_db.balance == 0, 'Баланс изменился, хотя операция не прошла'


