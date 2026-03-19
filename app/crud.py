from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import Session
from app import models, schemas


def get_customer(db: Session, customer_id: int) -> models.Customer | None:
    return db.query(models.Customer).filter(
        models.Customer.id == customer_id
    ).first()


def get_monthly_usage(
    db: Session, customer_id: int, year: int, month: int
) -> schemas.MonthlyUsageResponse | None:
    customer = get_customer(db, customer_id)
    if not customer:
        return None

    total_mb = db.query(func.sum(models.DataUsageLog.data_used_mb)).filter(
        models.DataUsageLog.customer_id == customer_id,
        func.strftime("%Y", models.DataUsageLog.session_start) == str(year),
        func.strftime("%m", models.DataUsageLog.session_start) == f"{month:02d}",
    ).scalar() or 0.0

    return schemas.MonthlyUsageResponse(
        customer_id=customer_id,
        full_name=customer.full_name,
        year=year,
        month=month,
        total_data_used_mb=round(total_mb, 2),
        total_data_used_gb=round(total_mb / 1024, 4),
    )


def get_billing(
    db: Session, customer_id: int, year: int, month: int
) -> schemas.BillingResponse | None:
    usage = get_monthly_usage(db, customer_id, year, month)
    if not usage:
        return None

    customer = get_customer(db, customer_id)
    plan = customer.plan

    extra_data_gb = max(0.0, usage.total_data_used_gb - plan.data_limit_gb)
    extra_charges = round(extra_data_gb * plan.price_per_gb, 2)
    total_bill = round(plan.monthly_fee + extra_charges, 2)

    return schemas.BillingResponse(
        customer_id=customer_id,
        full_name=customer.full_name,
        plan_name=plan.name,
        monthly_fee=plan.monthly_fee,
        data_limit_gb=plan.data_limit_gb,
        total_data_used_gb=usage.total_data_used_gb,
        extra_data_gb=round(extra_data_gb, 4),
        extra_charges=extra_charges,
        total_bill=total_bill,
    )