from sqlalchemy import Column, Date, ForeignKey, Numeric, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class Claim(Base):
    __tablename__ = "claims"

    claim_id = Column(String(100), primary_key=True, index=True)
    policy_id = Column(
        String(100),
        ForeignKey("policies.policy_id"),
        nullable=False,
    )
    loss_date = Column(Date, nullable=False)
    loss_amount = Column(Numeric(12, 2), nullable=False)
    cause = Column(String(100), nullable=False)

    policy = relationship(
        "Policy",
        back_populates="claims",
    )
