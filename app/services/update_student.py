from sqlalchemy import or_
from fastapi.exceptions import HTTPException
from app.crud.user_crud import get_user_details_by_id
from app.crud.student_crud import check_student_aadhar_exists
from app.crud.parent_crud import get_parent_details_by_id
from app.crud.role_crud import get_role_name
from app.models.user_models import User
from app.models.parents_models import Parent
from app.models.student_models import Student
from app.utils.send_mail import send_email
from app.utils.generate_id import generate_student_id
from app.utils.auth_utils import get_hashed_password
from app.utils.generate_code import generate_temp_password

def update_student_record(parent_id,request,data,session):
    try:
        is_email_update = False
        parent = session.query(Parent).filter(Parent.id == parent_id).first()
        if not parent:
            raise HTTPException(status_code=404, detail="Student not found")
        
        detail = ''
        if get_user_details_by_id(session, parent_id, {'mobile': request.parent.mobile}):    
            detail += 'mobile'
        if get_user_details_by_id(session, parent_id, {'email': request.parent.email}):
            if detail == '':
                detail += 'email'
            else:
                detail += ' & email'
        if get_parent_details_by_id(session, parent_id, {'company_email': request.parent.company_email, 'is_deleted': False}):
            if detail == '':
                detail += 'company email'
            else:
                detail += ' & company email'
        if request.parent.aadhar_card and get_parent_details_by_id(session, parent_id, {'aadhar_card': request.parent.aadhar_card, 'is_deleted': False}):
            if detail == '':
                detail += 'aadhar card'
            else:
                detail += ' & aadhar card'

        if detail != '':
            raise HTTPException(status_code=400, detail=detail + ' already exists')
        
        if parent.email != request.parent.email:
            is_email_update = True
            password = generate_temp_password(request.parent.email)
            hashed_password = get_hashed_password(password)

        parent.name = request.parent.parent_name
        parent.age = request.parent.age
        parent.mobile = request.parent.mobile
        parent.email = request.parent.email
        parent.company_email = request.parent.company_email
        parent.aadhar_card = request.parent.aadhar_card
        parent.client_id = request.parent.client_id
        # Update student details
        for student in request.students:
            if student.aadhar_card:
                duplicate = check_student_aadhar_exists(session,student.aadhar_card,current_student_id=student.id)
                if duplicate:
                    raise HTTPException(status_code=400, detail=f"Aadhar number {student.aadhar_card} already used by student {duplicate.id}")
                
            stud = session.query(Student).filter(Student.id == student.id, Student.is_deleted == False).first()
            if stud and stud.id:
                stud.name = student.name if student.name else stud.name
                stud.mother_name = student.mother_name if student.mother_name else stud.mother_name
                stud.father_name = student.father_name if student.father_name else stud.father_name
                stud.date_of_birth = student.date_of_birth if student.date_of_birth else stud.date_of_birth
                stud.age = student.age if student.age else stud.age
                stud.aadhar_card = student.aadhar_card if student.aadhar_card else stud.aadhar_card
                stud.gender = student.gender if student.gender else stud.gender
                stud.center_id = student.center_id if student.center_id else stud.center_id
                stud.address_line = student.address_line if student.address_line else stud.address_line
                stud.city = student.city if student.city else stud.city
                stud.state = student.state if student.state else stud.state
                stud.zip_code = student.zip_code if student.zip_code else stud.zip_code
                stud.updated_by = data["id"]
                session.commit()

            else:
                student_id = generate_student_id(session)
                if student.aadhar_card:
                    duplicate = check_student_aadhar_exists(session, student.aadhar_card)
                    if duplicate:
                        raise HTTPException(status_code=400,detail=f"Aadhar number {student.aadhar_card} already used by student {duplicate.id}")
                    
                student = Student(
                    id = student_id,
                    parent_id=parent_id,
                    name=student.name,
                    mother_name=student.mother_name,
                    father_name=student.father_name,
                    date_of_birth=student.date_of_birth,
                    age=student.age,
                    gender=student.gender,
                    aadhar_card=student.aadhar_card,
                    birth_certificate= student.birth_certificate,
                    vaccine_certificate=student.vaccine_certificate,
                    center_id=student.center_id,
                    address_line=student.address_line,
                    city=student.city,
                    state=student.state,
                    zip_code=student.zip_code,
                    created_by=data["id"],
                    updated_by=data["id"]
                    )
                session.add(student)
                session.commit()

        session.query(User).filter(User.user_id == parent_id).update({
                                                                    "name": request.parent.parent_name,
                                                                    "mobile": request.parent.mobile,
                                                                    "email": request.parent.email,
                                                                    "password": hashed_password if is_email_update else User.password,
                                                                    "updated_by": data["id"]
                                                                    })
        session.commit()
        session.close()

        if is_email_update:
            to_email_id = request.parent.email
            subject = "Your Account Email Has Been Updated"
            content = f"""
<html>
<body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px; margin: 0;">
<div style="max-width: 600px; background-color: #ffffff; margin: auto; padding: 30px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.05);">

<div style="text-align: right;">
<img src="cid:logoimage" alt="Littlespark Logo" style="height: 40px;" />
</div>

<p style="font-size: 16px; color: #333;">Greetings from <strong>Little Sparks Global</strong>,</p>

<p style="font-size: 16px;">Your account email address has been successfully updated.</p>

<div style="background-color: #f8f9fa; padding: 20px; border-radius: 6px; margin: 20px 0; border-left: 4px solid #1a73e8;">
<p style="font-size: 16px; margin: 0;"><strong>Account Update Summary:</strong></p>
<ul style="font-size: 16px; margin: 10px 0; padding-left: 20px;">
<li>New email address: <strong>{to_email_id}</strong></li>
<li>A new temporary password has been generated for security</li>
</ul>
</div>

<p style="font-size: 16px;"><strong>To access your account with the new email:</strong></p>
<ol style="font-size: 16px; padding-left: 20px;">
<li>Download the <strong>Little Sparks Global</strong> mobile app from the Google Play Store or Apple App Store:
<div style="margin: 15px 0; text-align: left;">
<a href="https://play.google.com/store/apps/details?id=com.app.littlesparks" target="_blank" style="text-decoration: none; margin-right: 10px;">
<img src="cid:google_play_badge" alt="Get it on Google Play" style="height: 40px; vertical-align: middle;" />
</a>
<a href="https://apps.apple.com/in/app/little-sparks/id6752648275" target="_blank" style="text-decoration: none;">
<img src="cid:app_store_badge" alt="Download on the App Store" style="height: 40px; vertical-align: middle;" />
</a>
</div>
</li>
<li>Open the app and enter the following credentials:
<ul style="margin: 10px 0; padding-left: 20px;">
<li>Email: <strong>{to_email_id}</strong></li>
<li>Temporary password: <strong>{password}</strong></li>
</ul>
</li>
<li>After logging in, tap on <strong>"Forgot Password"</strong> to set your new password.</li>
</ol>

<div style="background-color: #fff3cd; padding: 15px; border-radius: 6px; margin: 20px 0; border: 1px solid #ffeaa7;">
<p style="font-size: 14px; margin: 0; color: #856404;">
<strong>Security Notice:</strong> If you did not request this email change, please contact our support team immediately.
</p>
</div>

<p style="font-size: 16px;">If you need any assistance or have concerns about this change, feel free to contact our support team at <a href="mailto:sathish@littlesparksglobal.com" style="color: #1a73e8;">sathish@littlesparksglobal.com</a>.</p>

<p style="font-size: 16px; margin-top: 30px;">
Thank you for trusting us with your child's education!<br/>
Warm regards,<br/>
<strong>The Little Sparks Global Team</strong>
</p>
</div>
</body>
</html>
"""
            send_email(to_email_id,subject,content)
        return {'message': 'Student record updated successfully'}
    except Exception as e:
        raise
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error Occured while update student")
    finally:
        session.close()