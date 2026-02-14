from datetime import date, datetime
from sqlalchemy.orm import Session
from sqlalchemy import func, case, extract
from app.models.user_models import User
from app.models.center_models import Centers
from app.models.centerhead_models import CenterHead
from app.models.centerhead_attendance_models import CenterHeadAttendance
from app.models.student_attendance_models import StudentAttendance
from app.models.student_models import Student
from app.models.client_models import Client
from app.models.feedback_models import Feedback

def get_total_clients(db: Session):
    return db.query(Client).count()

def get_total_centers(db: Session):
    return db.query(Centers).count()

def get_total_students(db: Session):
    return db.query(Student).filter(Student.is_deleted != True).count()

def get_total_center_heads(db: Session):
    return db.query(User).filter(User.role == 3).count()

def get_students_count_by_center(db,center):
    value = db.query(Student).filter(Student.center_id == center, Student.is_deleted != True).count()
    if not value:
        return 0
    return value

def feedback_status_count(month,data,session):
    month = datetime.strptime(month, "%B %Y")

    feedback_stats = session.query(
                            func.count(Feedback.id).label("total_feedback"),
                            func.count(case((Feedback.resolved == True, 1))).label("resolved_feedback"),
                            func.count(case((Feedback.resolved == False, 1))).label("pending_feedback"),
                            ).filter(extract('month', Feedback.updated_at) == month.month,
                                     extract('year', Feedback.updated_at) == month.year).one()
    
    return {
        "total_feedback": feedback_stats.total_feedback,
        "resolved_feedback": feedback_stats.resolved_feedback,
        "pending_feedback": feedback_stats.pending_feedback
    }


def get_centerheads_count_by_center(db,center):
    centerhead = db.query(CenterHead.id,CenterHead.name).filter(CenterHead.center_id == center).first()
    if centerhead:
        centerhead_present_count = db.query(CenterHeadAttendance).filter(CenterHeadAttendance.date == date.today(), CenterHeadAttendance.check_in_status == True, CenterHeadAttendance.center_head_id == centerhead.id).count()
        student_present_count = db.query(StudentAttendance).filter(StudentAttendance.date == date.today(), StudentAttendance.check_in_status == True, StudentAttendance.center_head_id == centerhead.id).count()
        return {'centerhead_name': centerhead.name,
                'centerhead_count': 1,
                'centerhead_present_count': centerhead_present_count,
                'student_present_count': student_present_count}
    
    else:
        return {'centerhead_name': '',
                'centerhead_count': 0,
                'centerhead_present_count': 0,
                'student_present_count': 0}
