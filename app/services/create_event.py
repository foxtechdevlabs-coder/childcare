from fastapi.exceptions import HTTPException
from app.models.centerhead_models import CenterHead
from app.models.event_models import Event
from app.models.notification_models import Notification

def create_new_event(request, data, session):
    try:
        role = data.get("role")

        if role == 3:
            center_id = session.query(CenterHead).filter(CenterHead.id == data.get("id")).first()
                    
        new_event = Event(
            type=request.type,
            title=request.title,
            start_date=request.start_date,
            start_time=request.start_time,
            end_date=request.end_date,
            end_time=request.end_time,
            description=request.description,
            client_id=center_id.centers.client_id if role == 3 and center_id else request.client_id ,
            center_id=center_id.center_id if role == 3 and center_id else request.center_id,
            student_id=request.student_id,
            created_by=data.get("id") if hasattr(data, "get") else "system",
            updated_by=data.get("id") if hasattr(data, "get") else "system"
        )
        session.add(new_event)
        session.commit()
        session.refresh(new_event)

        new_notification = Notification(
            title = request.title,
            type = "Event",
            date = request.start_date,
            time = request.start_time,
            message = request.description,
            user_id = {'client_id': new_event.client_id,
                    'center_id': new_event.center_id,
                    'student_id': new_event.student_id
                    }
        )
        session.add(new_notification)
        session.commit()
        session.refresh(new_notification)

        return {"success": True, "message": "Event created successfully", "data": new_event}
    
    except AttributeError as e:
        raise HTTPException(status_code=404, detail="Center head not found or missing required data")
    except KeyError as e:
        raise HTTPException(status_code=400, detail="Missing required field in request data")
    except ValueError as e:
        raise HTTPException(status_code=400, detail="Invalid data format provided for event creation")
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail="Failed to create event due to server error")