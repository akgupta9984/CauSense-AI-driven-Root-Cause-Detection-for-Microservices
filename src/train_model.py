import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib
import os

# Create models folder
os.makedirs("models", exist_ok=True)

# Load dataset
df = pd.read_csv("data/system_data.csv")

# Drop non-numeric columns
X = df.drop(columns=["service", "anomaly", "root_cause"])

# Train model
model = IsolationForest(contamination=0.2, n_estimators=200)
model.fit(X)

# Save model
joblib.dump(model, "models/anomaly_model.pkl")

print("✅ Anomaly model trained and saved at models/anomaly_model.pkl")