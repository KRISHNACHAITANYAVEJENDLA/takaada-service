from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal
from ..services.insights import calculate_outstanding_balance, get_overdue_invoices

router = APIRouter(prefix="/insights", tags=["Insights"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/customer/{customer_id}/balance")
def customer_balance(customer_id: int, db: Session = Depends(get_db)):
    balance = calculate_outstanding_balance(db, customer_id)
    return {"customer_id": customer_id, "outstanding_balance": balance}

@router.get("/overdue")
def overdue(db: Session = Depends(get_db)):
    invoices = get_overdue_invoices(db)
    return invoices