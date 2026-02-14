from fastapi.exceptions import HTTPException
from app.models.event_models import Event
from app.models.notification_models import Notification

def update_event_services(event_id,request,data,session):
    try:
        # Fetch the existing event
        event = session.query(Event).filter(Event.id == event_id).first()
        
        if not event:
            raise HTTPException(status_code=404, detail="Event not found")
        
        # Update event details
        event.type = request.type
        event.title = request.title
        event.start_date = request.start_date
        event.start_time = request.start_time
        event.end_date = request.end_date
        event.end_time = request.end_time
        event.description = request.description
        event.client_id = request.client_id
        event.center_id = request.center_id
        event.student_id = request.student_id
        event.updated_by = data.get('id')
        
        session.commit()

        new_notification = Notification(
            title = request.title,
            type = "Event",
            date = request.start_date,
            time = request.start_time,
            message = request.description,
            user_id = {'client_id': request.client_id,
                    'center_id': request.center_id,
                    'student_id': request.student_id
                    }
        )
        session.add(new_notification)
        session.commit()
        session.refresh(new_notification)
        
        return {
            "message": "Event updated successfully",
        }
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error updating event")
    finally:
        session.close()