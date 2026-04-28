# backend/main.py
from fastapi import FastAPI
from backend.api import prediction_routes, questionnaire_routes

app = FastAPI(title="Neuro Cognitive API v1 (Questionnaire)")

app.include_router(prediction_routes.router, prefix="/api")
app.include_router(questionnaire_routes.router, prefix="/api")
