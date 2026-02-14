from sqlalchemy import Column, Integer, Date, DateTime, ForeignKey, Boolean, String, Time
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class StudentAttendance(Base):
    __tablename__ = "student_attendance"

    id = Column(Integer, primary_key=True, index=True)
    center_head_id = Column(String, ForeignKey("centerheads.id"), nullable=True)
    student_id = Column(String, ForeignKey("students.id"), nullable=True)
    date = Column(Date, index=True, nullable=False)
    check_in_status = Column(Boolean, nullable=True, default=False)
    check_in_time = Column(Time, nullable=True)
    check_out_status = Column(Boolean, nullable=True, default=False)
    check_out_time = Column(Time, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    center_head = relationship("CenterHead", foreign_keys=[center_head_id])
    student = relationship("Student", foreign_keys=[student_id])