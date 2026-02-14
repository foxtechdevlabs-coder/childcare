from fastapi.exceptions import HTTPException
from app.models.leave_models import Leave

def get_leave_details(leave_id, data, session):
    try:
        leave_record = session.query(Leave).filter(Leave.id == leave_id).first()
        if not leave_record:
            raise HTTPException(status_code=404, detail="Leave record not found")
        
        details = {
            'id': leave_record.id,
            'centerhead_id': leave_record.centerhead_id,
            'centerhead_name': leave_record.centerhead.name,
            'center_id': leave_record.centerhead.center_id,
            'center_name': leave_record.centerhead.centers.name,
            'leave_type': leave_record.leave_type,
            'start_date': leave_record.start_date.strftime("%d-%m-%Y"),
            'end_date': leave_record.end_date.strftime("%d-%m-%Y"),
            'reason': leave_record.reason,
            'document': leave_record.document,
            'status': leave_record.status,
            'reviewed_at': leave_record.reviewed_at,
            'created_at': leave_record.created_at}
        return details
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving leave details")
    finally:
        session.close()