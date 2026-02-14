from sqlalchemy import Column, Integer, Date, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Leavepolicy(Base):
    __tablename__ = "leave_policy"

    id = Column(Integer, primary_key=True, index=True)
    state_name = Column(String, nullable=False)
    leave_type = Column(String, nullable=False)
    granted = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)