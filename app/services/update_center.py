from sqlalchemy import exists, or_,case, func
from sqlalchemy.orm import Session
from app.models.user_models import User
from app.models.center_models import Centers
from app.schemas.center_schemas import CreateCenter
from app.schemas.auth_schemas import AuthResponseDetails
from fastapi import HTTPException
from datetime import datetime

def update_new_center(center_id,request,data,session):
    try:
        # Get user_id from JWT token data
        user_id = data.get('id')
        
        user_validation(center_id,request,session)
        
        center = session.query(Centers).filter(Centers.id == center_id).first()
        if not center:
            raise HTTPException(status_code=404, detail="Center not found")
        
        # Update center information
        center.client_id = request.client_id
        center.name = request.name
        center.center_type = request.center_type
        center.mobile = request.mobile
        center.email = request.email
        center.address_line = request.address_line
        center.city = request.city
        center.state = request.state
        center.zip_code = request.zip_code
        center.updated_at = datetime.now()
        center.updated_by = user_id
        
        session.commit()
        
        return AuthResponseDetails(
            status_code=200,
            message="Center updated successfully",
            result=True
        )
        
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=400, detail="An error occurred while updating the center")
    
    finally:
        session.close()
    
def user_validation(center_id,request, session):
    center_match = session.query(
        func.max(case((Centers.email == request.email, 1), else_=0)).label("email"),
        func.max(case((Centers.mobile == request.mobile, 1), else_=0)).label("mobile")
    ).filter(Centers.id != center_id,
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