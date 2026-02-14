from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime
from app.core.db import Base

class Milestones(Base):
    __tablename__ = "milestones"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    age = Column(String, nullable=False)
    skills_name = Column(String, nullable=False)
    skills = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)