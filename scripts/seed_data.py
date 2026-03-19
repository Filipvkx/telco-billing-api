import random
import sys
import os
from datetime import datetime, timedelta
from faker import Faker

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, engine
from app import models

models.Base.metadata.create_all(bind=engine)

fake = Faker("pl_PL")

TARIFF_PLANS = [
    {"name": "Basic 10GB", "monthly_fee": 29.99, "data_limit_gb": 10, "price_per_gb": 5.00},
    {"name": "Standard 50GB", "monthly_fee": 49.99, "data_limit_gb": 50, "price_per_gb": 3.50},
    {"name": "Premium 100GB", "monthly_fee": 79.99, "data_limit_gb": 100, "price_per_gb": 2.00},
    {"name": "Unlimited", "monthly_fee": 99.99, "data_limit_gb": 999, "price_per_gb": 0.00},
]


def seed_tariff_plans(db):
    plans = []
    for plan_data in TARIFF_PLANS:
        plan = models.TariffPlan(**plan_data)
        db.add(plan)
        plans.append(plan)
    db.commit()
    for plan in plans:
        db.refresh(plan)
    return plans


def seed_customers(db, plans, count: int = 20):
    customers = []
    for _ in range(count):
        customer = models.Customer(
            full_name=fake.name(),
            email=fake.unique.email(),
            plan_id=random.choice(plans).id,
        )
        db.add(customer)
        customers.append(customer)
    db.commit()
    for customer in customers:
        db.refresh(customer)
    return customers


def seed_usage_logs(db, customers, days_back: int = 90):
    for customer in customers:
        num_sessions = random.randint(30, 150)
        for _ in range(num_sessions):
            start = datetime.now() - timedelta(
                days=random.randint(0, days_back),
                hours=random.randint(0, 23),
                minutes=random.randint(0, 59),
            )
            duration_minutes = random.randint(5, 180)
            end = start + timedelta(minutes=duration_minutes)
            data_used_mb = round(random.uniform(10, 2048), 2)

            log = models.DataUsageLog(
                customer_id=customer.id,
                session_start=start,
                session_end=end,
                data_used_mb=data_used_mb,
            )
            db.add(log)
    db.commit()


def main():
    db = SessionLocal()
    try:
        print("Seeding tariff plans...")
        plans = seed_tariff_plans(db)
        print(f"Created {len(plans)} tariff plans.")

        print("Seeding customers...")
        customers = seed_customers(db, plans)
        print(f"Created {len(customers)} customers.")

        print("Seeding usage logs...")
        seed_usage_logs(db, customers)
        print("Done! Database is ready.")
    finally:
        db.close()


if __name__ == "__main__":
    main()