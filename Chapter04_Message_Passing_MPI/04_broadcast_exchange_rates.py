"""
Chapter 4 - Recipe 4: Collective Communication — Broadcast (`comm.bcast`)
Book Reference: Chapter04/broadcast.py

Real-World Scenario:
At 09:00 AM, the Central Bank Treasury (Rank 0) publishes the official daily
foreign exchange rates (`USD`, `EUR`, `GBP`, `SAR` to PKR).
Using `comm.bcast()`, the exact same rate table is broadcast simultaneously to
every regional branch node so each branch can process local customer remittances.

Run with:
    mpiexec -n 4 python 04_broadcast_exchange_rates.py
"""

from mpi4py import MPI


def main():
    comm = MPI.COMM_WORLD
    rank = comm.Get_rank()

    if rank == 0:
        fx_rates = {
            "date": "2026-12-26",
            "USD": 278.50,
            "EUR": 302.10,
            "GBP": 354.75,
            "SAR": 74.25,
        }
        print(f"[Rank 0 - Central Treasury] Broadcasting daily FX rates ({fx_rates['date']})...")
    else:
        fx_rates = None

    # One-to-all broadcast from root=0 to every process in COMM_WORLD
    fx_rates = comm.bcast(fx_rates, root=0)

    # Each branch uses the broadcasted FX rates to convert a local remittance
    branch_remittances = [
        ("Karachi Main",    "USD", 1200),
        ("Lahore Gulberg",  "GBP",  850),
        ("Islamabad F-7",   "EUR",  600),
        ("Peshawar Cantt",  "SAR", 4500),
    ]
    branch_name, currency, foreign_amt = branch_remittances[rank % len(branch_remittances)]
    pkr_value = foreign_amt * fx_rates[currency]

    print(
        f"[Rank {rank} - {branch_name:<15}] Received FX Table | "
        f"Converted {foreign_amt:,} {currency} @ {fx_rates[currency]} -> Rs. {pkr_value:,.2f}"
    )


if __name__ == "__main__":
    main()
