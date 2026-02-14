from sqlalchemy import Column, String, DateTime, Boolean, JSON, Date, Time, Integer, Text
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime
from app.core.db import Base

class Announcement(Base):
    __tablename__ = "announcements"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=False)
    filename = Column(String, nullable=True)
    attachment = Column(Text, nullable=True)
    audience = Column(JSONB, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
