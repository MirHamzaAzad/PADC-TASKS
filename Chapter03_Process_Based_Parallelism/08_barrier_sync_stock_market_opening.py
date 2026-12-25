"""
Chapter 3 - Recipe 8: Synchronizing Processes with Barrier and Lock
Book Reference: Chapter03/processes_barrier.py

Real-World Scenario:
At a Stock Exchange (PSX) market open:
- Synchronized Trading Desks (Karachi, Lahore, Islamabad) each take different
  boot-up times to load order books, then wait at a `Barrier(3)` so all three
  begin trading at the EXACT same opening bell timestamp. A `Lock()` ensures
  clean, ungarbled console logging.
- Unsynchronized Desks (without a barrier) start trading immediately upon boot,
  resulting in staggered, unfair start times.
"""

import multiprocessing
from multiprocessing import Barrier, Lock, Process
from datetime import datetime
import time


def trading_desk_with_barrier(boot_delay, opening_bell, log_lock):
    name = multiprocessing.current_process().name
    with log_lock:
        print(f"[BOOT] {name:<26} initializing order book ({boot_delay}s)...")
    time.sleep(boot_delay)

    # All 3 desks pause here until every desk is ready for the opening bell
    opening_bell.wait()
    now = datetime.now().strftime("%H:%M:%S.%f")[:-3]
    with log_lock:
        print(f"[OPEN - BARRIER]    {name:<26} started trading at {now}")


def trading_desk_without_barrier(boot_delay, log_lock):
    name = multiprocessing.current_process().name
    time.sleep(boot_delay)
    now = datetime.now().strftime("%H:%M:%S.%f")[:-3]
    with log_lock:
        print(f"[OPEN - NO BARRIER] {name:<26} started trading at {now}")


if __name__ == "__main__":
    opening_bell = Barrier(3)
    log_lock = Lock()

    processes = [
        Process(
            name="Desk-Karachi (Synced)",
            target=trading_desk_with_barrier,
            args=(0.5, opening_bell, log_lock),
        ),
        Process(
            name="Desk-Lahore (Synced)",
            target=trading_desk_with_barrier,
            args=(1.2, opening_bell, log_lock),
        ),
        Process(
            name="Desk-Islamabad (Synced)",
            target=trading_desk_with_barrier,
            args=(1.8, opening_bell, log_lock),
        ),
        Process(
            name="Desk-Peshawar (Unsynced)",
            target=trading_desk_without_barrier,
            args=(0.3, log_lock),
        ),
        Process(
            name="Desk-Quetta (Unsynced)",
            target=trading_desk_without_barrier,
            args=(1.1, log_lock),
        ),
    ]

    for p in processes:
        p.start()

    for p in processes:
        p.join()

    print("\nObservation: All 3 synced desks opened at the exact same timestamp,")
    print("whereas the unsynced desks opened at staggered times.")
