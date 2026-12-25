"""
Chapter 4 - Recipe 3: Avoiding Deadlock Problems in Point-to-Point MPI
Book Reference: Chapter04/deadLockProblems.py

Real-World Scenario:
Two commercial banks — Bank A (Rank 0) and Bank B (Rank 1) — must exchange
daily inter-bank cheque clearing batches.
- WHY DEADLOCK HAPPENS: If BOTH banks call blocking `comm.recv()` first before
  sending (or both block in `comm.send()` for large payloads), each waits
  forever for the other -> circular-wait deadlock!
- SOLUTION 1 (default, mirrors book): Asymmetric ordering — Rank 0 receives
  first then sends; Rank 1 sends first then receives.
- SOLUTION 2 (`--mode sendrecv`): Combined atomic `comm.sendrecv()` call.

Run with:
    mpiexec -n 2 python 03_deadlock_avoidance_bank_clearing.py
    mpiexec -n 2 python 03_deadlock_avoidance_bank_clearing.py --mode sendrecv
"""

import sys
from mpi4py import MPI


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()
    use_sendrecv = "--mode" in sys.argv and "sendrecv" in sys.argv

    if size < 2:
        if rank == 0:
            print("This scenario requires at least 2 MPI processes.")
            print("Run with: mpiexec -n 2 python 03_deadlock_avoidance_bank_clearing.py")
        return

    if rank == 0:
        outgoing = {"from": "Meezan Clearing", "batch_id": "CLR-A09", "amount_pkr": 1_250_000}
        peer = 1
        if use_sendrecv:
            incoming = comm.sendrecv(outgoing, dest=peer, source=peer)
        else:
            # Asymmetric order: Rank 0 receives FIRST, then sends (prevents deadlock)
            incoming = comm.recv(source=peer)
            comm.send(outgoing, dest=peer)

        print(f"[Rank 0 - Meezan] Sent batch {outgoing['batch_id']} (Rs. {outgoing['amount_pkr']:,}) -> Rank {peer}")
        print(f"[Rank 0 - Meezan] Received batch {incoming['batch_id']} (Rs. {incoming['amount_pkr']:,}) <- Rank {peer}")
        net = incoming["amount_pkr"] - outgoing["amount_pkr"]
        print(f"[Rank 0 - Meezan] Net Settlement Position: Rs. {net:+,}")

    elif rank == 1:
        outgoing = {"from": "HBL Clearing", "batch_id": "CLR-B14", "amount_pkr": 1_580_000}
        peer = 0
        if use_sendrecv:
            incoming = comm.sendrecv(outgoing, dest=peer, source=peer)
        else:
            # Asymmetric order: Rank 1 sends FIRST, then receives (matches Rank 0)
            comm.send(outgoing, dest=peer)
            incoming = comm.recv(source=peer)

        print(f"[Rank 1 - HBL]    Sent batch {outgoing['batch_id']} (Rs. {outgoing['amount_pkr']:,}) -> Rank {peer}")
        print(f"[Rank 1 - HBL]    Received batch {incoming['batch_id']} (Rs. {incoming['amount_pkr']:,}) <- Rank {peer}")
        net = incoming["amount_pkr"] - outgoing["amount_pkr"]
        print(f"[Rank 1 - HBL]    Net Settlement Position: Rs. {net:+,}")


if __name__ == "__main__":
    main()
