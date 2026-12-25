"""
Chapter 3 - Recipe 3A: Running a Process in the Background (daemon=True)
Book Reference: Chapter03/run_background_processes.py

Real-World Scenario:
An online payment gateway runs two processes:
1. `BackgroundTelemetryMonitor` (daemon=True): Continuously logs server health
   metrics while the payment batch is active. Because it is a daemon, it is
   automatically terminated as soon as all non-daemon processes finish.
2. `ForegroundCheckoutBatch` (daemon=False): Processes critical customer
   payments and must run to completion.
"""

import multiprocessing
import time


def service_worker():
    name = multiprocessing.current_process().name
    print(f"Starting {name}", flush=True)

    if name == "BackgroundTelemetryMonitor":
        # Runs longer than checkout, but as a daemon it stops when foreground exits
        for tick in range(1, 10):
            print(f"  [Telemetry] Heartbeat #{tick} - CPU & Memory OK", flush=True)
            time.sleep(0.4)
        print(f"Exiting {name} (all heartbeats logged)", flush=True)
    else:
        for order_no in range(1, 4):
            print(f"  [Checkout]  Processing customer payment #{order_no}", flush=True)
            time.sleep(0.5)
        print(f"Exiting {name} (checkout batch complete)", flush=True)


if __name__ == "__main__":
    print("=== Daemon Background Process Demo (daemon=True) ===", flush=True)
    background_monitor = multiprocessing.Process(
        name="BackgroundTelemetryMonitor",
        target=service_worker,
    )
    background_monitor.daemon = True

    foreground_checkout = multiprocessing.Process(
        name="ForegroundCheckoutBatch",
        target=service_worker,
    )
    foreground_checkout.daemon = False

    background_monitor.start()
    foreground_checkout.start()

    # Wait only for the foreground non-daemon process.
    # Notice that `background_monitor` is terminated automatically when main exits.
    foreground_checkout.join()
    print("Main process exiting -> daemon telemetry monitor will stop automatically.", flush=True)
