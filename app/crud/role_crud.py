from sqlalchemy.orm import Session
from app.models.roles_models import Role

def get_role_name(db,role_id):
    role_name = db.query(Role).filter(Role.id == role_id).first()
    return role_name