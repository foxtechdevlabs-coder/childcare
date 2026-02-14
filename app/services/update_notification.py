from fastapi.exceptions import HTTPException
from app.models.notification_models import Notification
from app.models.notification_reads_models import NotificationRead
from datetime import datetime

def update_notification_details(request, data, session):
    try:
        user_id = data.get("id")
        notification_ids = [notification.id for notification in request]

        # Check for existing NotificationRead records for this user
        existing_reads = session.query(NotificationRead).filter(
            NotificationRead.notification_id.in_(notification_ids),
            NotificationRead.user_id == user_id
        ).all()
        
        existing_notification_ids = {read.notification_id for read in existing_reads}
        
        # Update existing records to mark as read
        if existing_reads:
            session.query(NotificationRead).filter(
                NotificationRead.notification_id.in_(existing_notification_ids),
                NotificationRead.user_id == user_id
            ).update({
                NotificationRead.is_read: True,
                NotificationRead.read_at: datetime.now()
            })
        
        # Create new NotificationRead records for notifications that don't have read records yet
        new_notification_ids = set(notification_ids) - existing_notification_ids
        if new_notification_ids:
            new_reads = [
                NotificationRead(
                    notification_id=notification_id,
                    user_id=user_id,
                    is_read=True,
                    read_at=datetime.now()
                )
                for notification_id in new_notification_ids
            ]
            session.add_all(new_reads)
        
        session.commit()
        return {"message": "Notifications updated successfully"}
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error updating notifications")
    finally:
        session.close()