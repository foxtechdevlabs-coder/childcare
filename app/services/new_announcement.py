import pytz
import json
from datetime import datetime
from fastapi import HTTPException
from app.models.notification_models import Notification
from app.models.announcement_models import Announcement

def create_new_announcement(request,data,session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        audience_list = [int(item.strip()) for item in request.audience.split(',') if item.strip()]
    
        new_announcement_record = Announcement(
            title=request.title,
            description=request.description,
            filename=request.filename,
            attachment=request.attachment,
            audience=audience_list,
            created_at = datetime.now(IST),
            updated_at = datetime.now(IST)
        )
        
        session.add(new_announcement_record)
        session.commit()
        session.refresh(new_announcement_record)

        new_notification = Notification(
            title = request.title,
            type = "Announcement",
            message = request.description,
            user_id = {'role_id': audience_list}
        )
        session.add(new_notification)
        session.commit()
        session.refresh(new_notification)
        
        return {
            "success": True,
            "message": "Announcement created successfully",
            "announcement": {
                "id": new_announcement_record.id,
                "title": new_announcement_record.title,
                "description": new_announcement_record.description,
                "audience": new_announcement_record.audience,
                "has_attachment": request.attachment is not None,
            }
        }
        
    except json.JSONDecodeError:
        raise HTTPException(status_code=400, detail="Invalid audience format")
    except (ValueError, TypeError) as e:
        raise HTTPException(status_code=400, detail=f"Invalid audience format. Expected integers")
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=f"Failed to create announcement")
    finally:
        session.close()