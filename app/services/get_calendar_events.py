from datetime import datetime
from sqlalchemy import extract
from fastapi.exceptions import HTTPException
from app.crud.center_head_crud import get_centerhead_details
from app.crud.client_crud import get_center_details, get_client_details
from app.crud.parent_crud import get_student_info
from app.models.event_models import Event 
from sqlalchemy import or_, func, and_

def get_calendar_events(month,student_id,data,db):
    try:
        user_id = data.get('id')
        role = data.get('role')
        month = datetime.strptime(month, "%B %Y")

        if role in [1,2]:
            events = db.query(Event).filter(extract('month', Event.start_date) == month.month,
                                            extract('year', Event.start_date) == month.year).all()

        elif role == 3:
            center_head = get_centerhead_details(db, {'id': user_id})
            client = get_center_details(db, {'id': center_head.center_id})
            events = db.query(Event).filter(
                or_(
                    and_(Event.client_id == '', Event.center_id == ''),
                    and_(Event.client_id == '', Event.center_id == center_head.center_id),
                    and_(Event.client_id == client.client_id, Event.center_id == ''),
                    and_(Event.client_id == client.client_id, Event.center_id == center_head.center_id)
                ),
                extract('month', Event.start_date) == month.month,
                extract('year', Event.start_date) == month.year
            ).all()
            
        elif role == 4:
            events = db.query(Event).filter(or_(Event.client_id == '', Event.client_id == user_id),
                                            extract('month', Event.start_date) == month.month,
                                            extract('year', Event.start_date) == month.year).all()

        elif role == 5:
            student = get_student_info(db, {'id': student_id})
            client = get_center_details(db, {'id': student.center_id})
            events = db.query(Event).filter(
                or_(
                    and_(Event.client_id == '', Event.center_id == '', func.jsonb_array_length(Event.student_id) == 0),
                    and_(Event.client_id == '', Event.center_id == student.center_id, Event.student_id.op('@>')(f'["{student.id}"]')),
                    and_(Event.client_id == '', Event.center_id == student.center_id, func.jsonb_array_length(Event.student_id) == 0),
                    and_(Event.client_id == client.client_id, Event.center_id == '', func.jsonb_array_length(Event.student_id) == 0),
                    and_(Event.client_id == client.client_id, Event.center_id == student.center_id, func.jsonb_array_length(Event.student_id) == 0),
                    and_(Event.client_id == '', Event.center_id == '', Event.student_id.op('@>')(f'["{student.id}"]')),
                    and_(Event.client_id == client.client_id, Event.center_id == student.center_id, Event.student_id.op('@>')(f'["{student.id}"]')),
                    and_(Event.client_id == client.client_id, Event.center_id == '', Event.student_id.op('@>')(f'["{student.id}"]')),
                ),
                extract('month', Event.start_date) == month.month,
                extract('year', Event.start_date) == month.year
            ).all()
        
        event_list = []
        for event in events:
            client_name = get_client_details(db, {'id': event.client_id}) if event.client_id else ""
            center_name = get_center_details(db, {'id': event.center_id}) if event.center_id else ""
            event_data = {
                "id": event.id,
                "title": event.title,
                "description": event.description,
                "start_date": event.start_date,
                "start_time": event.start_time,
                "end_date": event.end_date,
                "end_time": event.end_time,
                "type": event.type,
                "client_id": event.client_id,
                "client_name": client_name.name if client_name else "",
                "center_id": event.center_id,
                "center_name": center_name.name if center_name else "",
                "student_id": event.student_id,
                "is_event_author": event.created_by == user_id
            }
            event_list.append(event_data)

        return event_list
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"An error occurred")
    
    finally:
        db.close()