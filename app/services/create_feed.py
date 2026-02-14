from fastapi.exceptions import HTTPException
from app.models.feed_models import Post

async def create_new_feed(image,content,data,session):
    try:
        centerhead_id = data.get("id")
        image_data = None
        if image:
            image_data = await image.read()

        new_feed = Post(
            centerhead_id=centerhead_id,
            content=content,
            image=image_data
        )
        session.add(new_feed)
        session.commit()
        session.refresh(new_feed)
        return {"id": new_feed.id, "message": "Post created successfully"}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error creating post")
    finally:
        session.close()