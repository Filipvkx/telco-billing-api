from datetime import datetime
from sqlalchemy import Float, ForeignKey, Integer, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database import Base


class TariffPlan(Base):
    __tablename__ = "tariff_plans"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    monthly_fee: Mapped[float] = mapped_column(Float, nullable=False)
    data_limit_gb: Mapped[float] = mapped_column(Float, nullable=False)
    price_per_gb: Mapped[float] = mapped_column(Float, nullable=False)

    customers: Mapped[list["Customer"]] = relationship(
        "Customer", back_populates="plan"
    )


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(200), nullable=False, unique=True)
    plan_id: Mapped[int] = mapped_column(Integer, ForeignKey("tariff_plans.id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    plan: Mapped["TariffPlan"] = relationship("TariffPlan", back_populates="customers")
    usage_logs: Mapped[list["DataUsageLog"]] = relationship(
        "DataUsageLog", back_populates="customer"
    )


class DataUsageLog(Base):
    __tablename__ = "data_usage_logs"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    customer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("customers.id"), nullable=False
    )
    session_start: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    session_end: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    data_used_mb: Mapped[float] = mapped_column(Float, nullable=False)

    customer: Mapped["Customer"] = relationship(
        "Customer", back_populates="usage_logs"
    )