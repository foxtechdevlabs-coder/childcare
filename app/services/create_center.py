from sqlalchemy import exists, or_,case, func
from datetime import datetime
from fastapi import HTTPException
from app.models.user_models import User
from app.models.center_models import Centers
from app.models.parent_slots_models import ParentSlots
from app.schemas.auth_schemas import AuthResponseDetails
from app.utils.generate_id import generate_center_id

def create_new_center(request, data, session):
    try:
        user_id = data.get('id')
        user_validation(request,session)
        center_id = generate_center_id(session)
        new_center = Centers(
            id=center_id,
            client_id=request.client_id,
            name=request.name,
            center_type=request.center_type,
            mobile=request.mobile,
            email=request.email,
            no_of_slots=request.no_of_slots,
            available_slots_per_month=request.available_slots_per_month,
            address_line=request.address_line,
            city=request.city,
            state=request.state,
            zip_code=request.zip_code,
            created_by=user_id,
            updated_by=user_id
        )
        
        session.add(new_center)
        session.commit()

        return AuthResponseDetails(
            status_code=200,
            message="Center created successfully",
            result=True
        )
    
    except HTTPException as http_exc:
        raise http_exc
        
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while creating the center")
    
    finally:
        session.close()

        
def user_validation(request, session):
    center_match = session.query(
        func.max(case((Centers.email == request.email, 1), else_=0)).label("email"),
        func.max(case((Centers.mobile == request.mobile, 1), else_=0)).label("mobile")
    ).filter(
        or_(
            Centers.email == request.email,
            Centers.mobile == request.mobile
        )
    ).one()

    user_match = session.query(
        func.max(case((User.email == request.email, 1), else_=0)).label("email"),
        func.max(case((User.mobile == request.mobile, 1), else_=0)).label("mobile")
    ).filter(
        or_(
            User.email == request.email,
            User.mobile == request.mobile
        )
    ).one()

    detail = ''
    if center_match.email or user_match.email:
        detail += 'email'
    if center_match.mobile or user_match.mobile:
        if detail == '':
            detail += 'mobile'
        else:
            detail += ' & mobile'

    if detail:
        raise HTTPException(status_code=400, detail=f"{detail} already exists")