"""
Chapter 4 - Recipe 8: Collective Communication — Reduction (`comm.Reduce`)
Book Reference: Chapter04/reduction.py

Real-World Scenario:
An e-commerce platform operates regional data centers across the country.
Each data center records an 8-hour sales array (hours 09:00 to 16:00, in PKR).
Using `comm.Reduce(..., op=MPI.SUM)` and `comm.Reduce(..., op=MPI.MAX)`,
Headquarters (Rank 0) aggregates both:
1. Total national hourly revenue across all regions (`MPI.SUM`)
2. Peak single-region hourly sales for capacity planning (`MPI.MAX`)

Run with:
    mpiexec -n 4 python 08_reduction_national_revenue_sum.py
"""

import numpy as np
from mpi4py import MPI


def main():
    comm = MPI.COMM_WORLD
    size = comm.Get_size()
    rank = comm.Get_rank()

    hours = 8  # 09:00 through 16:00
    # Simulated hourly regional sales in PKR (modern np.int64 replaces deprecated numpy.int)
    regional_sales = (rank + 1) * np.array(
        [15_000, 22_000, 31_000, 45_000, 52_000, 48_000, 39_000, 28_000],
        dtype=np.int64,
    )

    national_total = np.zeros(hours, dtype=np.int64)
    regional_peak = np.zeros(hours, dtype=np.int64)

    print(f"[Region Rank {rank}] Local hourly sales (PKR): {regional_sales.tolist()}")

    # Reduce all regional arrays into Rank 0 using SUM and MAX
    comm.Reduce(regional_sales, national_total, root=0, op=MPI.SUM)
    comm.Reduce(regional_sales, regional_peak, root=0, op=MPI.MAX)

    if rank == 0:
        print(f"\n=== Headquarters Aggregated Report ({size} Regions via MPI.Reduce) ===")
        for h in range(hours):
            hour_label = f"{9 + h:02d}:00"
            print(
                f"  Hour {hour_label} | National Total: Rs. {national_total[h]:>9,} | "
                f"Peak Region: Rs. {regional_peak[h]:>8,}"
            )
        print(f"  Grand 8-Hour National Revenue: Rs. {int(np.sum(national_total)):,}")


if __name__ == "__main__":
    main()
