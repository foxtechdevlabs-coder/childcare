from datetime import datetime
from sqlalchemy import extract
from fastapi.exceptions import HTTPException
from app.models.centerhead_attendance_models import CenterHeadAttendance

def get_centerhead_monthly_attendance(month,data,session):
    try:
        id = data.get('id')
        month = datetime.strptime(month, "%B %Y")

        attendance = session.query(CenterHeadAttendance).filter(CenterHeadAttendance.center_head_id == id,
                                                                extract('month', CenterHeadAttendance.date) == month.month,
                                                                extract('year', CenterHeadAttendance.date) == month.year).all()


        return attendance

    except ValueError as e:
        raise HTTPException(status_code=400, detail="Invalid month format. Please use 'Month YYYY' format (e.g., 'January 2024')")
    except KeyError as e:
        raise HTTPException(status_code=400, detail="Missing required field 'id' in request data")
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to retrieve center head monthly attendance data")
    finally:
        session.close()
