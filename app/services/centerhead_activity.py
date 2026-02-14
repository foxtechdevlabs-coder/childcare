from fastapi.exceptions import HTTPException
from app.models.centerhead_models import CenterHead
from app.models.user_models import User

def update_centerhead_activity(centerhead_id, is_active, data, session):
    try:
        centerhead = session.query(CenterHead).filter(CenterHead.id == centerhead_id).first()
        
        if not centerhead:
            raise HTTPException(status_code=404, detail="Centerhead not found")
        
        # Update the centerhead's activity status
        centerhead.is_active = is_active
        centerhead.updated_by = data.get('id')

        session.query(User).filter(User.user_id == centerhead_id).update({"is_active": is_active, "updated_by": data.get('id')})
        session.commit()
        
        return {"message": "Centerhead activity status updated successfully"}
    
    except HTTPException as http_exc:
        raise http_exc

    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail=f"An error occurred")
    
    finally:
        session.close()
