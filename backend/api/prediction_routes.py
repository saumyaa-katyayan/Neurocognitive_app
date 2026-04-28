# backend/api/prediction_routes.py
from fastapi import APIRouter, HTTPException
from backend.schemas.questionnaire_schema import QuestionnaireIn
from backend.services.prediction_service import predict_questionnaire

router = APIRouter()

@router.post("/predict/questionnaire")
def predict_questionnaire_route(payload: QuestionnaireIn):
    try:
        res = predict_questionnaire(payload.dict())
        return res
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception:
        raise HTTPException(status_code=500, detail="Internal server error")
