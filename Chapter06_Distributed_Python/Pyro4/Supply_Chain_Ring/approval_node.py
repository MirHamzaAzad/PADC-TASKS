"""
Chapter 6 - Distributed Python (Pyro4 Chain Topology — Shared Node Class)
Book Reference: Chapter06/Pyro4/Second Example/chainTopology.py

Real-World Scenario:
A Multi-City Supply Chain Approval Ring connects 3 regional logistics hubs:
    Karachi -> Lahore -> Islamabad -> back to Karachi

When an inter-city high-value cargo shipment is submitted, each hub remotely
invokes `clear_shipment()` on the next hub in the ring via Pyro4 until the
request returns to the originating hub, confirming full multi-hub clearance.
"""

import Pyro4


@Pyro4.expose
class WarehouseApprovalNode:
    """Distributed Pyro4 ring node that stamps and forwards cargo clearance."""

    def __init__(self, hub_name, next_hub_name):
        self.hub_name = hub_name
        self.next_hub_name = next_hub_name
        self.next_hub_proxy = None

    def clear_shipment(self, audit_trail):
        if self.next_hub_proxy is None:
            self.next_hub_proxy = Pyro4.core.Proxy(
                f"PYRONAME:supplychain.ring.{self.next_hub_name}"
            )

        if self.hub_name in audit_trail:
            print(f"[{self.hub_name} Hub] Clearance returned to origin; approval ring complete!")
            return [f"CLEARANCE_FINALIZED at {self.hub_name}"]

        print(f"[{self.hub_name} Hub] Stamped shipment -> forwarding to {self.next_hub_name} Hub")
        audit_trail.append(self.hub_name)
        result = self.next_hub_proxy.clear_shipment(audit_trail)
        result.insert(0, f"Approved by {self.hub_name} Hub")
        return result
