"""
Chapter 3 - Recipe 1: Spawning Processes (Direct & Imported Module Namespace)
Book Reference: Chapter03/spawning_processes.py & spawning_processes_namespace.py

Real-World Scenario:
An e-commerce warehouse (e.g., Daraz/ShopPK) receives a batch of customer orders.
Each order is assigned to an independent OS process via `multiprocessing.Process`
using a worker imported from an external module (`order_worker.py`).
Compares sequential spawning (join inside loop, as in the basic recipe) against
parallel process execution (join after all processes start).
"""

import multiprocessing
import time
from order_worker import fulfill_order


ORDERS = [
    (101, "Ali",    "Wireless Mouse",    3500, 1.0),
    (102, "Sara",   "Mechanical Keyboard", 9500, 1.5),
    (103, "Hamza",  "USB-C Hub",         4200, 1.0),
    (104, "Ayesha", "Laptop Stand",      5800, 1.2),
]


def run_sequential_processes():
    """Spawn each process and join immediately (one order at a time)."""
    print("=== Mode 1: Spawning Processes Sequentially (join inside loop) ===", flush=True)
    start = time.time()
    for order in ORDERS:
        process = multiprocessing.Process(target=fulfill_order, args=order)
        process.start()
        process.join()
    elapsed = round(time.time() - start, 2)
    print(f"--- Sequential process execution time: {elapsed} seconds ---\n", flush=True)
    return elapsed


def run_parallel_processes():
    """Spawn all order processes concurrently, then wait for all to complete."""
    print("=== Mode 2: Spawning Processes in Parallel (join after starting all) ===", flush=True)
    start = time.time()
    processes = []
    for order in ORDERS:
        process = multiprocessing.Process(target=fulfill_order, args=order)
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    elapsed = round(time.time() - start, 2)
    print(f"--- Parallel process execution time: {elapsed} seconds ---\n", flush=True)
    return elapsed


if __name__ == "__main__":
    seq_time = run_sequential_processes()
    par_time = run_parallel_processes()
    print(f"Summary: Sequential = {seq_time}s | Parallel = {par_time}s")
    print(f"Speedup achieved: {round(seq_time / par_time, 2)}x")
