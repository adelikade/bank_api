import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.transaction_crud import TransactionCrudDb as Transaction


@pytest.mark.api
class TestTransferBetweenAccounts:
    @pytest.mark.parametrize(
        "amount",
        [
            500,
            10000
        ],
    )
    def test_transfer_between_accounts_valid(self, db_session: Session, api_manager, create_user_request, two_accounts, amount):

        response = api_manager.user_steps.transfer_between_accounts(
        two_accounts[0].id,
        two_accounts[1].id,
        amount,
        create_user_request
    )

        assert response.fromAccountIdBalance == 18000 - amount

        transaction_from_db = Transaction.get_transaction_by_from_account_id_and_amount(db_session, two_accounts[0].id, amount)
        assert transaction_from_db is not None, 'Транзакция не найдена в бд'
        assert transaction_from_db.from_account_id == two_accounts[0].id, 'Счет отправления не совпадает со счетом в бд'
        assert transaction_from_db.to_account_id == two_accounts[1].id, 'Счет получения не совпадает со счетом в бд'
        assert transaction_from_db.amount == amount, f'Сумма транзакции {transaction_from_db.amount} не равна {amount}'


    @pytest.mark.parametrize(
        "amount",
        [
            499,
            10001
        ],
    )
    def test_transfer_between_accounts_invalid(self, db_session: Session, api_manager, create_user_request, two_accounts, amount):
        response = api_manager.user_steps.transfer_between_accounts_invalid(
            two_accounts[0].id,
            two_accounts[1].id,
            amount,
            create_user_request
        )

        assert "Amount must be between 500 and 10000" in response.text

        transaction_from_db = Transaction.get_transaction_by_from_account_id_and_amount(db_session, two_accounts[0].id, amount)
        assert transaction_from_db is None, 'Транзакция создалась, ошибка'



