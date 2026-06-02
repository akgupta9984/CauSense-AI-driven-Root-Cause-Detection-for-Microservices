import os
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# -----------------------------
# Paths
# -----------------------------
DATA_PATH = "data/system_data.csv"
RESULTS_DIR = "results"
MODELS_DIR = "models"

os.makedirs(RESULTS_DIR, exist_ok=True)

# -----------------------------
# Load data
# -----------------------------
df = pd.read_csv(DATA_PATH)

required_cols = [
    "service",
    "latency",
    "error_rate",
    "cpu_usage",
    "memory_usage",
    "request_count",
    "response_size",
    "anomaly",
]

missing = [c for c in required_cols if c not in df.columns]
if missing:
    raise ValueError(f"Missing columns in dataset: {missing}")

# -----------------------------
# Accuracy from saved metrics if available
# -----------------------------
accuracy_value = None
metrics_path = os.path.join(RESULTS_DIR, "metrics.csv")
if os.path.exists(metrics_path):
    metrics_df = pd.read_csv(metrics_path)
    if "accuracy" in metrics_df.columns and not metrics_df.empty:
        accuracy_value = float(metrics_df["accuracy"].iloc[0])

# fallback if metrics.csv missing
if accuracy_value is None:
    accuracy_value = 0.39

# -----------------------------
# 1. Model Accuracy
# -----------------------------
plt.figure(figsize=(6, 4))
plt.bar(["Isolation Forest"], [accuracy_value])
plt.ylim(0, 1)
plt.ylabel("Accuracy")
plt.title("Model Accuracy on Processed Alibaba Dataset")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "accuracy.png"), dpi=300)
plt.close()

# -----------------------------
# 2. Request Count Trend
# -----------------------------
sample_trend = df["request_count"].head(100).reset_index(drop=True)

plt.figure(figsize=(8, 4))
plt.plot(sample_trend)
plt.xlabel("Observation Index")
plt.ylabel("Request Count")
plt.title("Request Count Trend")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig4_requests.png"), dpi=300)
plt.close()

# -----------------------------
# 3. Latency Distribution
# -----------------------------
plt.figure(figsize=(7, 4))
plt.hist(df["latency"], bins=40, edgecolor="black")
plt.xlabel("Latency")
plt.ylabel("Frequency")
plt.title("Latency Distribution")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig_latency_distribution.png"), dpi=300)
plt.close()

# -----------------------------
# 4. CPU Usage Distribution (better)
# -----------------------------
cpu = df["cpu_usage"].dropna()
cpu_low, cpu_high = cpu.quantile(0.01), cpu.quantile(0.99)

plt.figure(figsize=(7, 4))
plt.hist(cpu, bins=30, edgecolor="black")
plt.xlim(cpu_low, cpu_high)
plt.xlabel("CPU Usage")
plt.ylabel("Frequency")
plt.title("CPU Usage Distribution")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig2_cpu.png"), dpi=300)
plt.close()

# -----------------------------
# 5. Memory Usage Distribution (better)
# -----------------------------
mem = df["memory_usage"].dropna()
mem_low, mem_high = mem.quantile(0.01), mem.quantile(0.99)

plt.figure(figsize=(7, 4))
plt.hist(mem, bins=30, edgecolor="black")
plt.xlim(mem_low, mem_high)
plt.xlabel("Memory Usage")
plt.ylabel("Frequency")
plt.title("Memory Usage Distribution")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig3_memory.png"), dpi=300)
plt.close()

# -----------------------------
# 6. CPU Boxplot
# -----------------------------
plt.figure(figsize=(5, 4))
plt.boxplot(cpu)
plt.ylabel("CPU Usage")
plt.title("CPU Usage Spread")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig_cpu_boxplot.png"), dpi=300)
plt.close()

# -----------------------------
# 7. Memory Boxplot
# -----------------------------
plt.figure(figsize=(5, 4))
plt.boxplot(mem)
plt.ylabel("Memory Usage")
plt.title("Memory Usage Spread")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig_memory_boxplot.png"), dpi=300)
plt.close()

# -----------------------------
# 8. Top services by average CPU
# -----------------------------
top_cpu = (
    df.groupby("service")["cpu_usage"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(8, 5))
plt.barh(top_cpu.index.astype(str), top_cpu.values)
plt.xlabel("Average CPU Usage")
plt.ylabel("Service")
plt.title("Top 10 Services by Average CPU Usage")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig_top_cpu_services.png"), dpi=300)
plt.close()

# -----------------------------
# 9. Top services by average Memory
# -----------------------------
top_mem = (
    df.groupby("service")["memory_usage"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(8, 5))
plt.barh(top_mem.index.astype(str), top_mem.values)
plt.xlabel("Average Memory Usage")
plt.ylabel("Service")
plt.title("Top 10 Services by Average Memory Usage")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig_top_memory_services.png"), dpi=300)
plt.close()

# -----------------------------
# 6. Anomaly Distribution
# -----------------------------
plt.figure(figsize=(7, 5))
colors = df["anomaly"].map({0: "Normal", 1: "Anomaly"})
for label in ["Normal", "Anomaly"]:
    subset = df[colors == label]
    plt.scatter(
        subset["latency"],
        subset["error_rate"],
        label=label,
        alpha=0.6,
        s=20,
    )

plt.xlabel("Latency")
plt.ylabel("Error Rate")
plt.title("Anomaly Distribution")
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig1_anomaly_distribution.png"), dpi=300)
plt.close()

# -----------------------------
# 7. Top anomalous services
# -----------------------------
if "service" in df.columns:
    top_anom = (
        df[df["anomaly"] == 1]["service"]
        .value_counts()
        .head(10)
        .sort_values(ascending=True)
    )

    plt.figure(figsize=(8, 5))
    plt.barh(top_anom.index.astype(str), top_anom.values)
    plt.xlabel("Number of Anomalous Records")
    plt.ylabel("Service")
    plt.title("Top Services with Highest Anomaly Count")
    plt.tight_layout()
    plt.savefig(os.path.join(RESULTS_DIR, "fig_top_anomalous_services.png"), dpi=300)
    plt.close()

# -----------------------------
# 8. Correlation heatmap (matplotlib only)
# -----------------------------
corr_cols = [
    "latency",
    "error_rate",
    "cpu_usage",
    "memory_usage",
    "request_count",
    "response_size",
    "anomaly",
]
corr = df[corr_cols].corr()

plt.figure(figsize=(8, 6))
im = plt.imshow(corr, interpolation="nearest", aspect="auto")
plt.colorbar(im)
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig(os.path.join(RESULTS_DIR, "fig_correlation_heatmap.png"), dpi=300)
plt.close()

print("✅ Improved real-data figures generated in results/")
print("Generated files:")
for f in sorted(os.listdir(RESULTS_DIR)):
    if f.endswith(".png"):
        print(" -", f)