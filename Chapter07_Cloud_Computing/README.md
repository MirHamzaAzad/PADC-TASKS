# Chapter 7 — Cloud Computing (Docker Containerization & Serverless)

Real-world implementations of **Chapter 7 (Cloud Computing)** from *Python Parallel Programming Cookbook — Second Edition*, covering:
1. **Containerizing a Python Cloud Microservice with Docker** (`Dockerized_Parcel_API/` — directly building on `Chapter07/codes/how to containerize a Python application/`).
2. **Event-Driven Serverless Computing / FaaS** (`Serverless_Order_Function/` — AWS Lambda / Cloud Function handler with local concurrent invocation simulator).

---

## 📂 Structure & Book Mapping

```text
Chapter07_Cloud_Computing/
├── Dockerized_Parcel_API/                # Book: how to containerize a Python application
│   ├── Dockerfile                        # Lightweight Alpine Python container with HEALTHCHECK
│   ├── .dockerignore
│   ├── docker-compose.yml                # One-command cloud container deployment
│   ├── requirements.txt                  # flask
│   ├── app.py                            # PakExpress Cloud Parcel Tracking & Parallel Batch Estimator API
│   └── test_api.py                       # Automated local verification suite (no Docker required)
└── Serverless_Order_Function/            # Book Ch 7: Serverless Applications (FaaS)
    ├── lambda_handler.py                 # Stateless cloud order billing & GST function
    └── test_local_invoke.py              # Concurrent multi-event cloud trigger simulator
```

---

## 🔍 Part 1: Dockerized Cloud Parcel API (`Dockerized_Parcel_API/`)

Upgrades the book's basic Flask `dockerize.py` container into a cloud-ready REST microservice featuring:
- `GET /` — Returns container hostname, OS PID, CPU count, region, environment, and uptime.
- `GET /health` — Standard cloud liveness/readiness probe (wired into the Dockerfile `HEALTHCHECK`).
- `GET /api/parcels` & `GET /api/parcels/<tracking_id>` — Live parcel tracking endpoints with proper `404` error handling.
- `POST /api/estimate-batch` — Calculates shipping costs, GST, and ETAs for a batch of shipments **in parallel** using `concurrent.futures.ThreadPoolExecutor`.

### Run Locally (Without Docker)
```bash
cd Dockerized_Parcel_API
pip install -r requirements.txt

# Run automated endpoint verification suite
python test_api.py

# Or start the Flask API server directly on http://localhost:5000
python app.py
```

### Build & Run with Docker / Docker Compose
Ensure Docker Desktop is running, then execute:
```bash
cd Dockerized_Parcel_API

# Option A: Standard Docker commands (as in Chapter 7)
docker build -t pakexpress-parcel-api .
docker run -d -p 5000:5000 --name parcel-api pakexpress-parcel-api

# Option B: Docker Compose
docker compose up --build
```
Test the running container:
```bash
curl http://localhost:5000/health
curl http://localhost:5000/api/parcels/PK-1003
```

### Verified API Test Output (`python test_api.py`)
```json
{
  "grand_total_pkr": 5698.19,
  "parallel_workers": 4,
  "processed_count": 4,
  "processing_time_ms": 5.969
}
```
> All 5 Cloud Parcel API endpoint tests PASSED!

---

## 🔍 Part 2: Serverless Order Billing Function (`Serverless_Order_Function/`)

Demonstrates the **Function-as-a-Service (FaaS)** cloud computing paradigm:
- `lambda_handler(event, context)` validates incoming checkout JSON events, applies automatic volume discounts (`5%` >= Rs. 10,000; `10%` >= Rs. 20,000), computes `17%` GST, generates a deterministic invoice reference, and returns a standard API Gateway response (`statusCode`, `headers`, `body`).
- `test_local_invoke.py` simulates **4 concurrent serverless cloud events** locally with zero external dependencies.

### Run Local Serverless Simulator
```bash
cd Serverless_Order_Function
python test_local_invoke.py
```

### Verified Console Output
```text
=== Simulating 4 Concurrent Cloud Serverless Invocations ===

[Event #1] HTTP 200 | CLD-INV-FB6FC3B3 | ORD-901 (Ali Raza) | Subtotal: Rs. 19,400.00 | Discount (5%): -Rs. 970.00 | GST: Rs. 3,133.10 | Total: Rs. 21,563.10
[Event #2] HTTP 200 | CLD-INV-334AF0BC | ORD-902 (Sara Khan) | Subtotal: Rs. 42,000.00 | Discount (10%): -Rs. 4,200.00 | GST: Rs. 6,426.00 | Total: Rs. 44,226.00
[Event #3] HTTP 200 | CLD-INV-3A1AB098 | ORD-903 (Mir Hamza Azad) | Subtotal: Rs. 11,600.00 | Discount (5%): -Rs. 580.00 | GST: Rs. 1,873.40 | Total: Rs. 12,893.40
[Event #4] HTTP 400 | Validation Error: Missing required fields: 'order_id', 'customer', and non-empty 'items'

Completed 4 serverless invocations in 7.69 ms.
```

---

## 💡 Key Takeaways
- **Containers (Docker):** Guarantee identical Python runtime environments from laptop to cloud with minimal Alpine image footprints and automated health checks.
- **Parallel Cloud APIs:** Combining stateless REST microservices with internal concurrency (`ThreadPoolExecutor`) improves batch throughput inside every container replica.
- **Serverless (FaaS):** Eliminates idle server management by executing stateless Python functions strictly on demand per incoming cloud event.
