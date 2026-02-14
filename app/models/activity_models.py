from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, JSON, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Activity(Base):
    __tablename__ = "activity"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(String, ForeignKey("students.id"), nullable=False)
    body_temperature = Column(String, nullable=True)
    date = Column(Date, nullable=False)
    yesterday_condition = Column(String, nullable=False)
    good_sleep = Column(Boolean, nullable=False)
    had_breakfast = Column(Boolean, nullable=False)
    meals = Column(JSON, nullable=True)  
    nap = Column(String, nullable=True)
    mood = Column(String, nullable=True)
    reminders = Column(JSON, nullable=True)  
    time_in = Column(String, nullable=True)
    time_out = Column(String, nullable=True)
    supervisor_signature = Column(String, nullable=True)
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    student = relationship("Student", foreign_keys=[student_id])