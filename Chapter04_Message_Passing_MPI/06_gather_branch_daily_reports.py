"""
Chapter 4 - Recipe 6: Collective Communication — Gather (`comm.gather`)
Book Reference: Chapter04/gather.py

Real-World Scenario:
At closing time, every regional retail branch independently computes its
daily revenue summary (orders count, total revenue, average order value).
Using `comm.gather()`, all branch reports are collected back at Head Office
(Rank 0), which prints a consolidated executive revenue dashboard.

Run with:
    mpiexec -n 4 python 06_gather_branch_daily_reports.py
"""

from mpi4py import MPI


def main():
    comm = MPI.COMM_WORLD
    size = comm.Get_size()
    rank = comm.Get_rank()

    branches = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Quetta", "Multan", "Faisalabad", "Sialkot"]
    branch_name = branches[rank % len(branches)] + (f"-{rank}" if rank >= len(branches) else "")

    # Deterministic per-rank daily figures
    orders_count = 120 + (rank * 35)
    total_revenue = (rank + 1) * 185_000
    avg_basket = round(total_revenue / orders_count, 2)

    local_report = {
        "rank": rank,
        "branch": branch_name,
        "orders": orders_count,
        "revenue_pkr": total_revenue,
        "avg_basket": avg_basket,
    }

    # All-to-one gather into root process (Rank 0)
    all_reports = comm.gather(local_report, root=0)

    if rank == 0:
        print(f"=== Head Office Consolidated Daily Closing Report ({size} Branches) ===")
        print(f"{'Rank':<6} {'Branch':<14} {'Orders':>8} {'Revenue (Rs.)':>16} {'Avg Basket':>13}")
        print("-" * 62)
        grand_orders = 0
        grand_revenue = 0
        for rep in all_reports:
            grand_orders += rep["orders"]
            grand_revenue += rep["revenue_pkr"]
            print(
                f"{rep['rank']:<6} {rep['branch']:<14} {rep['orders']:>8} "
                f"{rep['revenue_pkr']:>16,} {rep['avg_basket']:>13,.2f}"
            )
        print("-" * 62)
        print(f"NATIONAL TOTAL         {grand_orders:>8} {grand_revenue:>16,}")


if __name__ == "__main__":
    main()
