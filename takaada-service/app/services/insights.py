from datetime import date
from sqlalchemy.orm import Session
from ..models import Invoice, Payment

def calculate_outstanding_balance(db: Session, customer_id: int):
    invoices = db.query(Invoice).filter(Invoice.customer_id == customer_id).all()
    total_invoice = sum(i.amount for i in invoices)

    payments = db.query(Payment).join(Invoice).filter(Invoice.customer_id == customer_id).all()
    total_payment = sum(p.amount for p in payments)

    return total_invoice - total_payment


def get_overdue_invoices(db: Session):
    today = date.today()

    return db.query(Invoice).filter(
        Invoice.due_date < today,
        Invoice.status != "paid"
    ).all()