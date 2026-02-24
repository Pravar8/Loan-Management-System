from sqlalchemy import Column, Integer, String, DECIMAL, Text, TIMESTAMP, func
from .Database_all import Base

class User(Base):
    __tablename__ = "User"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(50), nullable=False)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

class LoanApplication(Base):
    __tablename__ = "applications"
    application_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), nullable=False)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=False)
    phone = Column(String(20))
    amount = Column(DECIMAL(15, 2), nullable=False)
    type = Column(String(100), nullable=False)
    sourcing = Column(String(255), nullable=False)
    roi = Column(DECIMAL(5, 2))
    fees = Column(DECIMAL(15, 2))
    reason = Column(Text)
    aadhar_number = Column(String(20))
    pan_number = Column(String(20))
    status = Column(String(50), default='Under Review')
    submission_date = Column(TIMESTAMP, server_default=func.now())