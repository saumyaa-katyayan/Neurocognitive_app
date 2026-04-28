# backend/services/prediction_service.py
from backend.utils.scoring_explanation import explain
from ..models.model_loader import model, scaler
from ..utils.scoring_explanation import explain
import numpy as np

def predict_questionnaire(payload: dict):
    required = ['age','q1','q2','q3','q4','q5']
    missing = [k for k in required if k not in payload]
    if missing:
        raise ValueError(f"Missing fields: {missing}")
    try:
        arr = [
            int(payload['age']),
            int(payload['q1']),
            int(payload['q2']),
            int(payload['q3']),
            int(payload['q4']),
            int(payload['q5']),
        ]
    except Exception as e:
        raise ValueError(f"Invalid field types: {e}")

    gender = str(payload.get('gender','M')).upper()
    gender_M = 1 if gender == 'M' else 0
    arr.append(gender_M)
    X = np.array(arr).reshape(1, -1)
    X_scaled = scaler.transform(X)
    proba = model.predict_proba(X_scaled)[0].tolist() if hasattr(model, "predict_proba") else None
    pred = int(model.predict(X_scaled)[0])
    return {
    "predicted_level": pred,
    "probabilities": proba,
    "explanation": explain(pred)
}