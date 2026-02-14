from fastapi import HTTPException
from app.models.parent_slots_models import ParentSlots
from app.schemas.slot_schemas import SlotHistory
from app.utils.generate_code import ist_date_time

def get_slots_history(data,session):
    try:
        role = data.get('role')
        if role != 5:
            raise HTTPException(status_code=403, detail="Access denied for this role")
        
        slots_history = session.query(ParentSlots).filter(ParentSlots.parent_id == data.get('id'), ParentSlots.status != 'PENDING').order_by(ParentSlots.updated_at.desc()).all()

        list_slots_history = []
        for slot in slots_history:
            created_date, created_time = ist_date_time(slot.created_at)
            slot_history = SlotHistory(
                id=slot.id,
                center_name=slot.center.name,
                center_location=slot.center.city,
                parent_name=slot.parent.name,
                booked_date=slot.booked_date,
                created_date=created_date,
                created_time=created_time
            )
            list_slots_history.append(slot_history)
        return list_slots_history

    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while fetching slots history")
    
    finally:
        session.close()