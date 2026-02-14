from datetime import date
from sqlalchemy import extract, func
from fastapi.exceptions import HTTPException
from app.crud.center_head_crud import get_centerhead_details
from app.models.leave_models import Leave
from app.models.leave_policy_models import Leavepolicy
from app.schemas.leave_schemas import LeaveBalance

def get_leave_balance(data,session):
    try:
        centerhead_id = data.get('id')
        role = data.get('role')
        if role != 3:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        leave = session.query(Leave).filter(
                                        Leave.centerhead_id == centerhead_id,
                                        extract('year', Leave.created_at) == date.today().year,
                                        Leave.status.in_(['Pending', 'Approved'])).all()
        
        centerhead = get_centerhead_details(session,{'id': centerhead_id})
        leave_policy = session.query(Leavepolicy).filter(func.lower(Leavepolicy.state_name) == func.lower(centerhead.state)).all()

        if not leave_policy:
            raise HTTPException(status_code=404, detail=f"States name not found")

        granted_map = {lp.leave_type.lower(): lp.granted for lp in leave_policy}
        used_map = {}
        for lv in leave:
            lt = lv.leave_type.lower()
            used_map[lt] = used_map.get(lt, 0) + lv.days

        if not leave and leave_policy:
            leave_balance = LeaveBalance(
            centerhead_id=centerhead_id,
            total_casual_leave=granted_map.get("casual leave", 0),
            balance_casual_leave=granted_map.get("casual leave", 0),
            total_earned_leave=granted_map.get("earned leave", 0),
            balance_earned_leave=granted_map.get("earned leave", 0),
            total_sick_leave=granted_map.get("sick leave", 0),
            balance_sick_leave=granted_map.get("sick leave", 0),
        )

        leave_balance = LeaveBalance(
            centerhead_id=centerhead_id,
            total_casual_leave=granted_map.get("casual leave", 0),
            balance_casual_leave=granted_map.get("casual leave", 0) - used_map.get("casual leave", 0),
            total_earned_leave=granted_map.get("earned leave", 0),
            balance_earned_leave=granted_map.get("earned leave", 0) - used_map.get("earned leave", 0),
            total_sick_leave=granted_map.get("sick leave", 0),
            balance_sick_leave=granted_map.get("sick leave", 0) - used_map.get("sick leave", 0),
        )

        return leave_balance

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving leave balance")
    finally:
        session.close()