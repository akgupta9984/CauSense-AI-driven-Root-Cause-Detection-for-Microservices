import streamlit as st
import joblib
import pandas as pd

st.title("🚀 CauSense - AI Root Cause Detection")

# Load models
anomaly_model = joblib.load("anomaly_model.pkl")
root_model = joblib.load("root_cause_model.pkl")
encoder = joblib.load("service_encoder.pkl")

# Inputs
service = st.selectbox("Service", ["auth", "payment", "orders", "inventory", "gateway"])
latency = st.slider("Latency", 50, 600, 200)
error_rate = st.slider("Error Rate", 0.0, 0.2, 0.02)
cpu = st.slider("CPU Usage", 10, 100, 50)
memory = st.slider("Memory Usage", 10, 100, 60)
request_count = st.slider("Request Count", 50, 1500, 300)
response_size = st.slider("Response Size", 100, 4000, 1000)

if st.button("Predict"):

    df = pd.DataFrame([{
        "service": service,
        "latency": latency,
        "error_rate": error_rate,
        "cpu_usage": cpu,
        "memory_usage": memory,
        "request_count": request_count,
        "response_size": response_size
    }])

    df["service"] = encoder.transform(df["service"])

    anomaly = anomaly_model.predict(df)

    if anomaly[0] == -1 or latency > 300 or error_rate > 0.08:

        root = root_model.predict(df[[
            "latency","error_rate","cpu_usage",
            "memory_usage","request_count","response_size"
        ]])

        service_name = encoder.inverse_transform(root)

        st.error(f"🚨 Anomaly detected! Root cause: {service_name[0]}")

    else:
        st.success("✅ System is normal")