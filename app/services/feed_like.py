from fastapi.exceptions import HTTPException
from app.models.feedlikes_models import PostLike

def feed_like_service(post_id, like, data, session):
    try:
        parent_id = data.get("id")
        role = data.get("role")

        if role != 5:
            raise HTTPException(status_code=403, detail="Unauthorized action")
        
        existing_like = session.query(PostLike).filter(PostLike.post_id==post_id, PostLike.parent_id==parent_id).first()
        if existing_like:
            existing_like.liked = like
            session.add(existing_like)
            session.commit()
            session.close()
        else:      
            post_like = PostLike(
                                post_id=post_id, 
                                parent_id=parent_id
                                )
            session.add(post_like)
            session.commit()
            session.refresh(post_like)

        return {"message": "Post liked successfully"} if like else {"message":"Post unliked successfully"}
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error liking post")
    finally:
        session.close()