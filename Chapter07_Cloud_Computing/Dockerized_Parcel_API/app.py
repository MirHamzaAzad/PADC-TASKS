"""
Chapter 7 - Cloud Computing: Containerized Python Microservice (Flask + Docker)
Book Reference: Chapter07/codes/how to containerize a Python application/dockerize.py

Real-World Scenario:
PakExpress Cloud Parcel Tracking & Parallel Batch Shipping Estimator API.
Designed to be packaged into a lightweight Alpine Docker container and deployed
on cloud platforms (Docker Compose, Kubernetes, AWS ECS, or PythonAnywhere).

Endpoints:
    GET  /                          -> Service & container runtime metadata
    GET  /health                    -> Cloud orchestrator health probe
    GET  /api/parcels               -> List all active parcels
    GET  /api/parcels/<tracking_id> -> Track a specific parcel
    POST /api/estimate-batch        -> Parallel batch shipping rate calculation
"""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import os
import socket
import time
from flask import Flask, jsonify, request

app = Flask(__name__)
START_TIME = time.time()

PARCELS_DB = {
    "PK-1001": {
        "tracking_id": "PK-1001",
        "recipient": "Ali Raza",
        "origin": "Karachi",
        "destination": "Islamabad",
        "weight_kg": 2.4,
        "status": "In Transit - Lahore Hub",
    },
    "PK-1002": {
        "tracking_id": "PK-1002",
        "recipient": "Sara Khan",
        "origin": "Lahore",
        "destination": "Karachi",
        "weight_kg": 1.1,
        "status": "Out for Delivery",
    },
    "PK-1003": {
        "tracking_id": "PK-1003",
        "recipient": "Mir Hamza Azad",
        "origin": "Islamabad",
        "destination": "Peshawar",
        "weight_kg": 4.8,
        "status": "Delivered",
    },
}


def _estimate_single_shipment(shipment):
    """Calculate shipping cost, GST, and ETA for a single shipment request."""
    shipment_id = shipment.get("id", "UNKNOWN")
    weight_kg = float(shipment.get("weight_kg", 1.0))
    distance_km = float(shipment.get("distance_km", 100.0))
    express = bool(shipment.get("express", False))

    base_fee = 250.0
    weight_charge = weight_kg * 120.0
    distance_charge = distance_km * 0.45
    subtotal = base_fee + weight_charge + distance_charge
    if express:
        subtotal *= 1.5

    gst = round(subtotal * 0.17, 2)
    total = round(subtotal + gst, 2)
    eta_days = 1 if express else (2 if distance_km <= 500 else 4)

    return {
        "id": shipment_id,
        "weight_kg": weight_kg,
        "distance_km": distance_km,
        "service_tier": "EXPRESS" if express else "STANDARD",
        "subtotal_pkr": round(subtotal, 2),
        "gst_pkr": gst,
        "total_pkr": total,
        "estimated_days": eta_days,
    }


@app.route("/", methods=["GET"])
def service_overview():
    return jsonify(
        {
            "service": "PakExpress Cloud Parcel API",
            "environment": os.getenv("APP_ENV", "development"),
            "region": os.getenv("SERVICE_REGION", "local"),
            "container_host": socket.gethostname(),
            "pid": os.getpid(),
            "cpu_count": os.cpu_count(),
            "uptime_seconds": round(time.time() - START_TIME, 2),
            "endpoints": [
                "GET /health",
                "GET /api/parcels",
                "GET /api/parcels/<tracking_id>",
                "POST /api/estimate-batch",
            ],
        }
    )


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify(
        {
            "status": "healthy",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "container_host": socket.gethostname(),
        }
    ), 200


@app.route("/api/parcels", methods=["GET"])
def list_parcels():
    return jsonify({"count": len(PARCELS_DB), "parcels": list(PARCELS_DB.values())})


@app.route("/api/parcels/<tracking_id>", methods=["GET"])
def get_parcel(tracking_id):
    parcel = PARCELS_DB.get(tracking_id.upper())
    if not parcel:
        return jsonify({"error": f"Parcel '{tracking_id}' not found"}), 404
    return jsonify(parcel)


@app.route("/api/estimate-batch", methods=["POST"])
def estimate_batch():
    payload = request.get_json(silent=True) or {}
    shipments = payload.get("shipments")
    if not isinstance(shipments, list) or not shipments:
        return jsonify({"error": "Provide a non-empty 'shipments' list in JSON body"}), 400

    t0 = time.time()
    workers = min(len(shipments), max(2, os.cpu_count() or 2))
    with ThreadPoolExecutor(max_workers=workers) as executor:
        estimates = list(executor.map(_estimate_single_shipment, shipments))
    elapsed_ms = round((time.time() - t0) * 1000, 3)

    grand_total = round(sum(item["total_pkr"] for item in estimates), 2)
    return jsonify(
        {
            "processed_count": len(estimates),
            "parallel_workers": workers,
            "processing_time_ms": elapsed_ms,
            "grand_total_pkr": grand_total,
            "estimates": estimates,
        }
    )


if __name__ == "__main__":
    port = int(os.getenv("PORT", "5000"))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
