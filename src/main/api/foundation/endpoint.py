from dataclasses import dataclass
from enum import Enum
from typing import Optional, Type

from src.main.api.models.base_model import BaseModel
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.fund_deposit_request import FundDepositRequest
from src.main.api.models.fund_deposit_response import FundDepositResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.repay_credit_response import RepayCreditResponse
from src.main.api.models.request_credit_request import RequestCreditRequest
from src.main.api.models.request_credit_response import RequestCreditResponse
from src.main.api.models.transfer_between_accounts_request import TransferBetweenAccountsRequest
from src.main.api.models.transfer_between_accounts_response import TransferBetweenAccountsResponse


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]


class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model=CreateUserRequest,
        url="/admin/create",
        response_model=CreateUserResponse
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model=None,
        url="/admin/users",
        response_model=None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model=LoginUserRequest,
        url="/auth/token/login",
        response_model=LoginUserResponse
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model=None,
        url="/account/create",
        response_model=CreateAccountResponse
    )

    FUND_DEPOSIT = EndpointConfiguration(
        request_model= FundDepositRequest,
        url="/account/deposit",
        response_model=FundDepositResponse
    )

    TRANSFER_BETWEEN_ACCOUNTS = EndpointConfiguration(
        request_model= TransferBetweenAccountsRequest,
        url="/account/transfer",
        response_model=TransferBetweenAccountsResponse
    )

    REQUEST_CREDIT = EndpointConfiguration(
        request_model= RequestCreditRequest,
        url="/credit/request",
        response_model=RequestCreditResponse
    )

    REPAY_CREDIT = EndpointConfiguration(
        request_model=RepayCreditRequest,
        url="/credit/repay",
        response_model=RepayCreditResponse
    )