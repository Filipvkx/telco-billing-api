from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas
from app.database import get_db

router = APIRouter(prefix="/billing", tags=["Billing"])


@router.get("/{customer_id}/usage", response_model=schemas.MonthlyUsageResponse)
def get_monthly_usage(
    customer_id: int, year: int, month: int, db: Session = Depends(get_db)
):
    result = crud.get_monthly_usage(db, customer_id, year, month)
    if not result:
        raise HTTPException(status_code=404, detail="Customer not found")
    return result


@router.get("/{customer_id}/bill", response_model=schemas.BillingResponse)
def get_bill(
    customer_id: int, year: int, month: int, db: Session = Depends(get_db)
):
    result = crud.get_billing(db, customer_id, year, month)
    if not result:
        raise HTTPException(status_code=404, detail="Customer not found")
    return result