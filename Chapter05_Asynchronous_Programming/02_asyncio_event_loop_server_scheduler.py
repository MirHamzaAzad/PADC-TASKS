"""
Chapter 5 - Recipe 2: Managing an Event Loop (`call_soon`, `call_later`, `stop`)
Book Reference: Chapter05/asyncio_event_loop.py

Real-World Scenario:
A Cloud Operations Monitor runs a lightweight single-threaded `asyncio` event
loop that schedules periodic round-robin health probes across 3 production
microservices:
    Payment Gateway -> Inventory Service -> Shipping Service -> Payment Gateway
using `loop.call_soon()`, `loop.call_later()`, and `loop.stop()` for a 3.5-second
monitoring window.
"""

import asyncio
import random

random.seed(7)


def check_payment_service(end_time, loop, cycle=1):
    latency_ms = random.randint(18, 65)
    print(f"[Cycle {cycle}] Payment Gateway Health Check   : 200 OK ({latency_ms} ms)")
    if (loop.time() + 0.4) < end_time:
        loop.call_later(0.35, check_inventory_service, end_time, loop, cycle)
    else:
        print("\n[Monitor] Scheduled monitoring window elapsed -> stopping event loop.")
        loop.stop()


def check_inventory_service(end_time, loop, cycle):
    latency_ms = random.randint(12, 48)
    print(f"[Cycle {cycle}] Inventory Service Health Check : 200 OK ({latency_ms} ms)")
    if (loop.time() + 0.4) < end_time:
        loop.call_later(0.35, check_shipping_service, end_time, loop, cycle)
    else:
        print("\n[Monitor] Scheduled monitoring window elapsed -> stopping event loop.")
        loop.stop()


def check_shipping_service(end_time, loop, cycle):
    latency_ms = random.randint(25, 80)
    print(f"[Cycle {cycle}] Shipping Service Health Check  : 200 OK ({latency_ms} ms)")
    if (loop.time() + 0.4) < end_time:
        loop.call_later(0.35, check_payment_service, end_time, loop, cycle + 1)
    else:
        print("\n[Monitor] Scheduled monitoring window elapsed -> stopping event loop.")
        loop.stop()


def main():
    print("=== Microservice Round-Robin Health Scheduler (Asyncio Event Loop) ===\n")
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    try:
        end_loop = loop.time() + 3.5
        loop.call_soon(check_payment_service, end_loop, loop, 1)
        loop.run_forever()
    finally:
        loop.close()
        print("[Monitor] Event loop closed cleanly.")


if __name__ == "__main__":
    main()
