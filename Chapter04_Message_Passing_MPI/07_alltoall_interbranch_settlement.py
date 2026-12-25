"""
Chapter 4 - Recipe 7: Collective Communication — Alltoall (`comm.Alltoall`)
Book Reference: Chapter04/alltoall.py

Real-World Scenario:
A national inter-bank clearing network connects `N` regional banks.
Each bank holds a NumPy vector of outgoing cheque transfer amounts (in thousands
of PKR) where index `j` is the payout owed to Bank `j`.
Using `comm.Alltoall(senddata, recvdata)`, every bank simultaneously sends its
payouts to all peers and receives incoming payments from all peers in a single
collective matrix transpose, then computes its net settlement balance.

Run with:
    mpiexec -n 4 python 07_alltoall_interbranch_settlement.py
"""

import numpy as np
from mpi4py import MPI


def main():
    comm = MPI.COMM_WORLD
    size = comm.Get_size()
    rank = comm.Get_rank()

    # Outgoing transfers from this bank (in Rs. thousands) to bank 0..size-1.
    # Asymmetric formula so Outgoing != Incoming, clearly illustrating Alltoall transpose.
    senddata = np.array([(rank + 1) * 20 + (dest + 1) * 5 for dest in range(size)], dtype=np.int64)
    senddata[rank] = 0  # A bank does not owe cheque settlements to itself

    recvdata = np.empty(size, dtype=np.int64)

    # Collective all-to-all exchange
    comm.Alltoall(senddata, recvdata)

    total_sent = int(np.sum(senddata))
    total_received = int(np.sum(recvdata))
    net_position = total_received - total_sent

    print(
        f"[Bank Rank {rank}] Outgoing (k PKR): {senddata.tolist()} (Total Out: {total_sent}) | "
        f"Incoming (k PKR): {recvdata.tolist()} (Total In: {total_received}) | "
        f"Net Position: {net_position:+d}k PKR"
    )


if __name__ == "__main__":
    main()
