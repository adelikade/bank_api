from src.main.api.models.base_model import BaseModel


class FundDepositRequest(BaseModel):
    accountId: int
    amount: float