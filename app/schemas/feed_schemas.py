from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, time

class FeedResponse(BaseModel):
    id: int
    content:str
    image: bytes
    like_count: int
    liked: Optional[bool] = None
    parent_ids: list = []

    class Config:
        from_attributes = True
