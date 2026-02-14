from sqlalchemy import Column, Integer, String, Date, DateTime, Boolean, JSON, ForeignKey
from sqlalchemy.ext.mutable import MutableList
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class DhinasariActivity(Base):
    __tablename__ = "dhinasari_activity"

    id = Column(Integer, primary_key=True, index=True)
    centerhead_id = Column(String, ForeignKey("centerheads.id"), nullable=False)
    date = Column(Date, nullable=True)
    activity = Column(MutableList.as_mutable(JSON), nullable=True)
    created_by = Column(String, nullable=False)
    updated_by = Column(String, nullable=False)
    centerhead = relationship("CenterHead", foreign_keys=[centerhead_id])
