import base64
from datetime import datetime
from fastapi import HTTPException
from app.models.feedback_models import Feedback
from app.models.notification_models import Notification

def new_feedback_submission(feedback, file, data, session):
    try:
        role = data.get('role')
        parent_id = data.get('id')

        if role != 5:
            raise HTTPException(status_code=403, detail="Unauthorized access")

        filename = None
        attachment_data = None
        
        if file and file.filename:
            file_content = file.file.read()
            
            attachment_data = base64.b64encode(file_content).decode('utf-8')
            filename = file.filename
            
            file.file.seek(0)
        
        new_feedback_record = Feedback(
            parent_id=parent_id,
            feedback_content=feedback,
            filename=filename,
            attachment=attachment_data
        )
        
        session.add(new_feedback_record)
        session.commit()
        session.refresh(new_feedback_record)

        new_notification = Notification(
            title = "New Feedback Submitted",
            type = "Feedback",
            message = feedback,
            user_id = {'role_id': [1, 2]}
        )
        session.add(new_notification)
        session.commit()
        session.refresh(new_notification)
        
        return {
            "message": "Feedback submitted successfully",
        }
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="Error submitting feedback")

    finally:
        session.close()
