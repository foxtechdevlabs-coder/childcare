from sqlalchemy import func
from fastapi import HTTPException
from app.models.center_models import Centers
from app.models.parent_slots_models import ParentSlots
from app.schemas.slot_schemas import SlotsInfo
from app.utils.generate_code import ist_date_time

def client_slots_service(date,center_id,data,session):
    try:
        role = data.get('role')
        if role != 4:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        slots_info = session.query(ParentSlots).join(Centers, Centers.id == ParentSlots.center_id).filter(
                                                                                                            ParentSlots.center_id == center_id,
                                                                                                            ParentSlots.booked_date == date,
                                                                                                            ParentSlots.status != 'PENDING'
                                                                                                         ).all()

        slots=[{
                'id': slot.id,
                'center_name': slot.center.name,
                'center_location': slot.center.city,
                'parent_name': slot.parent.name,
                'booked_slot_count': slot.booked_slot_count,
                'booked_date': slot.booked_date.strftime('%d-%m-%Y'),
                'slot_session': slot.slot_session,
                'created_date': ist_date_time(slot.created_at)[0],
                'created_time': ist_date_time(slot.created_at)[1]
                } for slot in slots_info]
        
        return slots

    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while fetching slots")
    finally:
        session.close()