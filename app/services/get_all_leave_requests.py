from fastapi.exceptions import HTTPException
from app.models.leave_models import Leave

def get_all_leave_requests(data, session):
    try:
        role = data.get('role')
        
        if role == 1:
            leave_records = session.query(Leave).order_by(Leave.updated_at.desc()).all()

        elif role == 3:
            leave_records = session.query(Leave).filter(Leave.centerhead_id == data.get('id')).order_by(Leave.updated_at.desc()).all()

        leave_record = []
        for leave in leave_records:
            leave_record.append({
            'id': leave.id,
            'centerhead_id': leave.centerhead_id,
            'centerhead_name': leave.centerhead.name,
            'center_id': leave.centerhead.center_id,
            'center_name': leave.centerhead.centers.name,
            'leave_type': leave.leave_type,
            'start_date': leave.start_date.strftime("%d-%m-%Y"),
            'end_date': leave.end_date.strftime("%d-%m-%Y"),
            'reason': leave.reason,
            'document': leave.document,
            'status': leave.status,
            'reviewed_at': leave.reviewed_at,
            'created_at': leave.created_at})
            
        return leave_record
    
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
            raise HTTPException(status_code=400, detail=f"Error retrieving leave requests")

    finally:
        session.close()
