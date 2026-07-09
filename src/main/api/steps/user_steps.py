from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.fund_deposit_request import FundDepositRequest
from src.main.api.models.repay_credit_request import RepayCreditRequest
from src.main.api.models.request_credit_request import RequestCreditRequest
from src.main.api.models.transfer_between_accounts_request import TransferBetweenAccountsRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def fund_deposit(self, accountId: int, amount: int, create_user_request: CreateUserRequest):
        deposit_request = FundDepositRequest(
            accountId=accountId,
            amount=amount,
        )
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.FUND_DEPOSIT,
            ResponseSpecs.request_ok()
        ).post(deposit_request)
        return response

    def fund_invalid_deposit(self, accountId: int, amount: int, create_user_request: CreateUserRequest):
        deposit_request = FundDepositRequest(
            accountId=accountId,
            amount=amount,
        )
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.FUND_DEPOSIT,
            ResponseSpecs.request_bad()
        ).post(deposit_request)
        return response

    def transfer_between_accounts(self, from_account_id: int, to_account_id: int, amount: int, create_user_request: CreateUserRequest):
        transfer_request = TransferBetweenAccountsRequest(
            fromAccountId=from_account_id,
            toAccountId=to_account_id,
            amount=amount
        )
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.TRANSFER_BETWEEN_ACCOUNTS,
            ResponseSpecs.request_ok()
        ).post(transfer_request)
        return response

    def transfer_between_accounts_invalid(self, from_account_id: int, to_account_id: int, amount: int, create_user_request: CreateUserRequest):
        transfer_request = TransferBetweenAccountsRequest(
            fromAccountId=from_account_id,
            toAccountId=to_account_id,
            amount=amount
        )
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            ),
            Endpoint.TRANSFER_BETWEEN_ACCOUNTS,
            ResponseSpecs.request_bad()
        ).post(transfer_request)
        return response

    def request_credit(self, accountId: int, amount: int, termMonths: int, create_credit_user_request: CreateUserRequest):
        credit_request = RequestCreditRequest(
            accountId=accountId,
            amount=amount,
            termMonths=termMonths
        )
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_credit_user_request.username,
                password=create_credit_user_request.password
            ),
            Endpoint.REQUEST_CREDIT,
            ResponseSpecs.request_created()
        ).post(credit_request)
        return response

    def request_credit_invalid(self, accountId: int, amount: int, termMonths: int, create_credit_user_request: CreateUserRequest):
        credit_request = RequestCreditRequest(
            accountId=accountId,
            amount=amount,
            termMonths=termMonths
        )
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_credit_user_request.username,
                password=create_credit_user_request.password
            ),
            Endpoint.REQUEST_CREDIT,
            ResponseSpecs.request_bad()
        ).post(credit_request)
        return response

    def repay_credit(self, creditId: int, accountId: int, amount: int, create_credit_user_request: CreateUserRequest):
        repay_credit_request = RepayCreditRequest(
            creditId=creditId,
            accountId=accountId,
            amount=amount,
        )
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(
                username=create_credit_user_request.username,
                password=create_credit_user_request.password
            ),
            Endpoint.REPAY_CREDIT,
            ResponseSpecs.request_ok()
        ).post(repay_credit_request)
        return response

    def repay_credit_invalid(self, creditId: int, accountId: int, amount: int, create_credit_user_request: CreateUserRequest):
        repay_credit_request = RepayCreditRequest(
            creditId=creditId,
            accountId=accountId,
            amount=amount
        )
        response = CrudRequester(
            RequestSpecs.auth_headers(
                username=create_credit_user_request.username,
                password=create_credit_user_request.password
            ),
            Endpoint.REPAY_CREDIT,
            ResponseSpecs.request_unprocessable()
        ).post(repay_credit_request)
        return response
