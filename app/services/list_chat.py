from datetime import datetime
from fastapi.exceptions import HTTPException
from sqlalchemy import or_, func, and_
from app.models.student_models import Student
from app.models.chat_models import Chat
from app.schemas.chat_schemas import ChatListResponse
from app.crud.center_head_crud import get_centerhead_details
from app.utils.generate_code import convert_to_ist

def list_chat_messages(student_id,data,session):
    try:
        role = data.get("role")
        id = data.get("id")
        chat = []

        if role == 3:
            center = get_centerhead_details(session, {'id': id})
            students = session.query(Student.id,Student.name,Student.parent_id).filter(Student.center_id == center.center_id, Student.is_deleted == False).all()

            for student in students:
            
                chat_list = session.query(Chat).filter(or_(and_(Chat.sender_id == id, Chat.receiver_id == student.id),
                                                           and_(Chat.sender_id == student.id, Chat.receiver_id == id))).all()
                
                if chat_list:
                    chat_history = {
                        'id': student.id,
                        'name': student.name,
                        'parent_id': student.parent_id,
                        'messages': [
                            {
                                "message_id": chat.id,
                                "role": chat.role,
                                "session_id": chat.session_id,
                                "sender_id": chat.sender_id,
                                "receiver_id": chat.receiver_id,
                                "messages": chat.messages,
                                "seen": chat.seen,
                                "created_at": convert_to_ist(chat.created_at)
                            } for chat in chat_list
                        ]
                    }
                    chat.append(chat_history)
                        
                else:
                    chat_history = {
                            "id": student.id,
                            "name": student.name,
                            "parent_id":student.parent_id,
                            "messages": None
                        }
                    
                    chat.append(chat_history)
        
        elif role == 5 and student_id:
            student = session.query(Student.id,Student.name,Student.parent_id,Student.center_id).filter(Student.id == student_id, Student.parent_id == id).first()
            chat_list = session.query(Chat).filter(or_(Chat.sender_id == student.id, Chat.receiver_id == student.id)).all()
            if chat_list:
                chat_history = {
                        'id':student.id,
                        'name':student.name,
                        'parent_id':student.parent_id,
                        'messages':[
                            {
                                "message_id": chat.id,
                                "role": chat.role,
                                "session_id": chat.session_id,
                                "sender_id": chat.sender_id,
                                "receiver_id": chat.receiver_id,
                                "messages": chat.messages,
                                "seen": chat.seen,
                                "created_at": convert_to_ist(chat.created_at)
                            } for chat in chat_list
                        ]
                    }
                chat.append(chat_history)
            else:
                centerhead = get_centerhead_details(session, {'center_id': student.center_id})
                chat_history = {
                            "id": centerhead.id,
                            "name": centerhead.name,
                            "messages": None
                        }
                    
                chat.append(chat_history)
        else:
            raise HTTPException(status_code=403, detail="Unauthorized access")

        chat.sort(key=lambda ch: (max(
                                        datetime.strptime(m["created_at"], "%d-%m-%Y, %I:%M %p")
                                        for m in ch["messages"]
                                    )if ch["messages"] else datetime.min), reverse=True)  
        
        return chat
    
    except Exception as e:
        raise

    except Exception as e:
        raise HTTPException(status_code=400, detail="Error fetching chat messages")
    
    finally:
        session.close()
    
