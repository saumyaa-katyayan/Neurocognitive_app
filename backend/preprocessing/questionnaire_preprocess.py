import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent  # project root
RAW_PATH = ROOT / "ml" / "data" / "raw_questionnaire.csv"
PROCESSED_PATH = ROOT / "ml" / "data" / "processed_questionnaire.csv"
SCALER_PATH = ROOT / "ml" / "models" / "questionnaire_scaler.pkl"

def load_and_process(csv_path=RAW_PATH):
    df = pd.read_csv(csv_path)
    # basic cleaning
    df = df.dropna().reset_index(drop=True)
    # features: age, q1..q5, gender_M
    X = df[['age','q1','q2','q3','q4','q5']].copy()
    X['gender_M'] = (df['gender']=='M').astype(int)
    y = df['label'].astype(int)
    return X, y, df

def fit_and_save_scaler(X, scaler_path=SCALER_PATH):
    scaler_path.parent.mkdir(parents=True, exist_ok=True)
    scaler = StandardScaler()
    scaler.fit(X)
    joblib.dump(scaler, scaler_path)
    return scaler

if __name__ == "__main__":
    print("Loading raw CSV:", RAW_PATH)
    X, y, df = load_and_process()
    scaler = fit_and_save_scaler(X)
    # save processed (unscaled) for transparency
    df.to_csv(PROCESSED_PATH, index=False)
    print("Saved processed CSV to:", PROCESSED_PATH)
    print("Scaler saved to:", SCALER_PATH)
    print("Processed shape:", X.shape)
