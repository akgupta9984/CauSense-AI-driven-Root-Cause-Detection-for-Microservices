import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

np.random.seed(42)

services = ["auth", "payment", "inventory", "order", "search"]

data = []

for _ in range(1000):
    service = np.random.choice(services)

    latency = np.random.randint(50, 500)
    error_rate = np.random.uniform(0, 0.2)
    cpu = np.random.randint(10, 100)
    memory = np.random.randint(10, 100)
    request_count = np.random.randint(100, 1500)
    response_size = np.random.randint(200, 4000)

    # Simple anomaly logic
    anomaly = 1 if (
    latency > 350 and error_rate > 0.08
) else 0
    root_cause = service if anomaly == 1 else "none"

    data.append([
        service, latency, error_rate, cpu, memory,
        request_count, response_size, anomaly, root_cause
    ])

df = pd.DataFrame(data, columns=[
    "service", "latency", "error_rate", "cpu_usage",
    "memory_usage", "request_count", "response_size",
    "anomaly", "root_cause"
])

df.to_csv("data/system_data.csv", index=False)

print("✅ Dataset generated successfully")