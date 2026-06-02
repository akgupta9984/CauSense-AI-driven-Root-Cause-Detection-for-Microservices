from prometheus_client import start_http_server, Gauge
import random
import time

latency_g = Gauge("app_latency_ms", "Application latency in ms")
error_rate_g = Gauge("app_error_rate", "Application error rate")
cpu_g = Gauge("app_cpu_usage", "CPU usage percentage")
memory_g = Gauge("app_memory_usage", "Memory usage percentage")
request_count_g = Gauge("app_request_count", "Request count")
response_size_g = Gauge("app_response_size", "Average response size")

def main():
    start_http_server(8000)
    print("Metrics exposed on http://127.0.0.1:8000/metrics")

    while True:
        latency = random.uniform(20, 600)
        error_rate = random.uniform(0, 0.2)
        cpu = random.uniform(10, 95)
        memory = random.uniform(10, 95)
        request_count = random.uniform(100, 1500)
        response_size = random.uniform(50, 3000)

        latency_g.set(latency)
        error_rate_g.set(error_rate)
        cpu_g.set(cpu)
        memory_g.set(memory)
        request_count_g.set(request_count)
        response_size_g.set(response_size)

        time.sleep(5)

if __name__ == "__main__":
    main()