from sqlalchemy import Column, Integer, Date, DateTime, ForeignKey, String, Text, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    parent_id = Column(String, ForeignKey("parents.id"), nullable=False)
    feedback_content = Column(Text, nullable=False)
    filename = Column(String, nullable=True)
    attachment = Column(Text, nullable=True)
    resolved = Column(Boolean, default=False, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  
    parent = relationship("Parent", foreign_keys=[parent_id])
