"""
Chapter 6 - Distributed Python (Pyro4 Remote Method Invocation — Client)
Book Reference: Chapter06/Pyro4/First Example/pyro_client.py

Real-World Scenario:
A customer-service desktop app uses Pyro4's Name Server proxy shortcut
(`PYRONAME:logistics.parcel_tracker`) to invoke remote parcel tracking methods
transparently across processes or network machines.

Run (after starting `pyro4-ns` and `parcel_server.py`):
    python parcel_client.py
    python parcel_client.py PK-1003
"""

import sys
import Pyro4


def main():
    tracker = Pyro4.Proxy("PYRONAME:logistics.parcel_tracker")

    available = tracker.list_tracking_ids()
    print(f"[Pyro4 Client] Connected to ParcelTrackingService. Available IDs: {available}")

    if len(sys.argv) > 1:
        tracking_id = sys.argv[1].strip()
    else:
        tracking_id = input("Enter parcel tracking ID (e.g., PK-1001): ").strip()

    result = tracker.track_parcel(tracking_id)
    print(f"[Pyro4 Client] Remote Response:\n  {result}")


if __name__ == "__main__":
    main()
