"""
Pyro4 Chain Ring Node 1: Karachi Port Hub -> forwards to Lahore Hub
Book Reference: Chapter06/Pyro4/Second Example/server_chain_1.py
"""

import Pyro4
from approval_node import WarehouseApprovalNode

CURRENT_HUB = "Karachi"
NEXT_HUB = "Lahore"
SERVICE_NAME = f"supplychain.ring.{CURRENT_HUB}"

if __name__ == "__main__":
    daemon = Pyro4.core.Daemon()
    node = WarehouseApprovalNode(CURRENT_HUB, NEXT_HUB)
    uri = daemon.register(node)
    ns = Pyro4.locateNS()
    ns.register(SERVICE_NAME, uri)

    print(f"[{CURRENT_HUB} Hub] Online as '{SERVICE_NAME}' -> next hop: {NEXT_HUB}")
    daemon.requestLoop()
