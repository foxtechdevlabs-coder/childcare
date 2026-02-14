from fastapi.exceptions import HTTPException
from app.crud.user_crud import get_user_details
from app.crud.parent_crud import get_parent_info
from app.crud.student_crud import check_student_aadhar_exists
from app.models.student_models import Student
from app.models.user_models import User
from app.models.parents_models import Parent
from app.utils.generate_id import generate_student_id, generate_parent_id, generate_user_id
from app.utils.auth_utils import get_hashed_password
from app.utils.send_mail import send_email
from app.utils.generate_code import generate_temp_password

def create_student_record(request,data,session):
    try:
        user_id = generate_user_id(session)
        parent_id = generate_parent_id(session)
        password = generate_temp_password(request.parent.email)
        hash_password = get_hashed_password(password)

        detail = ''
        if get_user_details(session, {'mobile': request.parent.mobile}):
            detail += 'mobile'
        if get_user_details(session, {'email': request.parent.email}):
            if detail == '':
                detail += 'email'
            else:
                detail += ' & email'
        if get_parent_info(session, {'company_email': request.parent.company_email}):
            if detail == '':
                detail += 'company email'
            else:
                detail += ' & company email'
        if request.parent.aadhar_card and get_parent_info(session, {'aadhar_card': request.parent.aadhar_card}):
            if detail == '':
                detail += 'aadhar number'
            else:
                detail += ' & aadhar number'
        if detail != '':
            raise HTTPException(status_code=400, detail=detail + ' already exists')
        
        parent = Parent(
            id = parent_id,
            name = request.parent.parent_name,
            mobile = request.parent.mobile,
            email = request.parent.email,
            company_email = request.parent.company_email,
            password = hash_password,
            role = 5,
            client_id = request.parent.client_id,
            aadhar_card = request.parent.aadhar_card,
            created_by = data["id"],
            updated_by = data["id"])
        session.add(parent)
        session.commit()
        session.close()

        for stud in request.students:
          student_id = generate_student_id(session)
          if stud.aadhar_card:
            duplicate = check_student_aadhar_exists(session, stud.aadhar_card)
            if duplicate:
                raise HTTPException(status_code=400,detail=f"Aadhar number {stud.aadhar_card} already used by student {duplicate.id}")
                    
          students = Student(
              id = student_id,
              parent_id = parent_id,
              name = stud.name,
              mother_name = stud.mother_name,
              father_name = stud.father_name,
              date_of_birth = stud.date_of_birth,
              age = stud.age,
              gender = stud.gender,
              aadhar_card = stud.aadhar_card,
              birth_certificate = stud.birth_certificate,
              vaccine_certificate = stud.vaccine_certificate,
              center_id = stud.center_id,
              address_line = stud.address_line,
              city = stud.city,
              state = stud.state,
              zip_code = stud.zip_code,
              created_by = data["id"],
              updated_by = data["id"])
          session.add(students)
          session.commit()    
          session.close()

        user = User(
            id=user_id,
            user_id=parent_id,
            name=request.parent.parent_name,
            mobile=request.parent.mobile,
            email=request.parent.email,
            password=hash_password,
            role=5,
            created_by=data.get('id'),
            updated_by=data.get('id')
        )
        session.add(user)
        session.commit()
        session.refresh(user)

        to_email_id=request.parent.email
        subject = "Welcome to Little Sparks Global – Your Account is Ready!"
        content = f"""
<html>
  <body style="font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px; margin: 0;">
    <div style="max-width: 600px; background-color: #ffffff; margin: auto; padding: 30px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.05);">
      
      <!-- Logo -->
      <div style="text-align: right;">
        <img src="cid:logoimage" alt="Littlespark Logo" style="height: 40px;" />
      </div>
      
      <!-- Greeting -->
      <p style="font-size: 16px; color: #333;">Greetings from <strong>Little Sparks Global</strong>,</p>
      
      <p style="font-size: 16px;">We're excited to have you on board!</p>
      
      <!-- Steps -->
      <p style="font-size: 16px;"><strong>To get started:</strong></p>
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
      
      <!-- Support -->
      <p style="font-size: 16px;">If you need any assistance, feel free to contact our support team at <a href="mailto:sathish@littlesparksglobal.com" style="color: #1a73e8;">sathish@littlesparksglobal.com</a>.</p>
      
      <!-- Footer -->
      <p style="font-size: 16px; margin-top: 30px;">
        Welcome aboard!<br/>
        Warm regards,<br/>
        <strong>The Little Sparks Global Team</strong>
      </p>
    </div>
  </body>
</html>
"""
        send_email(to_email_id,subject,content)
        
        return {'message': 'Student created successfully'}
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail="An error occurred while creating the student")
    
    finally:
        session.close()