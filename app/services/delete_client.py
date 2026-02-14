from sqlalchemy.orm import Session
from app.models.client_models import Client
from app.schemas.auth_schemas import AuthResponseDetails
from fastapi import HTTPException

def delete_existing_client(client_id, data, session):
    client = session.query(Client).filter(Client.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Client not found")  
    try:
        session.delete(client)
        session.commit()
        
        return AuthResponseDetails(
            status_code=200,
            message="Client deleted successfully",
            result=True
        )
    
    except HTTPException as http_exc:
        raise http_exc
        
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while deleting the client")
    
    finally:
        session.close()