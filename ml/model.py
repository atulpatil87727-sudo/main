import joblib
import os

model_path = os.path.join(os.path.dirname(__file__), "isolation_forest.pkl")
model = joblib.load(model_path)

def get_risk_score(amount: int):
    score = model.decision_function([[amount]])[0]
    return round(abs(score), 3)
