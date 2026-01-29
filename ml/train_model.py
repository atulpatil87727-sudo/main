# ml/train.py

import joblib
import numpy as np
from sklearn.ensemble import IsolationForest

# Dummy transaction amounts (for demo)
X = np.array([
    [100],
    [200],
    [500],
    [1000],
    [2000],
    [5000],
    [10000],
    [50000]  # anomaly
])

model = IsolationForest(contamination=0.1, random_state=42)
model.fit(X)

# Save model
joblib.dump(model, "isolation_forest.pkl")


print("✅ ML model trained and saved successfully")
