from fastapi.routing import APIRouter
from app.api.v1.endpoints.auth_controller import auth_router
from app.api.v1.endpoints.user_controller import user_router
from app.api.v1.endpoints.dashboard_controller import dashboard_router
from app.api.v1.endpoints.student_controller import student_router
from app.api.v1.endpoints.client_controller import client_router
from app.api.v1.endpoints.event_controller import event_router
from app.api.v1.endpoints.center_controller import center_router
from app.api.v1.endpoints.leave_controller import leave_router
from app.api.v1.endpoints.centerhead_controller import centerhead_router
from app.api.v1.endpoints.activity_controller import activity_router
from app.api.v1.endpoints.chat_controller import chat_router
from app.api.v1.endpoints.attendance_controller import attendance_router
from app.api.v1.endpoints.slot_controller import slot_router
from app.api.v1.endpoints.announcement_controller import announcement_router
from app.api.v1.endpoints.feed_controller import feed_router
from app.api.v1.endpoints.milestones_controller import milestones_router

api_v1 = APIRouter()

api_v1.include_router(auth_router, prefix="/auth", tags=["Authentication"])
api_v1.include_router(user_router, prefix="/users", tags=["Users"])
api_v1.include_router(dashboard_router, prefix="/dashboard", tags=["Dashboard"])
api_v1.include_router(student_router, prefix="/student", tags=["Student"])
api_v1.include_router(client_router, prefix="/client", tags=["Client"])
api_v1.include_router(event_router, prefix="/event", tags=["Event"])
api_v1.include_router(center_router, prefix="/center", tags=["Center"])
api_v1.include_router(leave_router, prefix="/leave", tags=["Leave"])
api_v1.include_router(centerhead_router, prefix="/centerhead", tags=["Center Head"])
api_v1.include_router(activity_router, prefix="/activity", tags=["Activity"])
api_v1.include_router(chat_router, prefix="/chat", tags=["Chat"])
api_v1.include_router(attendance_router, prefix="/attendance", tags=["Attendance"])
api_v1.include_router(slot_router, prefix="/slot", tags=["Slots"])
api_v1.include_router(announcement_router, prefix="/announcement", tags=["Announcement"])
api_v1.include_router(feed_router, prefix="/feed", tags=["Feed"])
api_v1.include_router(milestones_router, prefix="/milestones", tags=["Milestones"])
