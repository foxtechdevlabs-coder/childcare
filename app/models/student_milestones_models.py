from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class StudentMilestones(Base):
    __tablename__ = "student_milestones"

    id = Column(Integer, primary_key=True, index=True)
    center_head_id = Column(String, ForeignKey("centerheads.id"), nullable=True)
    student_id = Column(String, ForeignKey("students.id"), nullable=False)
    milestones = Column(JSONB, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    student = relationship("Student", foreign_keys=[student_id])
    center_head = relationship("CenterHead", foreign_keys=[center_head_id])
