# backend/schemas/questionnaire_schema.py
from pydantic import BaseModel, conint

class QuestionnaireIn(BaseModel):
    age: conint(ge=18, le=120)
    gender: str
    q1: conint(ge=0, le=4)
    q2: conint(ge=0, le=4)
    q3: conint(ge=0, le=4)
    q4: conint(ge=0, le=4)
    q5: conint(ge=0, le=4)
