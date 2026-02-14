from app.models.client_models import Client
from app.schemas.client_schemas import ClientHistoryDetails
from typing import List

def list_client_history(data, session) :
    clients = session.query(Client).order_by(Client.updated_at.desc()).all()
    client_history = [
        ClientHistoryDetails(
            id=client.id,
            name=client.name,
            mobile=client.mobile,
            email=client.email,
            logo =client.logo,
            address_line=client.address_line,
            city=client.city,
            state=client.state,
            zip_code=client.zip_code,
            is_active=client.is_active,
            created_at=client.created_at,
            updated_at=client.updated_at
        ) for client in clients
    ]
    
    return client_history