from pydantic import BaseModel, Field
class TransactionInput(BaseModel):
    amount: float=Field(gt=0)
    merchant_category: str
    transaction_hour: int=Field(ge=0,le=23)
    transactions_last_hour: int=Field(ge=0)
    new_device: int=Field(ge=0,le=1)
    device_change_frequency: int=Field(ge=0)
    location_change: int=Field(ge=0,le=1)
    country_change: int=Field(ge=0,le=1)
    account_age_days: int=Field(ge=0)
    prior_chargebacks: int=Field(ge=0)
    customer_avg_amount: float=Field(ge=0)
class InvestigationInput(BaseModel):
    transaction_id: str
    analyst: str='demo-analyst'
class AgentChatInput(BaseModel):
    transaction_id: str
    question: str='Investigate this transaction'
class ApprovalInput(BaseModel):
    approved_by: str='demo-reviewer'
