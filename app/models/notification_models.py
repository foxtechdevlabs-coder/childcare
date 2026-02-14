from sqlalchemy import Column, String, DateTime, Boolean,JSON, Date, Time,Integer
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime
from app.core.db import Base

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, nullable=False)
    type = Column(String, nullable=True)
    date = Column(Date, nullable=True)
    time = Column(Time, nullable=True)
    message = Column(String, nullable=False)
    user_id = Column(JSONB, nullable=True)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)