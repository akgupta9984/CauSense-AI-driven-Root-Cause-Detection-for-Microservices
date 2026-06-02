import joblib
import pandas as pd

anomaly_model = joblib.load("anomaly_model.pkl")
root_model = joblib.load("root_cause_model.pkl")
encoder = joblib.load("service_encoder.pkl")

sample = pd.DataFrame({
    "service": ["payment"],
    "latency": [350],
    "error_rate": [0.09],
    "cpu_usage": [80],
    "memory_usage": [85],
    "request_count": [800],
    "response_size": [1500]
})

sample["service"] = encoder.transform(sample["service"])

anomaly = anomaly_model.predict(sample)

if anomaly[0] == -1:
    print("🚨 Anomaly detected!")

    root = root_model.predict(
        sample[[
            "latency",
            "error_rate",
            "cpu_usage",
            "memory_usage",
            "request_count",
            "response_size"
        ]]
    )

    service_name = encoder.inverse_transform(root)

    print("🔥 Root cause service:", service_name[0])

else:
    print("✅ System normal")