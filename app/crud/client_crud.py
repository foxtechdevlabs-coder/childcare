from sqlalchemy.orm import Session
from app.models.center_models import Centers
from app.models.client_models import Client

def get_client_details(db, filter):
    client = db.query(Client).filter_by(**filter).first()
    return client

def get_center_details(db,filter):
    center = db.query(Centers).filter_by(**filter).first()
    return center

def get_all_centers(db,filter):
    center = db.query(Centers).filter_by(**filter).all()
    return center