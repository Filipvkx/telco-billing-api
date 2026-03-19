from fastapi import FastAPI
from app.database import engine
from app import models
from app.routers import customers, billing

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Telco Data & Billing API",
    description="REST API for analyzing customer data usage and calculating bills.",
    version="1.0.0",
)

app.include_router(customers.router)
app.include_router(billing.router)