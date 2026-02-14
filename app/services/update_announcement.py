import pytz
import json
from datetime import datetime
from fastapi import HTTPException
from app.models.announcement_models import Announcement
from app.models.notification_models import Notification
from app.schemas.auth_schemas import AuthResponseDetails

def update_announcement_service(request,data,session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        audience_list = [int(item.strip()) for item in request.audience.split(',') if item.strip()]

        announcement = session.query(Announcement).filter(Announcement.id == request.id).first()
        if not announcement:
            raise HTTPException(status_code=404, detail="Announcement not found")
        
        announcement.title=request.title
        announcement.description=request.description
        announcement.audience=audience_list
        announcement.updated_at = datetime.now(IST)

        session.add(announcement)
        session.commit()

        new_notification = Notification(
            title = request.title,
            type = "Announcement",
            message = request.description,
            user_id = {'role_id': audience_list}
        )
        session.add(new_notification)
        session.commit()

        return {
            "success": True,
            "message": "Announcement updated successfully",
            "announcement": {
                "id": announcement.id,
                "title": announcement.title,
                "description": announcement.description,
                "audience": announcement.audience,
                "has_attachment": False,
            }
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error occured while update the announcement")
    finally:
        session.close()