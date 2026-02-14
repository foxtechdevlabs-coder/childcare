from sqlalchemy import Column, Integer, String, Date, Time, DateTime, Enum as SQLEnum
from sqlalchemy.dialects.postgresql import JSONB
from datetime import datetime
from app.core.db import Base
from app.schemas.dashboard_schemas import EventType

class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)
    type = Column(String, nullable=False)
    title = Column(String, index=True, nullable=True)
    start_date = Column(Date, nullable=False)
    start_time = Column(Time, nullable=False)
    end_date = Column(Date, nullable=False)
    end_time = Column(Time, nullable=False)
    description = Column(String, nullable=True)
    client_id = Column(String, nullable=True)
    center_id = Column(String, nullable=True)
    student_id = Column(JSONB, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)

