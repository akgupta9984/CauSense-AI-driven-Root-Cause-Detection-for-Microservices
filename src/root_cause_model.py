import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

# Create models folder
os.makedirs("models", exist_ok=True)

# Load dataset
df = pd.read_csv("data/system_data.csv")

# Filter anomalies only
df = df[df["anomaly"] == 1]

# Features + labels
X = df.drop(columns=["service", "anomaly", "root_cause"])
y = df["root_cause"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
joblib.dump(model, "models/root_cause_model.pkl")

print("✅ Root cause model trained and saved")