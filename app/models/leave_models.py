from sqlalchemy import Column, Integer, Date, DateTime, ForeignKey, String, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Leave(Base):
    __tablename__ = "leave"

    id = Column(Integer, primary_key=True, index=True)
    centerhead_id = Column(String, ForeignKey("centerheads.id"), nullable=True, index=True)
    leave_type = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    days = Column(Integer, nullable=True)
    reason = Column(String, nullable=False)
    document = Column(Text, nullable=True)
    status = Column(String, default="Pending", nullable=False)
    reviewed_by = Column(String, nullable=True)
    reviewed_at = Column(DateTime, nullable=True)
    reviewed_comments = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    centerhead = relationship("CenterHead", back_populates="leaves",foreign_keys=[centerhead_id])

