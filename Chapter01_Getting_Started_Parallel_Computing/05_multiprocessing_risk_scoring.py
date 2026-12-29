"""
Chapter 1 - Recipe 5: Multiprocessing on a CPU-Bound Workload (Bypassing the GIL)
Book Reference: Chapter01/multiprocessing_test.py

Real-World Scenario:
Runs the exact same 6 batches of 800,000 Monte Carlo risk simulations across
6 separate OS processes (`multiprocessing.Process`). Each process has its own
Python interpreter and memory space, enabling true multi-core CPU parallelism.
"""

import multiprocessing
import time
from fraud_workload import run_risk_simulation

SAMPLE_SIZE = 3_000_000
NUM_PROCESSES = 6


def main():
    start_time = time.perf_counter()
    jobs = []

    for i in range(NUM_PROCESSES):
        out_list = []
        process = multiprocessing.Process(
            name=f"RiskProcess-{i + 1}",
            target=run_risk_simulation,
            args=(SAMPLE_SIZE, out_list),
        )
        jobs.append(process)

    for job in jobs:
        job.start()

    for job in jobs:
        job.join()

    elapsed = round(time.perf_counter() - start_time, 3)
    print(f"Multiprocessing risk simulation complete ({NUM_PROCESSES * SAMPLE_SIZE:,} samples across {NUM_PROCESSES} processes).")
    print(f"Multiprocessing execution time = {elapsed} seconds")


if __name__ == "__main__":
    main()
