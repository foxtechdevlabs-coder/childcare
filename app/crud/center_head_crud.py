from sqlalchemy.orm import Session
from app.models.student_models import Student
from app.models.centerhead_models import CenterHead

def get_centerhead_details(db,filter):
    center_head = db.query(CenterHead).filter_by(**filter).first()
    return center_head

def get_center_id(db,centerhead_id):
    centerhead = db.query(CenterHead.center_id).filter(CenterHead.id == centerhead_id).first()
    return centerhead

def get_centerhead_id_by_parent(session, parent_id):
    centerhead = session.query(CenterHead).join(Student, Student.center_id == CenterHead.center_id).filter(Student.parent_id == parent_id).first()
    if centerhead:
        return centerhead.id
    return None

