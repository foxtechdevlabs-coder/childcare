from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, LargeBinary, BLOB
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    centerhead_id = Column(String, ForeignKey("centerheads.id"), nullable=False)
    content = Column(String, nullable=True)
    image = Column(LargeBinary, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    centerhead = relationship("CenterHead")
    likes = relationship("PostLike", back_populates="posts")