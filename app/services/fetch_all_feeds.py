import base64
from fastapi import HTTPException
from sqlalchemy import func, case
from sqlalchemy.dialects.postgresql import array_agg
from app.crud.center_head_crud import get_centerhead_id_by_parent
from app.models.parents_models import Parent
from app.models.feed_models import Post
from app.models.feedlikes_models import PostLike

def get_all_feeds(offset, limit, data, session):
    try:
        id = data.get("id")
        role = data.get("role")
        offset = int(offset - 1)
        if role == 3:
            feeds = (session.query(Post.id,
                                   Post.content,
                                   Post.image,
                                   func.count(case((PostLike.liked == True, 1))).label("like_count"),
                                   func.coalesce(array_agg(case((PostLike.liked == True, PostLike.parent_id))), []).label("parent_ids")).outerjoin(PostLike, Post.id == PostLike.post_id)
                                                                            .filter(Post.centerhead_id == id)
                                                                            .group_by(Post.id)
                                                                            .order_by(Post.id.desc()) 
                                                                            .offset(offset)
                                                                            .limit(limit)
                                                                            .all())
            list_of_feeds = []
            for feed in feeds:
                parents = []
                for pid in feed.parent_ids or []:
                    parent_obj = session.query(Parent).filter(Parent.id == pid).first()
                    if parent_obj:
                        parents.append({"id": pid, "name": parent_obj.name})

                list_of_feeds.append({
                                        "id": feed.id,
                                        "content": feed.content,
                                        "image": base64.b64encode(feed.image).decode("utf-8") if feed.image else None,
                                        "like_count": feed.like_count,
                                        "parent_ids": parents
                                    })
                
        elif role == 5:
            centerhead_id = get_centerhead_id_by_parent(session, id)
            if centerhead_id:
                feeds = (session.query(
                                    Post.id,
                                    Post.content,
                                    Post.image,
                                    func.count(case((PostLike.liked == True, 1))).label("like_count"),
                                    func.max(
                                        case(((PostLike.parent_id == id) & (PostLike.liked == True), 1), else_=0)
                                    ).label("is_liked"),
                                    func.coalesce(array_agg(case((PostLike.liked == True, PostLike.parent_id))), []).label("parent_ids")).outerjoin(PostLike, Post.id == PostLike.post_id)
                                                                                                        .filter(Post.centerhead_id == centerhead_id)
                                                                                                        .group_by(Post.id)
                                                                                                        .order_by(Post.id.desc()) 
                                                                                                        .offset(offset)
                                                                                                        .limit(limit)
                                                                                                        .all())
                list_of_feeds = []
                for feed in feeds:
                    parents = []
                    for pid in feed.parent_ids or []:
                        parent_obj = session.query(Parent).filter(Parent.id == pid).first()
                        if parent_obj:
                            parents.append({"id": pid, "name": parent_obj.name})

                    list_of_feeds.append({
                                        "id": feed.id,
                                        "content": feed.content,
                                        "image": base64.b64encode(feed.image).decode("utf-8") if feed.image else None,
                                        "like_count": feed.like_count,
                                        "liked": feed.is_liked,
                                        "parent_ids": parents
                                    })

            else:
                list_of_feeds = []

        return list_of_feeds
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Failed to retrieve feed posts")
    finally:
        session.close()