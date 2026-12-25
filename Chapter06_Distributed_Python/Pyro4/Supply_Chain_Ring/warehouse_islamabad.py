"""
Pyro4 Chain Ring Node 3: Islamabad Hub -> forwards back to Karachi Hub
Book Reference: Chapter06/Pyro4/Second Example/server_chain_3.py
"""

import Pyro4
from approval_node import WarehouseApprovalNode

CURRENT_HUB = "Islamabad"
NEXT_HUB = "Karachi"
SERVICE_NAME = f"supplychain.ring.{CURRENT_HUB}"

if __name__ == "__main__":
    daemon = Pyro4.core.Daemon()
    node = WarehouseApprovalNode(CURRENT_HUB, NEXT_HUB)
    uri = daemon.register(node)
    ns = Pyro4.locateNS()
    ns.register(SERVICE_NAME, uri)

    print(f"[{CURRENT_HUB} Hub] Online as '{SERVICE_NAME}' -> next hop: {NEXT_HUB}")
    daemon.requestLoop()
