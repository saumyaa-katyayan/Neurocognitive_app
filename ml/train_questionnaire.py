#!/usr/bin/env python
# ml/train_questionnaire.py
# Ensure the project root is in sys.path for backend imports
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from pathlib import Path
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
from backend.preprocessing.questionnaire_preprocess import load_and_process, fit_and_save_scaler
import numpy as np
import json

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "questionnaire_model.pkl"
SCALER_PATH = ROOT / "models" / "questionnaire_scaler.pkl"
EXPERIMENT_LOG = ROOT / "experiments" / "experiment_log.json"

def prepare_data():
    X_df, y, df_full = load_and_process()
    # ensure columns order
    X = X_df[['age','q1','q2','q3','q4','q5','gender_M']].values
    return X, y.values, df_full

def train_save():
    X, y, df_full = prepare_data()
    # ensure scaler exists
    try:
        scaler = joblib.load(SCALER_PATH)
    except Exception:
        # fit & save scaler using X (DataFrame not required here)
        scaler = fit_and_save_scaler(pd.DataFrame(X, columns=['age','q1','q2','q3','q4','q5','gender_M']))
    scaler = joblib.load(SCALER_PATH)
    X_scaled = scaler.transform(X)
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y, test_size=0.2, random_state=42, stratify=y
    )
    clf = RandomForestClassifier(n_estimators=200, random_state=42)
    clf.fit(X_train, y_train)
    y_pred = clf.predict(X_test)
    report = classification_report(y_test, y_pred, output_dict=True)
    print("Classification report:")
    print(classification_report(y_test, y_pred))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(clf, MODEL_PATH)
    print("Saved model to:", MODEL_PATH)

    # save experiment summary
    EXPERIMENT_LOG.parent.mkdir(parents=True, exist_ok=True)
    summary = {
        "n_samples": int(len(y)),
        "train_test_split": "0.8/0.2",
        "model": "RandomForestClassifier",
        "metrics": report
    }
    with open(EXPERIMENT_LOG, "w") as f:
        json.dump(summary, f, indent=2)
    print("Saved experiment log to:", EXPERIMENT_LOG)

if __name__ == "__main__":
    import pandas as pd
    train_save()
