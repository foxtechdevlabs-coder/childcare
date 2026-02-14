from fastapi import HTTPException
from sqlalchemy import and_, or_
from app.models.announcement_models import Announcement
from typing import List

def get_announcement_list(data, session):
    try:
        user_role = data.get("role")
        
        if not user_role:
            raise HTTPException(status_code=400, detail="User role not found")
        
        announcements = session.query(Announcement).filter(
                                                            Announcement.audience.contains([user_role])
                                                        ).order_by(Announcement.updated_at.desc()).all()
        
       
        announcement_list = []
        for announcement in announcements:
            announcement_data = {
                "id": announcement.id,
                "title": announcement.title,
                "description": announcement.description,
                "has_attachment": announcement.attachment is not None,
                "filename": announcement.filename,
                "attachment": announcement.attachment,
                "audience": announcement.audience,
                "created_at": announcement.updated_at,
            }
            announcement_list.append(announcement_data)
        
        return announcement_list

    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving announcement list")
    finally:
        session.close()