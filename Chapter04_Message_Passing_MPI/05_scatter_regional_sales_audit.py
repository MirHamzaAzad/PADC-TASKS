"""
Chapter 4 - Recipe 5: Collective Communication — Scatter (`comm.scatter`)
Book Reference: Chapter04/scatter.py

Real-World Scenario:
An e-commerce finance department (Rank 0) has a batch of regional store
transaction bundles that must be audited for high-value compliance flags.
Using `comm.scatter()`, Rank 0 splits the workload into `size` distinct chunks
and distributes one unique chunk to each MPI auditor process.

Run with:
    mpiexec -n 4 python 05_scatter_regional_sales_audit.py
"""

from mpi4py import MPI

HIGH_VALUE_THRESHOLD = 50_000


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()
    size = comm.Get_size()

    if rank == 0:
        # Prepare exactly `size` transaction batches (one per process)
        base_transactions = [
            12_000, 58_500, 19_200, 74_000,
            23_400, 31_000, 92_500, 15_800,
            64_200, 18_900, 41_300, 88_000,
            27_500, 53_100, 14_700, 36_900,
        ]
        # Partition evenly across all MPI processes
        chunks = [base_transactions[i::size] for i in range(size)]
        print(f"[Rank 0 - Audit Coordinator] Scattering {len(base_transactions)} transactions across {size} nodes...")
    else:
        chunks = None

    local_batch = comm.scatter(chunks, root=0)

    local_total = sum(local_batch)
    flagged = [amt for amt in local_batch if amt >= HIGH_VALUE_THRESHOLD]

    print(
        f"[Rank {rank} - Auditor Node] Assigned batch: {local_batch} | "
        f"Subtotal: Rs. {local_total:,} | High-value flags (>={HIGH_VALUE_THRESHOLD:,}): {flagged}"
    )


if __name__ == "__main__":
    main()
