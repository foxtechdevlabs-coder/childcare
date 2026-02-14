from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.db import Base

class PostLike(Base):
    __tablename__ = "post_likes"
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    parent_id = Column(String, ForeignKey("parents.id"), nullable=False)
    liked = Column(Boolean, default=True, nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)  

    __table_args__ = (UniqueConstraint('post_id', 'parent_id', name='unique_parent_like'),)

    posts = relationship("Post", back_populates="likes")
    parent = relationship("Parent", foreign_keys=[parent_id])
