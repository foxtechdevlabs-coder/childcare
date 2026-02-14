from typing import List
from fastapi.routing import APIRouter
from fastapi import Depends, UploadFile, File, Query
from sqlalchemy.orm import Session
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.feed_schemas import FeedResponse
from app.services.create_feed import create_new_feed
from app.services.fetch_all_feeds import get_all_feeds
from app.services.feed_like import feed_like_service
from app.utils.auth_utils import JWTBearer

feed_router = APIRouter()

# Mobile API Endpoints
@feed_router.post("/new_feed", response_model=AuthResponseDetails)
async def create_feed(image: UploadFile = File(...), content: str = "", data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return await create_new_feed(image,content,data,session)

# Mobile API Endpoints
@feed_router.get("/fetch_all_feeds", response_model=List[FeedResponse])
async def fetch_all_feeds(offset: int = Query(0, ge=0), limit: int = Query(10, ge=1, le=10), data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return get_all_feeds(offset, limit, data, session)

# Web API Endpoints
@feed_router.post("/feed_like", response_model=AuthResponseDetails)
async def feed_like(post_id: int, like: bool, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return feed_like_service(post_id, like, data, session)