import pytz
from datetime import date, datetime
from fastapi.exceptions import HTTPException
from app.models.centerhead_attendance_models import CenterHeadAttendance
from app.schemas.auth_schemas import AuthResponseDetails

def centerhead_attendance(status,data,session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        role = data.get("role")
        
        if role != 3:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        attendance = session.query(CenterHeadAttendance).filter(CenterHeadAttendance.center_head_id == data.get("id"),
                                                                CenterHeadAttendance.date == date.today()).first()
        if status and not attendance:  
            new_instance = CenterHeadAttendance(
                center_head_id=data.get("id"),
                date=date.today(),
                check_in_status=True,
                check_in_time=datetime.now(IST).time(),
                check_out_status=False,
                check_out_time=None
            )
            session.add(new_instance)
            session.commit()    

        elif not status and attendance:
            attendance.check_out_status=True
            attendance.check_out_time=datetime.now(IST).time()
            session.commit()
            session.refresh(attendance)
        
        else:
            raise HTTPException(status_code=400, detail="Error Occured")
        
        AuthResponseDetails.message = "Check-in successful" if status else "Check-out successful"
        return AuthResponseDetails
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error updating center head attendance")
    finally:
        session.close()