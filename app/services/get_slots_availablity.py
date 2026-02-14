from sqlalchemy import func
from datetime import datetime
from fastapi import HTTPException
from app.models.student_models import Student
from app.models.center_models import Centers
from app.models.parent_slots_models import ParentSlots
from app.schemas.slot_schemas import SlotDetails

def list_slots_availablity(date,data,session):
    try:
        role = data.get('role')
        if not role == 5:
            raise HTTPException(status_code=403, detail="Access denied for this role")

        parent_id = data.get('id')

        center = session.query(Centers).join(Student, Student.center_id == Centers.id).filter(Student.parent_id == parent_id).first()
        if not center:
            raise HTTPException(status_code=404, detail="Center not found for the parent")
        
        total_slots = center.no_of_slots
        total_booked_slots = session.query(func.sum(ParentSlots.booked_slot_count)).filter(ParentSlots.center_id == center.id, 
                                                                                           ParentSlots.booked_date == date,
                                                                                           ParentSlots.status != 'PENDING').scalar() or 0

        balance_slots = total_slots - total_booked_slots
        total_available_slots = center.available_slots_per_month
        if total_available_slots:
            booked_slots = session.query(ParentSlots).filter(
                                                             ParentSlots.parent_id == parent_id,
                                                             ParentSlots.status != 'PENDING',
                                                             func.extract('month', ParentSlots.booked_date) == datetime.now().month,
                                                             func.extract('year', ParentSlots.booked_date) == datetime.now().year
                                                             ).count()    

            pending_available_slots = total_available_slots - booked_slots      
        else:
            pending_available_slots = None

        details = SlotDetails(
            center_id=center.id,
            center_name=center.name,
            center_type=center.center_type,
            total_slots=total_slots,
            balance_slots=balance_slots,
            pending_available_slots=pending_available_slots
        )

        return details
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error fetching slot details")
    finally:
        session.close()
