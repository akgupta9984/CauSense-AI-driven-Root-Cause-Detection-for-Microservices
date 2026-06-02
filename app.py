from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd

app = Flask(__name__)

# Load models
anomaly_model = joblib.load("models/anomaly_model.pkl")
root_model = joblib.load("models/root_cause_model.pkl")

# Store latest prediction for live dashboard
latest_result = {
    "status": "unknown",
    "root_cause": "none",
    "data": {}
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    global latest_result

    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No JSON payload received"}), 400

        required_fields = [
            "latency",
            "error_rate",
            "cpu_usage",
            "memory_usage",
            "request_count",
            "response_size",
        ]

        missing_fields = [field for field in required_fields if field not in data]
        if missing_fields:
            return jsonify({
                "error": f"Missing required fields: {', '.join(missing_fields)}"
            }), 400

        # Build dataframe exactly in model format
        df = pd.DataFrame([{
            "latency": float(data["latency"]),
            "error_rate": float(data["error_rate"]),
            "cpu_usage": float(data["cpu_usage"]),
            "memory_usage": float(data["memory_usage"]),
            "request_count": float(data["request_count"]),
            "response_size": float(data["response_size"]),
        }])

        # Stage 1: anomaly detection
        anomaly_pred = anomaly_model.predict(df)
        status = "anomaly" if anomaly_pred[0] == -1 else "normal"

        # Stage 2: root cause prediction
        if status == "anomaly":
            root_pred = root_model.predict(df)[0]
        else:
            root_pred = "none"

        latest_result = {
            "status": status,
            "root_cause": str(root_pred),
            "data": {
                "service": data.get("service", "unknown"),
                "latency": float(data["latency"]),
                "error_rate": float(data["error_rate"]),
                "cpu_usage": float(data["cpu_usage"]),
                "memory_usage": float(data["memory_usage"]),
                "request_count": float(data["request_count"]),
                "response_size": float(data["response_size"]),
            }
        }

        return jsonify(latest_result)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

@app.route("/latest", methods=["GET"])
def latest():
    return jsonify(latest_result)

if __name__ == "__main__":
    app.run(debug=True)