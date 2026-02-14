from fastapi.routing import APIRouter
from fastapi import Depends
from app.utils.auth_utils import JWTBearer
from app.core.db import get_db
from app.schemas.auth_schemas import AuthResponseDetails
from app.schemas.client_schemas import ClientDetails
from app.services.create_client import create_new_client
from app.services.list_client import list_client_history
from app.services.update_client import update_new_client
from app.services.delete_client import delete_existing_client
from app.services.client_activity import update_client_activity
from app.schemas.client_schemas import ClientHistoryDetails
from sqlalchemy.orm import Session

client_router = APIRouter()

@client_router.post("/create_client", response_model=AuthResponseDetails)
async def create_client(request:ClientDetails,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return create_new_client(request,data,session)

@client_router.get("/client_history", response_model=list[ClientHistoryDetails])
async def list_client(data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return list_client_history(data,session)

@client_router.put("/update_client/{client_id}", response_model=AuthResponseDetails)
async def update_client(client_id: str,request:ClientDetails,data:object=Depends(JWTBearer()),session: Session = Depends(get_db)):
    return update_new_client(client_id,request, data,session)

@client_router.delete("/delete_client/{client_id}", response_model=AuthResponseDetails)
async def delete_client(client_id: str,data:object=Depends(JWTBearer()), session: Session = Depends(get_db)):
    return delete_existing_client(client_id,data, session)

@client_router.put("/client_activity", response_model=AuthResponseDetails)
async def client_activity(client_id: str, is_active: bool, data: object = Depends(JWTBearer()), session: Session = Depends(get_db)):
    return update_client_activity(client_id, is_active, data, session)