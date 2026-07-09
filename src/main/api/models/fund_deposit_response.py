from src.main.api.models.base_model import BaseModel

class FundDepositResponse(BaseModel):
    id: int
    balance: float