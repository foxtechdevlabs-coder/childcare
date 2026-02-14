from random import randint
from sqlalchemy import func, cast, Integer
from app.models.user_models import User
from app.models.student_models import Student
from app.models.parents_models import Parent
from app.models.client_models import Client
from app.models.center_models import Centers
from app.models.centerhead_models import CenterHead

def generate_session_id():
    session_id = randint(10000, 99999)
    return session_id

def generate_student_id(session):
    max_id = session.query(func.max(cast(func.substr(Student.id, 5), Integer))).scalar()
    student_max_id = (max_id or 0) + 1
    student_id = f"STUD{str(student_max_id).zfill(3)}"
    session.close()
    return student_id

def generate_parent_id(session):
    max_id = session.query(func.max(cast(func.substr(Parent.id, 4), Integer))).scalar()
    parent_max_id = (max_id or 0) + 1
    parent_id = f"PNT{str(parent_max_id).zfill(3)}"
    session.close()
    return parent_id

def generate_client_id(session):
    max_id = session.query(func.max(cast(func.substr(Client.id, 4), Integer))).scalar()
    client_max_id = (max_id or 0) + 1
    client_id = f"CLI{str(client_max_id).zfill(3)}"
    session.close()
    return client_id

def generate_center_id(session):
    max_id = session.query(func.max(cast(func.substr(Centers.id, 4), Integer))).scalar()
    center_max_id = (max_id or 0) + 1
    center_id = f"CTR{str(center_max_id).zfill(3)}"
    session.close()
    return center_id

def generate_user_id(session):
    max_id = session.query(func.max(cast(func.substr(User.id, 4), Integer))).scalar()
    user_max_id = (max_id or 0) + 1
    user_id = f"USR{str(user_max_id).zfill(3)}"
    session.close()
    return user_id

def generate_centerhead_id(session):
    max_id = session.query(func.max(cast(func.substr(CenterHead.id, 4), Integer))).scalar()
    centerhead_max_id = (max_id or 0) + 1
    centerhead_id = f"CHD{str(centerhead_max_id).zfill(3)}"
    session.close()
    return centerhead_id