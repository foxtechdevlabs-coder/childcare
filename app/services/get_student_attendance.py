from datetime import time
from sqlalchemy.orm import joinedload
from fastapi.exceptions import HTTPException
from app.models.parents_models import Parent
from app.models.student_models import Student
from app.models.center_models import Centers
from app.models.centerhead_models import CenterHead
from app.models.student_attendance_models import StudentAttendance

def get_student_attendance(date,center_id,data,session):
    try:
        id = data.get("id")
        role = data.get("role")
        
        if role == 1 and center_id:
            students = session.query(Student.id,Student.name,Student.center_id,Student.created_at,Parent.name.label("parent_name")).join(Parent, Student.parent_id == Parent.id).filter(Student.center_id == center_id, Student.is_deleted != True).all()

        elif role == 3:
            students = session.query(Student.id,Student.name,Student.center_id,Student.created_at,Parent.name.label("parent_name")).join(Parent, Student.parent_id == Parent.id).join(CenterHead, Student.center_id == CenterHead.center_id).filter(CenterHead.id == id, Student.is_deleted != True).all()

        elif role == 4:
            if center_id:
                students = session.query(Student.id,Student.name,Student.center_id,Student.created_at,Parent.name.label("parent_name")).join(Parent, Student.parent_id == Parent.id).filter(Student.center_id == center_id, Student.is_deleted != True).all()
            else:
                students = session.query(Student.id,Student.name,Student.center_id,Student.created_at,Parent.name.label("parent_name")).join(Parent, Student.parent_id == Parent.id).join(Centers, Student.center_id == Centers.id).filter(Centers.client_id == id, Student.is_deleted != True).all()
                
        else:
            students = []

        student_attendance_list = []
        for student in students:
            center_head = session.query(CenterHead.id).filter(CenterHead.center_id == student.center_id).first()
            attendance = session.query(StudentAttendance).filter(StudentAttendance.student_id == student.id,
                                                                StudentAttendance.date == date).first()
            
            if student.created_at.date() > date:
                student_attendance = {
                'center_head_id': center_head.id,
                'student_id': student.id,
                'student_name': student.name,
                'parent_name': student.parent_name,
                'date': date,
                'check_in_status': None,
                'check_in_time': None,
                'check_out_status': None,
                'check_out_time': None
                }
                student_attendance_list.append(student_attendance)
            
            elif not attendance:
                student_attendance = {
                'center_head_id': center_head.id,
                'student_id': student.id,
                'student_name': student.name,
                'parent_name': student.parent_name,
                'date': date,
                'check_in_status': False,
                'check_in_time': None,
                'check_out_status': False,
                'check_out_time': None
                }

                student_attendance_list.append(student_attendance)
                db_attendance = student_attendance.copy()
                db_attendance.pop('student_name', None)
                db_attendance.pop('parent_name', None)
                existing_attendance = session.query(StudentAttendance).filter(
                                                                            StudentAttendance.student_id == student.id,
                                                                            StudentAttendance.date == date).count() > 0
                if not existing_attendance:
                    new_instance = StudentAttendance(**db_attendance)
                    session.add(new_instance)
                    session.commit()
                    session.close()

            else:
                student_attendance = {
                    'center_head_id': center_head.id,
                    'student_id': student.id,
                    'student_name': student.name,
                    'parent_name': student.parent_name,
                    'date': attendance.date,
                    'check_in_status': attendance.check_in_status,
                    'check_in_time': attendance.check_in_time,
                    'check_out_status': attendance.check_out_status,
                    'check_out_time': attendance.check_out_time
                }
                student_attendance_list.append(student_attendance)
        
        student_attendance_list = sorted(
            student_attendance_list,
            key=lambda x: x["check_out_time"] or x["check_in_time"] or time.min,
            reverse=True)
        
        return student_attendance_list
        
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving student attendance")
    finally:
        session.close()