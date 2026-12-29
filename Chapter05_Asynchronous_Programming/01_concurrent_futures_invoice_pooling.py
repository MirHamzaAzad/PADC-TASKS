"""
Chapter 5 - Recipe 1: Pooling with `concurrent.futures` (Sequential vs ThreadPool vs ProcessPool)
Book Reference: Chapter05/concurrent_futures_pooling.py

Real-World Scenario:
An e-commerce billing engine runs a CPU-heavy invoice hash & tax compliance
audit across 10 enterprise orders. Compares:
1. Sequential execution
2. `concurrent.futures.ThreadPoolExecutor(max_workers=5)`
3. `concurrent.futures.ProcessPoolExecutor(max_workers=5)`
(Modernized from Python 3.7's removed `time.clock()` to `time.perf_counter()`.)
"""

import concurrent.futures
import time

ORDER_AMOUNTS = [
    ("ORD-101", 12_500),
    ("ORD-102", 24_000),
    ("ORD-103", 18_750),
    ("ORD-104", 31_200),
    ("ORD-105",  9_800),
    ("ORD-106", 45_600),
    ("ORD-107", 27_400),
    ("ORD-108", 16_900),
    ("ORD-109", 52_000),
    ("ORD-110", 21_300),
]


def audit_order_compliance(order):
    """Simulate CPU-intensive compliance checksum + 17% GST calculation."""
    order_id, amount = order
    checksum = 0
    for i in range(1_200_000):
        checksum += (i * 3 + amount) % 97
    gst = round(amount * 0.17, 2)
    return order_id, round(amount + gst, 2), checksum % 1000


def evaluate_and_print(order):
    order_id, grand_total, audit_code = audit_order_compliance(order)
    print(f"  [{order_id}] Total (incl. GST): Rs. {grand_total:>10,.2f} | Audit Code: #{audit_code:03d}", flush=True)


if __name__ == "__main__":
    print("=== 1. Sequential Execution ===", flush=True)
    t0 = time.perf_counter()
    for order in ORDER_AMOUNTS:
        evaluate_and_print(order)
    t_seq = round(time.perf_counter() - t0, 3)
    print(f"--> Sequential Execution Time   : {t_seq} seconds\n", flush=True)

    print("=== 2. ThreadPoolExecutor (max_workers=5) ===", flush=True)
    t0 = time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(evaluate_and_print, order) for order in ORDER_AMOUNTS]
        for fut in concurrent.futures.as_completed(futures):
            fut.result()
    t_thread = round(time.perf_counter() - t0, 3)
    print(f"--> Thread Pool Execution Time  : {t_thread} seconds\n", flush=True)

    print("=== 3. ProcessPoolExecutor (max_workers=5) ===", flush=True)
    t0 = time.perf_counter()
    with concurrent.futures.ProcessPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(evaluate_and_print, order) for order in ORDER_AMOUNTS]
        for fut in concurrent.futures.as_completed(futures):
            fut.result()
    t_proc = round(time.perf_counter() - t0, 3)
    print(f"--> Process Pool Execution Time : {t_proc} seconds\n", flush=True)

    print("=== Summary ===")
    print(f"Sequential   : {t_seq:.3f}s")
    print(f"ThreadPool   : {t_thread:.3f}s  (CPU-bound -> GIL limits speedup)")
    print(f"ProcessPool  : {t_proc:.3f}s  (Speedup: {t_seq / t_proc:.2f}x via multi-core processes)")
