import pytest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.create_credit_user_request import CreateCreditUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.login_user_request import LoginUserRequest


@pytest.fixture
def admin_login_request():
    return LoginUserRequest(username="admin", password="123456")

@pytest.fixture
def create_user_request(api_manager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request

@pytest.fixture
def create_credit_user_request(api_manager):
    credit_user_request = RandomModelGenerator.generate(CreateCreditUserRequest)
    api_manager.admin_steps.create_credit_user(credit_user_request)
    return credit_user_request

@pytest.fixture
def account(api_manager, create_user_request):
    return api_manager.user_steps.create_account(create_user_request)

@pytest.fixture
def credit_account(api_manager, create_credit_user_request):
    return api_manager.user_steps.create_account(create_credit_user_request)

@pytest.fixture
def two_accounts(api_manager, create_user_request):
    account_1 = api_manager.user_steps.create_account(create_user_request)
    account_2 = api_manager.user_steps.create_account(create_user_request)
    api_manager.user_steps.fund_deposit(account_1.id, 9000, create_user_request)
    api_manager.user_steps.fund_deposit(account_1.id, 9000, create_user_request)
    return account_1, account_2

@pytest.fixture
def credit(api_manager, create_credit_user_request, credit_account):
    response = api_manager.user_steps.request_credit(
        credit_account.id,
        15000,
        12,
        create_credit_user_request
    )
    return response
