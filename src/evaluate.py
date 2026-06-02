import pandas as pd
import joblib
import os
from sklearn.metrics import accuracy_score

# Create results folder
os.makedirs("results", exist_ok=True)

# Load dataset
df = pd.read_csv("data/system_data.csv")

# Prepare features
X = df.drop(columns=["service", "anomaly", "root_cause"])
y_true = df["anomaly"]

# Load model
model = joblib.load("models/anomaly_model.pkl")

# Predict
preds = model.predict(X)
preds = [1 if p == -1 else 0 for p in preds]

# Accuracy
acc = accuracy_score(y_true, preds)

print(f"✅ Evaluation Accuracy: {acc}")

# Save metrics
metrics = pd.DataFrame({
    "model": ["IsolationForest"],
    "accuracy": [acc]
})

metrics.to_csv("results/metrics.csv", index=False)

print("✅ Metrics saved")