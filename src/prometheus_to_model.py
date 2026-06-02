import requests
import time

PROM_URL = "http://127.0.0.1:9090/api/v1/query"
MODEL_URL = "http://127.0.0.1:5000/predict"

QUERIES = {
    "latency": 'app_latency_ms',
    "error_rate": 'app_error_rate',
    "cpu_usage": 'app_cpu_usage',
    "memory_usage": 'app_memory_usage',
    "request_count": 'app_request_count',
    "response_size": 'app_response_size',
}

def fetch_metric(metric_name: str) -> float:
    r = requests.get(PROM_URL, params={"query": metric_name}, timeout=10)
    r.raise_for_status()
    data = r.json()
    result = data["data"]["result"]
    if not result:
        return 0.0
    return float(result[0]["value"][1])

def main():
    while True:
        payload = {
            "service": "live_service",
            "latency": fetch_metric(QUERIES["latency"]),
            "error_rate": fetch_metric(QUERIES["error_rate"]),
            "cpu_usage": fetch_metric(QUERIES["cpu_usage"]),
            "memory_usage": fetch_metric(QUERIES["memory_usage"]),
            "request_count": fetch_metric(QUERIES["request_count"]),
            "response_size": fetch_metric(QUERIES["response_size"]),
        }

        try:
            resp = requests.post(MODEL_URL, json=payload, timeout=10)
            print("INPUT:", payload)
            print("MODEL:", resp.json())
            print("-" * 60)
        except Exception as e:
            print("Error:", e)

        time.sleep(5)

if __name__ == "__main__":
    main()