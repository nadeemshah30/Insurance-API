from sqlalchemy import Column, Date, ForeignKey, Numeric, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class Policy(Base):
    __tablename__ = "policies"

    policy_id = Column(String(100), primary_key=True, index=True)
    customer_id = Column(
        String(100),
        ForeignKey("customers.customer_id"),
        nullable=False,
    )
    policy_issue_date = Column(Date, nullable=False)
    coverage_limit = Column(Numeric(12, 2), nullable=False)
    deductible = Column(Numeric(12, 2), nullable=False)
    state = Column(String(100), nullable=False)

    customer = relationship(
        "Customer",
        back_populates="policies",
    )

    claims = relationship(
        "Claim",
        back_populates="policy",
        cascade="all, delete-orphan",
    )
