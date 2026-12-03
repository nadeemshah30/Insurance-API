from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class Customer(Base):
    __tablename__ = "customers"

    customer_id = Column(String(100), primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    city = Column(String(100), nullable=False)
    state = Column(String(100), nullable=False)

    policies = relationship(
        "Policy",
        back_populates="customer",
        cascade="all, delete-orphan",
    )
