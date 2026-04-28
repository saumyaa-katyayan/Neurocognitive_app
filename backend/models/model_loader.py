# backend/models/model_loader.py
import joblib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MODEL_PATH = ROOT / "ml" / "models" / "questionnaire_model.pkl"
SCALER_PATH = ROOT / "ml" / "models" / "questionnaire_scaler.pkl"

def load_model_and_scaler():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}")
    if not SCALER_PATH.exists():
        raise FileNotFoundError(f"Scaler not found at {SCALER_PATH}")
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    return model, scaler

model, scaler = load_model_and_scaler()
