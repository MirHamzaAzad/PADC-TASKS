"""
Chapter 1 - Recipe 4: Multithreading on a CPU-Bound Workload (GIL Demonstration)
Book Reference: Chapter01/multithreading_test.py

Real-World Scenario:
Runs the exact same 6 batches of 800,000 Monte Carlo risk simulations using
6 Python `threading.Thread` workers.
(Fixes the original book script's bug where `target=do_something(...)` invoked
the function synchronously instead of passing `target=..., args=(...)`.)

Key Observation:
Because CPython's Global Interpreter Lock (GIL) allows only one thread to execute
Python bytecode at a time, CPU-bound threads do NOT beat serial execution.
"""

import threading
import time
from fraud_workload import run_risk_simulation

SAMPLE_SIZE = 3_000_000
NUM_THREADS = 6


def main():
    start_time = time.perf_counter()
    jobs = []

    for i in range(NUM_THREADS):
        out_list = []
        thread = threading.Thread(
            name=f"RiskThread-{i + 1}",
            target=run_risk_simulation,
            args=(SAMPLE_SIZE, out_list),
        )
        jobs.append(thread)

    for job in jobs:
        job.start()

    for job in jobs:
        job.join()

    elapsed = round(time.perf_counter() - start_time, 3)
    print(f"Multithreading risk simulation complete ({NUM_THREADS * SAMPLE_SIZE:,} samples across {NUM_THREADS} threads).")
    print(f"Multithreading execution time = {elapsed} seconds")


if __name__ == "__main__":
    main()
