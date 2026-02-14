import pytz
from datetime import datetime
from app.schemas.leave_schemas import ReviewLeaveResponse
from app.models.leave_models import Leave
from app.models.notification_models import Notification

def review_leave_request(review, data, session):
    IST = pytz.timezone('Asia/Kolkata')
    leave = session.query(Leave).filter_by(id=review.leave_id).first()
    if not leave:
        return ReviewLeaveResponse(success=False, message="Leave request not found")
    leave.status = review.status
    leave.updated_at = datetime.now(IST)
    session.commit()

    new_notification = Notification(
            title = "Leave Request Reviewed",
            type = "Leave",
            message = f"Your leave request has been {review.status.lower()}.",
            user_id = {'receiver_id': leave.centerhead_id}
        )
    session.add(new_notification)
    session.commit()
    session.refresh(new_notification)
    return ReviewLeaveResponse(success=True, message="Leave request reviewed successfully")