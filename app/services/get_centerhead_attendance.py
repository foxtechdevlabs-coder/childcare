from datetime import date, datetime
from fastapi.exceptions import HTTPException
from app.models.centerhead_attendance_models import CenterHeadAttendance

def get_centerhead_attendance(date,data,session):
    try:
        role = data.get("role")
        created_at = datetime.fromisoformat(data.get("created_at")).date()
        if role != 3:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        attendance = session.query(CenterHeadAttendance).filter(
            CenterHeadAttendance.center_head_id == data.get("id"),
            CenterHeadAttendance.date == date
        ).first()

        if created_at > date:
            attendance = {
                'center_head_id': data.get("id"),
                'date': date,
                'check_in_status': None,
                'check_in_time': None,
                'check_out_status': None,
                'check_out_time': None
            }
            return attendance

        elif not attendance:
            new_instance = CenterHeadAttendance(
                center_head_id=data.get("id"),
                date=date,
                check_in_status=False,
                check_in_time=None,
                check_out_status=False,
                check_out_time=None
            )
            session.add(new_instance)
            session.commit()

            return new_instance
        else:
            return attendance 
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving center head attendance")
    finally:
        session.close()