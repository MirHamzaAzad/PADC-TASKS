"""
Helper module for Chapter 3 - Process Spawning across module namespaces.
Mirrors the book's `myFunc.py` / `spawning_processes_namespace.py` pattern,
adapted to a real-world e-commerce order fulfillment worker.
"""

import os
import time


def fulfill_order(order_id, customer_name, item_name, amount_pkr, processing_time):
    """Simulate fulfilling a single e-commerce order inside its own OS process."""
    pid = os.getpid()
    print(
        f"[PID {pid}] Started Order #{order_id} | Customer: {customer_name:<6} | "
        f"Item: {item_name:<18} | Amount: Rs. {amount_pkr:,}"
    )
    time.sleep(processing_time)
    print(
        f"[PID {pid}] Completed Order #{order_id} | Customer: {customer_name:<6} | "
        f"Status: Dispatched"
    )
