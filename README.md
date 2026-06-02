# 🚀 CauSense: AI-Driven Root Cause Detection for Microservices

## Overview

CauSense is an AI-powered framework designed to automatically detect anomalies and identify root causes in distributed microservices environments.

Modern cloud-native applications consist of multiple interconnected services. When failures occur, identifying the actual source of the problem can be difficult and time-consuming. CauSense addresses this challenge by combining Machine Learning, anomaly detection, and observability metrics to provide real-time fault detection and root cause prediction.

The system analyzes operational metrics such as latency, error rate, CPU usage, memory usage, request count, and response size to determine whether a service is behaving abnormally and identify the most likely service responsible for the failure.

---

## Problem Statement

In microservice-based architectures:

* Failures can propagate across multiple services.
* Manual root cause analysis is slow and error-prone.
* Engineers must analyze logs, metrics, and traces from numerous services.
* Service dependencies make fault localization challenging.

CauSense automates this process using Machine Learning models that learn system behavior and identify anomalies before they impact users.

---

## Key Features

### ✅ Real-Time Anomaly Detection

Detects unusual system behavior using machine learning.

### ✅ Root Cause Prediction

Identifies the service most likely responsible for the detected anomaly.

### ✅ Interactive Dashboard

Provides a user-friendly interface for monitoring and predictions.

### ✅ REST API Support

Allows integration with external monitoring systems.

### ✅ Machine Learning Powered

Uses Isolation Forest and Random Forest algorithms for intelligent decision-making.

### ✅ Cloud-Native Inspired Architecture

Designed around concepts commonly used in modern microservices ecosystems.

---

## System Architecture

```text
Input Metrics
      │
      ▼
Data Preprocessing
      │
      ▼
Isolation Forest
(Anomaly Detection)
      │
      ▼
Random Forest
(Root Cause Prediction)
      │
      ▼
REST API (Flask)
      │
      ▼
Dashboard (Streamlit)
      │
      ▼
Prediction Results
```

---

## Technologies Used

### Programming Languages

* Python

### Machine Learning

* Scikit-Learn
* Isolation Forest
* Random Forest Classifier

### Backend

* Flask
* REST APIs

### Frontend / Visualization

* Streamlit

### Data Processing

* Pandas
* NumPy

### Model Persistence

* Joblib

### Version Control

* Git
* GitHub

---

## Dataset

A synthetic microservices dataset was created to simulate realistic cloud-native environments.

### Features Used

| Feature       | Description                   |
| ------------- | ----------------------------- |
| Latency       | Request processing delay      |
| Error Rate    | Percentage of failed requests |
| CPU Usage     | CPU utilization of service    |
| Memory Usage  | Memory consumption            |
| Request Count | Number of incoming requests   |
| Response Size | Average response payload size |

### Services Simulated

* Authentication Service
* Payment Service
* Orders Service
* Inventory Service
* Gateway Service

The dataset includes both normal and anomalous behavior patterns to train and evaluate machine learning models.

---

## Machine Learning Pipeline

### Stage 1: Anomaly Detection

Algorithm:

* Isolation Forest

Purpose:

* Identify whether the system is operating normally or exhibiting anomalous behavior.

Output:

* Normal
* Anomaly

---

### Stage 2: Root Cause Prediction

Algorithm:

* Random Forest Classifier

Purpose:

* Predict the service responsible for the detected anomaly.

Output:

* Authentication Service
* Payment Service
* Orders Service
* Inventory Service
* Gateway Service

---

## Model Performance

### Anomaly Detection

* Isolation Forest successfully detects abnormal system behavior based on operational metrics.

### Root Cause Prediction

* Random Forest Classifier achieved approximately **82% accuracy** on the test dataset.

Evaluation Metrics:

* Accuracy
* Precision
* Recall
* F1 Score

---

## Project Structure

```text
CauSense/
│
├── app.py
├── dashboard.py
├── anomaly_model.pkl
├── root_cause_model.pkl
├── service_encoder.pkl
│
├── data/
│   ├── microservice_data.csv
│   └── system_data.csv
│
├── models/
│   ├── anomaly_model.pkl
│   └── root_cause_model.pkl
│
├── templates/
│   └── index.html
│
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/akgupta9984/CauSense-AI-driven-Root-Cause-Detection-for-Microservices.git

cd CauSense-AI-driven-Root-Cause-Detection-for-Microservices
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Flask API

```bash
python app.py
```

### Run Dashboard

```bash
streamlit run dashboard.py
```

---

## API Example

### POST Request

```json
{
  "latency": 350,
  "error_rate": 0.12,
  "cpu_usage": 85,
  "memory_usage": 78,
  "request_count": 1200,
  "response_size": 1500
}
```

### Response

```json
{
  "status": "anomaly",
  "root_cause": "payment"
}
```

---

## Future Enhancements

* Integration with Kubernetes clusters
* Real-time distributed tracing support
* Graph Neural Networks (GNNs)
* Transformer-based log analysis
* Explainable AI for root cause reasoning
* Multi-service dependency graph visualization
* Docker deployment support

---

## Learning Outcomes

Through this project, I gained hands-on experience in:

* Machine Learning model development
* Anomaly detection systems
* Root cause analysis techniques
* Flask API development
* Streamlit dashboard creation
* Data preprocessing and feature engineering
* Microservices observability concepts
* Cloud-native system monitoring

---

## Author

**Ayush Gupta**

Bachelor of Vocation (Software Development)
Ramanujan College, University of Delhi

GitHub: https://github.com/akgupta9984

---

## License

This project is developed for educational, research, and portfolio purposes.
