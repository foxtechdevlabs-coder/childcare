from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(String, primary_key=True, index=True)
    parent_id = Column(String, ForeignKey("parents.id"), nullable=False)
    name = Column(String, nullable=False)
    mother_name = Column(String, nullable=False)
    father_name = Column(String, nullable=False)
    date_of_birth = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String, nullable=False)
    aadhar_card = Column(String, nullable=True)
    birth_certificate = Column(Text, nullable=True)
    vaccine_certificate = Column(Text, nullable=True)
    center_id = Column(String, ForeignKey("centers.id"), nullable=True)
    address_line = Column(String, nullable=False)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    zip_code = Column(String, nullable=False)
    is_deleted = Column(Boolean, default=False, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)
    parent = relationship("Parent", foreign_keys=[parent_id])
    center = relationship("Centers", foreign_keys=[center_id])