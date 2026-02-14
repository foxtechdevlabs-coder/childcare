from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class CenterHead(Base):
    __tablename__ = "centerheads"

    id = Column(String, primary_key=True, index=True)
    center_id = Column(String, ForeignKey("centers.id"), nullable=True)
    name = Column(String, nullable=True)
    mobile = Column(String, nullable=True)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(Integer, nullable=False)
    date_of_birth = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String, nullable=False)
    address_line = Column(String, nullable=False)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    zip_code = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)
    centers = relationship("Centers", foreign_keys=[center_id])
    leaves = relationship("Leave", back_populates="centerhead")
