import pytz
from datetime import datetime
from fastapi.exceptions import HTTPException
from app.models.leave_models import Leave
from app.models.notification_models import Notification

def create_leave_application(request_data, data, session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        role = data.get("role")
        if role != 3:
            raise HTTPException(status_code=403, detail="Unauthorized access")
        
        centerhead_id = data.get("id")

        days = (request_data.end_date - request_data.start_date).days + 1
        leave_application = Leave(
            centerhead_id=centerhead_id,
            leave_type=request_data.leave_type,
            start_date=request_data.start_date,
            end_date=request_data.end_date,
            days = days,
            reason=request_data.reason,
            created_at = datetime.now(IST),
            updated_at = datetime.now(IST)
        )
        
        if hasattr(request_data, 'document') and request_data.document:
            leave_application.document = request_data.document
        
        session.add(leave_application)
        session.commit()
        session.refresh(leave_application)

        new_notification = Notification(
            title = "New Leave Application",
            type = "Leave",
            message = f"New leave application submitted by {leave_application.centerhead.name}",
            user_id = {'role_id': [1, 2]}
        )
        session.add(new_notification)
        session.commit()
        session.refresh(new_notification)

        details = {
            "id": leave_application.id,
            "centerhead_id": centerhead_id,
            "leave_type": leave_application.leave_type,
            "start_date": leave_application.start_date,
            "end_date": leave_application.end_date,
            "reason": leave_application.reason,
            "document": leave_application.document,
            "status": leave_application.status,
            "created_at": leave_application.created_at,
        }
        
        return {"success": True, "leave": details}
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error creating leave application")
    finally:
        session.close()