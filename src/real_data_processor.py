import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

raw_path = "data/real_data.csv"

# Read only needed columns to save memory
df = pd.read_csv(
    raw_path,
    usecols=["timestamp", "msname", "msinstanceid", "metric", "value"]
)

print("Original columns:", df.columns.tolist())
print("Original shape:", df.shape)

# Keep only response-time related rows
df = df[df["metric"].astype(str).str.contains("RT", case=False, na=False)].copy()

# Basic cleanup
df = df.dropna(subset=["msname", "value"])
df = df[df["value"] >= 0]

# Rename columns for your project
df["service"] = df["msname"]
df["latency"] = df["value"]

# Reduce dataset size for local training speed
if len(df) > 50000:
    df = df.sample(50000, random_state=42)

# Feature engineering
lat_max = df["latency"].max() if df["latency"].max() != 0 else 1

df["error_rate"] = (df["latency"] > df["latency"].quantile(0.95)).astype(int)
df["cpu_usage"] = (df["latency"] / lat_max) * 100
df["memory_usage"] = df["cpu_usage"] * 0.8
df["request_count"] = np.clip(df["latency"] * 10, 1, None)
df["response_size"] = np.clip(df["latency"] * 5, 1, None)

# Anomaly labeling from real latency distribution
latency_threshold = df["latency"].quantile(0.98)
df["anomaly"] = (df["latency"] > latency_threshold).astype(int)

# Root cause labeling
df["root_cause"] = np.where(df["anomaly"] == 1, df["service"], "normal")

# Final dataset
df_final = df[
    [
        "service",
        "latency",
        "error_rate",
        "cpu_usage",
        "memory_usage",
        "request_count",
        "response_size",
        "anomaly",
        "root_cause",
    ]
].copy()

df_final.to_csv("data/system_data.csv", index=False)

print("Processed shape:", df_final.shape)
print("Saved to data/system_data.csv")
print(df_final.head())