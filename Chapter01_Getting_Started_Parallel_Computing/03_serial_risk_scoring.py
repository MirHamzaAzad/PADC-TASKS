"""
Chapter 1 - Recipe 3: Serial Execution Baseline
Book Reference: Chapter01/serial_test.py

Real-World Scenario:
Runs 6 batches of 800,000 Monte Carlo payment risk simulations sequentially on
a single CPU core to establish a timing baseline before applying multithreading
or multiprocessing.
"""

import time
from fraud_workload import run_risk_simulation

SAMPLE_SIZE = 3_000_000
NUM_BATCHES = 6


def main():
    start_time = time.perf_counter()
    total_scored = 0

    for batch_id in range(1, NUM_BATCHES + 1):
        out_list = []
        scored = run_risk_simulation(SAMPLE_SIZE, out_list)
        total_scored += scored
        print(f"[Serial] Batch #{batch_id}/{NUM_BATCHES} scored {scored:,} risk samples.")

    elapsed = round(time.perf_counter() - start_time, 3)
    print(f"\nSerial risk simulation complete ({total_scored:,} total samples).")
    print(f"Serial execution time = {elapsed} seconds")


if __name__ == "__main__":
    main()
