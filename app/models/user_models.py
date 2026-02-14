from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.orm import declarative_base
from datetime import datetime
from app.core.db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, nullable=True)
    name = Column(String, nullable=True)
    mobile = Column(String, nullable=True)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    otp_code = Column(Integer, nullable=True)
    otp_time = Column(Integer, nullable=True)
    role = Column(Integer, nullable=False)
    center_id = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)