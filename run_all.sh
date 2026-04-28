#!/usr/bin/env bash
set -e
python ml/data/generate_synthetic_questionnaire.py
python backend/preprocessing/questionnaire_preprocess.py
python ml/train_questionnaire.py
echo "Starting backend..."
uvicorn backend.main:app --reload --port 8000
