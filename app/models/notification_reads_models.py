from sqlalchemy import Column, String, DateTime, Boolean, ForeignKey, Integer
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class NotificationRead(Base):
    __tablename__ = "notification_reads"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    notification_id = Column(Integer, ForeignKey("notifications.id"), nullable=False)
    user_id = Column(String, nullable=False)
    is_read = Column(Boolean, default=False)
    read_at = Column(DateTime, default=None)

    notification = relationship("Notification", foreign_keys=[notification_id])