import pandas as pd
import joblib

from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest

df = pd.read_csv(
    "data/cleaned_creditcard.csv"
)

X = df.drop(
    columns=["Class"],
    errors="ignore"
)

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

model = IsolationForest(
    contamination=0.02,
    random_state=42
)

predictions = model.fit_predict(X_scaled)

# -1 = anomaly
# 1 = normal

df["Anomaly"] = predictions

df.to_csv(
    "data/anomaly_detected.csv",
    index=False
)

joblib.dump(
    model,
    "models/isolation_forest.pkl"
)

joblib.dump(
    scaler,
    "models/scaler.pkl"
)

print("Model Saved")