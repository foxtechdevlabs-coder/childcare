from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.core.db import Base

class Manager(Base):
    __tablename__ = "managers"

    id = Column(String, primary_key=True, index=True)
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
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)