import asyncio
from datetime import date
from fastapi.exceptions import HTTPException
from sqlalchemy.sql.expression import func
from sqlalchemy import func

from app.models.parenting_facts_models import ParentingFact
from app.models.centerhead_models import CenterHead
from app.models.student_models import Student
from app.models.dhinasari_activity_models import DhinasariActivity
from app.services.fetch_all_feeds import get_all_feeds
from app.services.student_attendance_info import student_attendance_info

async def parent_dashboard_details(student_id,data,session):
    try:
        role = data.get('role')
        if role != 5:
            raise HTTPException(status_code=403, detail="Access denied. Only parents can access this endpoint.")
        
        # Run all independent functions concurrently
        facts, feeds, attendance, activities = await asyncio.gather(
            get_parenting_facts(session),
            get_parent_feed(data, session),
            student_attendance(student_id, data, session),
            daily_activity(student_id, data, session),
        )

        return {
            "parenting_facts": facts,
            "feeds": feeds,
            "attendance": attendance,
            "daily_activity": activities,
        }
    
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(
            status_code=400,
            detail="Error fetching parent dashboard details"
        )
    finally:
        session.close()
    
async def get_parenting_facts(session):
    try:
        facts = session.query(ParentingFact).order_by(func.random()).first()
        session.close()
        return facts
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving parenting facts")
    
async def get_parent_feed(data,session):
    try:
        feeds = get_all_feeds(1, 3, data, session)
        session.close()
        return feeds
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving feeds")
    
async def student_attendance(student_id,data,session):
    try:
        attendance = student_attendance_info(student_id, date.today(), data, session)
        session.close()
        return attendance
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving student attendance")

async def daily_activity(student_id,data,session):
    try:
        last_completed = None
        next_upcoming = None
        activities = (
                        session.query(DhinasariActivity)
                        .join(CenterHead, DhinasariActivity.centerhead_id == CenterHead.id)
                        .join(Student, CenterHead.center_id == Student.center_id)
                        .filter(Student.id == student_id, DhinasariActivity.date == date.today())
                        .first()
                     )
        
        if activities:
            for i, act in enumerate(activities.activity):
                if act["status"] == "Completed":
                    last_completed = act
                    # reset next upcoming since we want after *latest* completed
                    next_upcoming = None  
                elif act["status"] == "Upcoming" and last_completed and not next_upcoming:
                    next_upcoming = act

            result = {
                "last_completed": last_completed,
                "next_upcoming": next_upcoming,
            }

        else:   
            result = {
                "last_completed": None,
                "next_upcoming": {
                                    'activity': 'Breakfast',
                                    'time': '08:30 AM - 09:30 AM',
                                    'status': 'Upcoming',
                                    'icon': { 'component': 'FontAwesome6', 'name': 'bowl-rice', 'color': '#E8C997' },
                                 }}

        return result
            
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving daily activities")