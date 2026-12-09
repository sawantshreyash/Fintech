from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.modules.borrowers.models import Borrower
from app.modules.loans.models import Loan
from app.modules.cases.models import RecoveryCase
from app.modules.payments.models import Payment


def get_dashboard_summary(db: Session):

    today = date.today()
    month_start = today.replace(day=1)

    if today.month == 12:
        next_month = date(today.year + 1, 1, 1)
    else:
        next_month = date(today.year, today.month + 1, 1)

    total_borrowers = (
        db.query(func.count(Borrower.id)).scalar() or 0
    )

    total_overdue_cases = (
        db.query(func.count(RecoveryCase.id))
        .filter(
            RecoveryCase.status.notin_(["CLOSED", "RESOLVED"])
        )
        .scalar() or 0
    )

    total_outstanding = (
        db.query(func.coalesce(func.sum(Loan.outstanding_amount), 0))
        .filter(Loan.status == "ACTIVE")
        .scalar()
    )

    high_risk_cases = (
        db.query(func.count(RecoveryCase.id))
        .filter(
            RecoveryCase.risk_level == "HIGH",
            RecoveryCase.status.notin_(["CLOSED", "RESOLVED"])
        )
        .scalar() or 0
    )

    recovered_this_month = (
        db.query(func.coalesce(func.sum(Payment.amount), 0))
        .filter(
            Payment.status == "SUCCESS",
            Payment.payment_date >= month_start,
            Payment.payment_date < next_month
        )
        .scalar()
    )

    return {
        "total_borrowers": total_borrowers,
        "total_overdue_cases": total_overdue_cases,
        "total_outstanding": float(total_outstanding),
        "recovered_this_month": float(recovered_this_month),
        "high_risk_cases": high_risk_cases
    }