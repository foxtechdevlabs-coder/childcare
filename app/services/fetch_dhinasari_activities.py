from datetime import date
from fastapi.exceptions import HTTPException
from app.models.centerhead_models import CenterHead
from app.models.student_models import Student
from app.models.dhinasari_activity_models import DhinasariActivity

def get_dhinasari_activities(data, session):
    try:
        role = data.get("role")
        if role == 3:
            centerhead_id = data.get("id") 
        elif role == 5:
            id = session.query(CenterHead.id).join(Student, CenterHead.center_id == Student.center_id).filter(Student.parent_id == data.get("id")).first()
            centerhead_id = id[0]
    
        activities = session.query(DhinasariActivity).filter(DhinasariActivity.centerhead_id == centerhead_id, DhinasariActivity.date == date.today()).first()

        if activities:  
            return activities

        else:   
            new_instance = DhinasariActivity(
                centerhead_id=centerhead_id,
                date=date.today(),
                activity=[
                    {
                        'activity': 'Breakfast',
                        'time': '08:30 AM - 09:30 AM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'FontAwesome6', 'name': 'bowl-rice', 'color': '#E8C997' },
                    },
                    {
                        'activity': 'Playtime',
                        'time': '09:30 AM - 10:00 AM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'Ionicons', 'name': 'basketball-sharp', 'color': '#A75BFF' },
                    },
                    {
                        'activity': 'Prayer (Universal)',
                        'time': '10:15 AM - 10:30 AM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'MaterialCommunityIcons', 'name': 'hands-pray', 'color': '#4AC8FF' },
                    },
                    {
                        'activity': 'Theme',
                        'time': '10:30 AM - 11:15 AM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'MaterialCommunityIcons', 'name': 'book-open-page-variant-outline', 'color': '#FFC04D' },
                    },
                    {
                        'activity': 'Fine Motor Skills',
                        'time': '11:15 AM - 11:45 AM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'MaterialCommunityIcons', 'name': 'fruit-pineapple', 'color': '#9C28B0' },
                    },
                    {
                        'activity': 'Lunch',
                        'time': '12:00 AM - 12:30 PM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'MaterialCommunityIcons', 'name': 'silverware-fork-knife', 'color': '#4AC8FF' },
                    },
                    {
                        'activity': 'Nap',
                        'time': '01:00 PM - 03:00 PM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'MaterialCommunityIcons', 'name': 'sleep', 'color': '#FFC04D' },
                    },
                    {
                        'activity': 'Gross Motor Skills',
                        'time': '04:00 PM - 05:30 PM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'FontAwesome6', 'name': 'droplet', 'color': '#9C28B0' },
                    },
                    {
                        'activity': 'Early Dinner',
                        'time': '05:30 PM - 06:00 PM',
                        'status': 'Upcoming',
                        'icon': { 'component': 'MaterialIcons', 'name': 'dinner-dining', 'color': '#4AC8FF' },
                    }],
                created_by=data.get("id"),
                updated_by=data.get("id")
            )
            session.add(new_instance)
            session.commit()
            session.close()

            return new_instance
        
    except HTTPException as http_exc:
        raise http_exc
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error fetching Dhinasari activities")
    finally:
        session.close()