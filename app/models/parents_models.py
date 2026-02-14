from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Parent(Base):
    __tablename__ = "parents"

    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    mobile = Column(String, nullable=True)
    email = Column(String, nullable=False)
    company_email = Column(String, nullable=True)
    password = Column(String, nullable=False)
    role = Column(Integer, nullable=False)
    client_id = Column(String, ForeignKey("clients.id"), nullable=True)
    aadhar_card = Column(String, nullable=True)
    is_deleted = Column(Boolean, default=False, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)
    client = relationship("Client", foreign_keys=[client_id])
