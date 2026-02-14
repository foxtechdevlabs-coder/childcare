from fastapi import HTTPException
from app.models.client_models import Client
from app.models.user_models import User

def update_client_activity(client_id, is_active, data, session):
    try:
        client = session.query(Client).filter(Client.id == client_id).first()
        
        if not client:
            raise HTTPException(status_code=404, detail="Client not found")
        
        # Update the client's activity status
        client.is_active = is_active
        client.updated_by = data.get('id')

        session.query(User).filter(User.user_id == client_id).update({"is_active": is_active, "updated_by": data.get('id')})
        session.commit()
        return {"message": "Client activity status updated successfully"}
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail=f"An error occurred")
    
    finally:
        session.close()