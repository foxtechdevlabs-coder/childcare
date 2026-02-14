from fastapi.exceptions import HTTPException
from app.models.feedback_models import Feedback
from app.models.notification_models import Notification

def resolve_feedback_service(feedback_id,resolved,data,session):
    try:
        feedback = session.query(Feedback).filter(Feedback.id == feedback_id).first()
        
        if not Feedback:
            raise HTTPException(status_code=404, detail="Feedback not found")
        
        feedback.resolved = resolved
        session.commit()

        if not resolved: 
            return {"message": "Feedback not resolved"}
        
        new_notification = Notification(
            title = "Feedback Resolved",
            type = "Feedback",
            message = feedback.feedback_content,
            user_id = {'receiver_id': feedback.parent_id}
        )
        session.add(new_notification)
        session.commit()
        session.refresh(new_notification)
        
        return {"message": "Feedback Resolved"}
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail=f"An error occurred")
    
    finally:
        session.close()