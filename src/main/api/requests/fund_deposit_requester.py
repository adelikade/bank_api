from http import HTTPStatus

import requests
from requests import Response

from src.main.api.models.fund_deposit_request import FundDepositRequest
from src.main.api.models.fund_deposit_response import FundDepositResponse
from src.main.api.requests.requester import Requester


class FundDepositRequester(Requester):
    def post(self, fund_deposit_request: FundDepositRequest) -> FundDepositResponse | Response:
        url = f"{self.base_url}/account/deposit"
        response = requests.post(
            url=url,
            json=fund_deposit_request.model_dump(),
            headers=self.headers,
        )
        self.response_specs(response)
        if response.status_code in [HTTPStatus.OK, HTTPStatus.CREATED]:
            return FundDepositResponse(**response.json())
        return response