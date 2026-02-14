from datetime import datetime, timedelta
from sqlalchemy import or_,and_, func
from sqlalchemy.orm import outerjoin
from fastapi.exceptions import HTTPException
from app.crud.client_crud import get_center_details
from app.crud.center_head_crud import get_center_id
from app.crud.student_crud import get_student_id
from app.models.notification_models import Notification
from app.models.notification_reads_models import NotificationRead

def get_notification_details(offset,limit,data,session):
    try:
        id = data.get('id')
        role = data.get('role')
        offset = int(offset - 1)
        center_id = ''
        student_id = ''
        one_month_ago = datetime.now() - timedelta(days=30)

        if role in [1, 2]:
            notifications_query = session.query(
                Notification,
                NotificationRead.is_read,
            ).outerjoin(
                NotificationRead,
                and_(
                    NotificationRead.notification_id == Notification.id,
                    NotificationRead.user_id == id
                )
            ).filter(Notification.created_at >= one_month_ago,
                or_(
                    Notification.type == 'Event',
                    Notification.user_id["role_id"].contains([role]),
                )).order_by(Notification.id.desc()).offset(offset).limit(limit).all()
        
        elif role == 3:
            centerhead = get_center_id(session,id)
            center_id = centerhead.center_id
            client = get_center_details(session, {'id': center_id})
            notifications_query = session.query(
                Notification,
                NotificationRead.is_read,
            ).outerjoin(
                NotificationRead,
                and_(
                    NotificationRead.notification_id == Notification.id,
                    NotificationRead.user_id == id
                )
            ).filter(Notification.created_at >= one_month_ago,
                or_(
                    and_(Notification.user_id["client_id"].astext == '', Notification.user_id["center_id"].astext == ''),
                    and_(Notification.user_id["client_id"].astext == '', Notification.user_id["center_id"].astext == center_id),
                    and_(Notification.user_id["client_id"].astext == client.client_id, Notification.user_id["center_id"].astext == ''),
                    and_(Notification.user_id["client_id"].astext == client.client_id, Notification.user_id["center_id"].astext == center_id),
                    Notification.user_id["role_id"].contains([role]),
                    Notification.user_id["receiver_id"].astext == id
                )).order_by(Notification.id.desc()).offset(offset).limit(limit).all()
        
        elif role == 4:
            notifications_query = session.query(
                Notification,
                NotificationRead.is_read,
            ).outerjoin(
                NotificationRead,
                and_(
                    NotificationRead.notification_id == Notification.id,
                    NotificationRead.user_id == id
                )
            ).filter(
                or_(
                    Notification.user_id["client_id"].astext == id,
                    Notification.user_id["client_id"].astext == '',
                    Notification.user_id["role_id"].contains([role]),
                    Notification.user_id["receiver_id"].astext == id
                )).order_by(Notification.id.desc()).offset(offset).limit(limit).all()

        elif role == 5:
            student = get_student_id(session,id)
            student_id = student.id
            client = get_center_details(session, {'id': student.center_id})
            notifications_query = session.query(
                Notification,
                NotificationRead.is_read,
            ).outerjoin(
                NotificationRead,
                and_(
                    NotificationRead.notification_id == Notification.id,
                    NotificationRead.user_id == id
                )
            ).filter(Notification.created_at >= one_month_ago,
                or_(
                    and_(Notification.user_id["client_id"].astext == '', Notification.user_id["center_id"].astext == '', func.jsonb_array_length(Notification.user_id["student_id"]) == 0),
                    and_(Notification.user_id["client_id"].astext == '', Notification.user_id["center_id"].astext == student.center_id, Notification.user_id["student_id"].astext.contains(student_id)),
                    and_(Notification.user_id["client_id"].astext == '', Notification.user_id["center_id"].astext == student.center_id, func.jsonb_array_length(Notification.user_id["student_id"]) == 0),
                    and_(Notification.user_id["client_id"].astext == client.client_id, Notification.user_id["center_id"].astext == '', func.jsonb_array_length(Notification.user_id["student_id"]) == 0),
                    and_(Notification.user_id["client_id"].astext == client.client_id, Notification.user_id["center_id"].astext == student.center_id, func.jsonb_array_length(Notification.user_id["student_id"]) == 0),
                    and_(Notification.user_id["client_id"].astext == '', Notification.user_id["center_id"].astext == '', Notification.user_id["student_id"].astext.contains(student_id)),
                    and_(Notification.user_id["client_id"].astext == client.client_id, Notification.user_id["center_id"].astext == student.center_id, Notification.user_id["student_id"].astext.contains(student_id)),
                    and_(Notification.user_id["client_id"].astext == client.client_id, Notification.user_id["center_id"].astext == '', Notification.user_id["student_id"].astext.contains(student_id)),
                    Notification.user_id["role_id"].contains([role]),
                    Notification.user_id["receiver_id"].astext == id
                )).order_by(Notification.id.desc()).offset(offset).limit(limit).all()
        
        # Process the query results to include read status
        notifications = []
        for notification, is_read in notifications_query:
            notification_dict = {
                'id': notification.id,
                'title': notification.title,
                'type': notification.type,
                'date': notification.date,
                'time': notification.time,
                'message': notification.message,
                'user_id': notification.user_id,
                'created_at': notification.created_at,
                'is_read': is_read if is_read is not None else False
            }
            notifications.append(notification_dict)
        
        return notifications
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error in fetching notifications")
    finally:
        session.close()