from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..services.external_api import fetch_customers, fetch_invoices, fetch_payments
from ..models import Customer, Invoice, Payment

router = APIRouter(prefix="/sync", tags=["Sync"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/all")
def sync_all(db: Session = Depends(get_db)):

    customers = fetch_customers()
    invoices = fetch_invoices()
    payments = fetch_payments()

    for c in customers:
        db.merge(Customer(**c))

    for i in invoices:
        db.merge(Invoice(**i))

    for p in payments:
        db.merge(Payment(**p))

    db.commit()

    return {"status": "sync complete"}