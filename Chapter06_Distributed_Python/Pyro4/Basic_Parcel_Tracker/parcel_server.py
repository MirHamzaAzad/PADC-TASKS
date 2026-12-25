"""
Chapter 6 - Distributed Python (Pyro4 Remote Method Invocation — Server)
Book Reference: Chapter06/Pyro4/First Example/pyro_server.py

Real-World Scenario:
A Courier Logistics Backend exposes a `ParcelTrackingService` object over the
network using Pyro4 RMI and registers it with the Pyro4 Name Server under
`logistics.parcel_tracker`. Remote branch offices call its Python methods as
if the object were local.

Prerequisites (run in separate terminals):
    1. pyro4-ns
    2. python parcel_server.py
    3. python parcel_client.py
"""

import Pyro4


@Pyro4.expose
class ParcelTrackingService:
    """Remote Pyro4 service providing live courier parcel status lookups."""

    def __init__(self):
        self._parcels = {
            "PK-1001": {
                "recipient": "Ali Raza",
                "origin": "Karachi",
                "destination": "Islamabad",
                "status": "In Transit - Arrived at Lahore Sorting Hub",
            },
            "PK-1002": {
                "recipient": "Sara Khan",
                "origin": "Lahore",
                "destination": "Karachi",
                "status": "Out for Delivery",
            },
            "PK-1003": {
                "recipient": "Mir Hamza Azad",
                "origin": "Islamabad",
                "destination": "Peshawar",
                "status": "Delivered - Signed at Reception",
            },
        }

    def track_parcel(self, tracking_id):
        key = str(tracking_id).strip().upper()
        if key in self._parcels:
            info = self._parcels[key]
            return (
                f"Tracking {key} | Recipient: {info['recipient']} | "
                f"Route: {info['origin']} -> {info['destination']} | "
                f"Status: {info['status']}"
            )
        return f"Tracking {key} not found. Available IDs: {', '.join(self._parcels.keys())}"

    def list_tracking_ids(self):
        return list(self._parcels.keys())


def start_server():
    service = ParcelTrackingService()
    daemon = Pyro4.Daemon()
    ns = Pyro4.locateNS()
    uri = daemon.register(service)
    ns.register("logistics.parcel_tracker", uri)

    print("[Pyro4 Server] ParcelTrackingService ready.")
    print("[Pyro4 Server] Registered name: PYRONAME:logistics.parcel_tracker")
    print("[Pyro4 Server] Object URI     :", uri)
    daemon.requestLoop()


if __name__ == "__main__":
    start_server()
