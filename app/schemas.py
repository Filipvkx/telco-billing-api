from datetime import datetime
from pydantic import BaseModel, EmailStr


class TariffPlanResponse(BaseModel):
    id: int
    name: str
    monthly_fee: float
    data_limit_gb: float
    price_per_gb: float

    model_config = {"from_attributes": True}


class CustomerCreate(BaseModel):
    full_name: str
    email: EmailStr
    plan_id: int


class CustomerResponse(BaseModel):
    id: int
    full_name: str
    email: str
    plan_id: int
    created_at: datetime
    plan: TariffPlanResponse

    model_config = {"from_attributes": True}


class DataUsageLogResponse(BaseModel):
    id: int
    customer_id: int
    session_start: datetime
    session_end: datetime
    data_used_mb: float

    model_config = {"from_attributes": True}


class MonthlyUsageResponse(BaseModel):
    customer_id: int
    full_name: str
    year: int
    month: int
    total_data_used_mb: float
    total_data_used_gb: float


class BillingResponse(BaseModel):
    customer_id: int
    full_name: str
    plan_name: str
    monthly_fee: float
    data_limit_gb: float
    total_data_used_gb: float
    extra_data_gb: float
    extra_charges: float
    total_bill: float