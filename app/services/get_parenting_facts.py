from fastapi.exceptions import HTTPException
from sqlalchemy.sql.expression import func
from app.models.parenting_facts_models import ParentingFact

def get_parenting_facts(data,session):
    try:
        facts = session.query(ParentingFact).order_by(func.random()).first()
        
        return facts
    except HTTPException as http_exc:
        raise http_exc
    except Exception as e:
        raise HTTPException(status_code=400, detail="Error retrieving parenting facts")
    finally:
        session.close()