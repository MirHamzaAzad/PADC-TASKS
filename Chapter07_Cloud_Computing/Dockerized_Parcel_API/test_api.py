"""
Local verification test suite for the Containerized Flask Parcel API.
Uses Flask's built-in `test_client()` so every endpoint can be verified
locally even without starting Docker Desktop.
"""

import json
from app import app


def run_tests():
    client = app.test_client()

    print("=== 1. Testing GET / (Service Metadata) ===")
    r1 = client.get("/")
    assert r1.status_code == 200
    print(json.dumps(r1.get_json(), indent=2))

    print("\n=== 2. Testing GET /health (Cloud Health Probe) ===")
    r2 = client.get("/health")
    assert r2.status_code == 200 and r2.get_json()["status"] == "healthy"
    print(json.dumps(r2.get_json(), indent=2))

    print("\n=== 3. Testing GET /api/parcels/PK-1003 ===")
    r3 = client.get("/api/parcels/PK-1003")
    assert r3.status_code == 200 and r3.get_json()["recipient"] == "Mir Hamza Azad"
    print(json.dumps(r3.get_json(), indent=2))

    print("\n=== 4. Testing GET /api/parcels/INVALID (404 Handling) ===")
    r4 = client.get("/api/parcels/INVALID")
    assert r4.status_code == 404
    print(f"Status: {r4.status_code} | Body: {r4.get_json()}")

    print("\n=== 5. Testing POST /api/estimate-batch (Parallel Batch Calculation) ===")
    batch_payload = {
        "shipments": [
            {"id": "SHP-01", "weight_kg": 2.5, "distance_km": 1400, "express": True},
            {"id": "SHP-02", "weight_kg": 1.0, "distance_km": 380,  "express": False},
            {"id": "SHP-03", "weight_kg": 6.2, "distance_km": 950,  "express": True},
            {"id": "SHP-04", "weight_kg": 0.8, "distance_km": 180,  "express": False},
        ]
    }
    r5 = client.post("/api/estimate-batch", json=batch_payload)
    assert r5.status_code == 200
    data = r5.get_json()
    assert data["processed_count"] == 4
    print(json.dumps(data, indent=2))

    print("\nAll 5 Cloud Parcel API endpoint tests PASSED!")


if __name__ == "__main__":
    run_tests()
