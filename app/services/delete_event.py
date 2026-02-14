from fastapi.exceptions import HTTPException
from app.models.event_models import Event

def delete_event_services(event_id,data,session):
    try:
        event = session.query(Event).filter(Event.id == event_id).first()
        
        if not event:
            raise HTTPException(status_code=404, detail="Event not found")
        
        # Delete the event
        session.delete(event)
        session.commit()
        
        return {
            "message": "Event deleted successfully",
        }
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error deleting event")
    finally:
        session.close()
