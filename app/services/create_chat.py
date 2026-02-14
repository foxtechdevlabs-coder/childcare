import pytz
from datetime import datetime
from fastapi.exceptions import HTTPException
from app.models.chat_models import Chat
from app.models.student_models import Student
from app.models.centerhead_models import CenterHead
from app.models.notification_models import Notification
from app.utils.generate_id import generate_session_id

def chat_services(request,data,session):
    try:
        IST = pytz.timezone('Asia/Kolkata')
        role = data.get("role")
        session_id = generate_session_id()

        if role == 3 and not session.get(Student, request.receiver_id):
            raise HTTPException(status_code=404, detail="Receiver not found")

        chat = Chat(
            role=role,
            session_id=session_id,
            sender_id=request.sender_id,
            receiver_id=request.receiver_id,
            messages=request.messages,
            created_at = datetime.now(IST),
            updated_at = datetime.now(IST)
        )

        session.add(chat)
        session.commit()
        session.close()

        receiver_id = session.get(Student, request.receiver_id).parent_id if role == 3 else request.receiver_id
        new_notification = Notification(
            title = f"New Message from {data.get('name')}",
            type = "Chat",
            message = request.messages,
            user_id = {'receiver_id': receiver_id}
        )
        session.add(new_notification)
        session.commit()
        session.refresh(new_notification)
        
        return {
            "message": "Chat created successfully",
            "data": {
                "session_id": session_id,
                "sender_id": request.sender_id,
                "receiver_id": request.receiver_id,
                "messages": request.messages
            }
        }
    
    except HTTPException:
        raise
   
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error Occurred")
    finally:
        session.close()