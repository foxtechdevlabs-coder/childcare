from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Date, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class ParentSlots(Base):
    __tablename__ = "parent_slots"

    id = Column(Integer, primary_key=True, autoincrement=True ,index=True)
    center_id = Column(String, ForeignKey("centers.id"), nullable=False)
    parent_id = Column(String, ForeignKey("parents.id"))
    status = Column(String, default="BOOKED")
    total_slots = Column(Integer, nullable=False)
    booked_slot_count = Column(Integer)
    booked_date = Column(Date, nullable=True)
    slot_session = Column(Integer, nullable=True)
    slot_amount = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    center = relationship("Centers", foreign_keys=[center_id])
    parent = relationship("Parent", foreign_keys=[parent_id])