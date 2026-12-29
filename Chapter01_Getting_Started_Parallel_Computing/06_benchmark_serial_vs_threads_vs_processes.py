"""
Chapter 1 - Recipe 6: Head-to-Head Benchmark — Serial vs. Threads vs. Processes
Book Reference: Chapter01/thread_and_processes.py

Real-World Scenario:
Compares Serial, Multithreading, and Multiprocessing across TWO realistic
enterprise workloads:
1. CPU-Bound Workload: Financial Risk Scoring (6 x 800,000 Monte Carlo samples)
   -> Multiprocessing beats Serial & Threads by utilizing multiple CPU cores.
2. I/O-Bound Workload: Querying 6 external Payment Gateway APIs (0.4s latency)
   -> Multithreading achieves ~6x speedup with minimal startup overhead!
"""

import multiprocessing
import os
import threading
import time
from fraud_workload import run_risk_simulation

NUM_WORKERS = 6
CPU_SAMPLE_SIZE = 3_000_000
IO_DELAY_SECONDS = 0.4


def simulate_payment_api_call(delay_sec):
    """Simulate waiting on a network/database I/O call."""
    time.sleep(delay_sec)


def benchmark_cpu_bound():
    print(f"=== Workload A: CPU-Bound Risk Scoring ({NUM_WORKERS} x {CPU_SAMPLE_SIZE:,} samples, CPUs={os.cpu_count()}) ===")

    # 1. Serial
    t0 = time.perf_counter()
    for _ in range(NUM_WORKERS):
        run_risk_simulation(CPU_SAMPLE_SIZE, [])
    t_serial = round(time.perf_counter() - t0, 3)

    # 2. Multithreading
    t0 = time.perf_counter()
    threads = [
        threading.Thread(target=run_risk_simulation, args=(CPU_SAMPLE_SIZE, []))
        for _ in range(NUM_WORKERS)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    t_threads = round(time.perf_counter() - t0, 3)

    # 3. Multiprocessing
    t0 = time.perf_counter()
    procs = [
        multiprocessing.Process(target=run_risk_simulation, args=(CPU_SAMPLE_SIZE, []))
        for _ in range(NUM_WORKERS)
    ]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    t_procs = round(time.perf_counter() - t0, 3)

    print(f"  Serial          : {t_serial:>6.3f}s  (1.00x baseline)")
    print(f"  Multithreading  : {t_threads:>6.3f}s  ({t_serial / t_threads:.2f}x — limited by CPython GIL)")
    print(f"  Multiprocessing : {t_procs:>6.3f}s  ({t_serial / t_procs:.2f}x — true multi-core speedup)\n")


def benchmark_io_bound():
    print(f"=== Workload B: I/O-Bound Payment Gateway Checks ({NUM_WORKERS} requests x {IO_DELAY_SECONDS}s latency) ===")

    # 1. Serial
    t0 = time.perf_counter()
    for _ in range(NUM_WORKERS):
        simulate_payment_api_call(IO_DELAY_SECONDS)
    t_serial = round(time.perf_counter() - t0, 3)

    # 2. Multithreading
    t0 = time.perf_counter()
    threads = [
        threading.Thread(target=simulate_payment_api_call, args=(IO_DELAY_SECONDS,))
        for _ in range(NUM_WORKERS)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    t_threads = round(time.perf_counter() - t0, 3)

    # 3. Multiprocessing
    t0 = time.perf_counter()
    procs = [
        multiprocessing.Process(target=simulate_payment_api_call, args=(IO_DELAY_SECONDS,))
        for _ in range(NUM_WORKERS)
    ]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    t_procs = round(time.perf_counter() - t0, 3)

    print(f"  Serial          : {t_serial:>6.3f}s  (1.00x baseline)")
    print(f"  Multithreading  : {t_threads:>6.3f}s  ({t_serial / t_threads:.2f}x — ideal for I/O-bound tasks)")
    print(f"  Multiprocessing : {t_procs:>6.3f}s  ({t_serial / t_procs:.2f}x — higher OS spawn overhead)")


if __name__ == "__main__":
    benchmark_cpu_bound()
    benchmark_io_bound()
