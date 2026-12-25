"""
Chapter 6 - Distributed Python (Pyro4 Chain Topology — Dispatch Client)
Book Reference: Chapter06/Pyro4/Second Example/client_chain.py

Run order (each in its own terminal):
    1. pyro4-ns
    2. python warehouse_karachi.py
    3. python warehouse_lahore.py
    4. python warehouse_islamabad.py
    5. python dispatch_client.py
"""

import Pyro4


def main():
    karachi_hub = Pyro4.core.Proxy("PYRONAME:supplychain.ring.Karachi")
    shipment_tag = "CARGO-SHP-905"
    print(f"[Dispatch Client] Submitting {shipment_tag} into Karachi -> Lahore -> Islamabad ring...")

    clearance_log = karachi_hub.clear_shipment([shipment_tag])
    print("\n=== Distributed Multi-Hub Clearance Audit Trail ===")
    for step_no, entry in enumerate(clearance_log, start=1):
        print(f"  Step {step_no}: {entry}")


if __name__ == "__main__":
    main()
