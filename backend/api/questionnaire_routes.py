# backend/api/questionnaire_routes.py
from fastapi import APIRouter
from pathlib import Path
import json

router = APIRouter()

@router.get("/questionnaire/definition")
def get_questionnaire_definition():
    cfg_path = Path(__file__).resolve().parent.parent / "preprocessing" / "feature_config.json"
    with open(cfg_path, "r") as f:
        cfg = json.load(f)["questionnaire"]
    return {
        "title": "Neurocognitive Screening Questionnaire (Version 1)",
        "questions": cfg["question_text"],
        "scale_note": "Each question uses: 0 = Best, 4 = Worst"
    }
