from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
from app.core.db import Base

class EmailId(Base):
    __tablename__ = 'email_verify'
    
    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(String, unique=True, nullable=False)
    otp = Column(Integer)
    created_at = Column(DateTime, default=datetime.now)  
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now) 