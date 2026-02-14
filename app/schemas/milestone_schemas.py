from pydantic import BaseModel
from typing import List, Optional

class MileStoneRequest(BaseModel):
    student_id: str
    milestone: dict
