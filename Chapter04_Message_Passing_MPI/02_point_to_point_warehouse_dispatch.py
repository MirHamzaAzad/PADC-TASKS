"""
Chapter 4 - Recipe 2: Point-to-Point Communication (`send` and `recv`)
Book Reference: Chapter04/pointToPointCommunication.py

Real-World Scenario:
A national logistics network uses direct point-to-point MPI messages between
specific hubs:
- Rank 0 (Headquarters) sends a priority shipment manifest directly to Rank 2 (Lahore Hub).
- Rank 1 (Inventory Controller) sends an urgent restock alert directly to Rank 3 (Karachi Port).

Run with:
    mpiexec -n 4 python 02_point_to_point_warehouse_dispatch.py
"""

from mpi4py import MPI


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    if size < 4:
        if rank == 0:
            print("This scenario requires at least 4 MPI processes.")
            print("Run with: mpiexec -n 4 python 02_point_to_point_warehouse_dispatch.py")
        return

    if rank == 0:
        shipment_manifest = {
            "shipment_id": "SHP-2026-881",
            "destination": "Lahore Central Hub",
            "parcels": 420,
            "priority": "EXPRESS",
        }
        dest = 2
        comm.send(shipment_manifest, dest=dest, tag=10)
        print(f"[Rank 0 - Headquarters] Sent shipment manifest {shipment_manifest['shipment_id']} -> Rank {dest}")

    elif rank == 1:
        restock_alert = {
            "sku": "ELEC-LAPTOP-14",
            "units_needed": 150,
            "urgency": "HIGH",
        }
        dest = 3
        comm.send(restock_alert, dest=dest, tag=20)
        print(f"[Rank 1 - InventoryCtrl] Sent restock alert for {restock_alert['sku']} -> Rank {dest}")

    elif rank == 2:
        received_manifest = comm.recv(source=0, tag=10)
        print(
            f"[Rank 2 - Lahore Hub]    Received from Rank 0 -> "
            f"Shipment {received_manifest['shipment_id']} ({received_manifest['parcels']} parcels, "
            f"{received_manifest['priority']})"
        )

    elif rank == 3:
        received_alert = comm.recv(source=1, tag=20)
        print(
            f"[Rank 3 - Karachi Port]  Received from Rank 1 -> "
            f"Restock {received_alert['units_needed']} units of {received_alert['sku']} "
            f"(Urgency: {received_alert['urgency']})"
        )

    else:
        print(f"[Rank {rank}] Standby node — no direct point-to-point messages assigned.")


if __name__ == "__main__":
    main()
