from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Loan(Base):
    __tablename__ = "loans"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    loan_reference: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )
    borrower_id: Mapped[int] = mapped_column(
        ForeignKey("borrowers.id"), nullable=False, index=True
    )
    principal_amount: Mapped[float] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    outstanding_amount: Mapped[float] = mapped_column(
        Numeric(12, 2), nullable=False
    )
    status: Mapped[str] = mapped_column(
        String(30), default="ACTIVE", nullable=False
    )