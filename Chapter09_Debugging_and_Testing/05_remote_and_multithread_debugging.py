"""
Chapter 9 - Debugging Recipe 5: Debugging Multithreaded Apps (`rpdb` & Thread Inspection)
Book Reference: Chapter09/rpdb_code_example.py & Chapter09/winpdb_reborn_code_example.py

Real-World Scenario:
Standard `pdb` struggles with background threads or remote headless services.
This script runs 4 concurrent Payment Verification Threads logging thread name,
native thread ID, and OS PID (for Winpdb / IDE multi-thread inspection), and
supports activating `rpdb` remote socket debugging on port `4444` via `--rpdb`
(connect with `telnet 127.0.0.1 4444` or `nc 127.0.0.1 4444`).

Run:
    python 05_remote_and_multithread_debugging.py
    python 05_remote_and_multithread_debugging.py --rpdb   # Requires `pip install rpdb`
"""

import os
import sys
import threading
import time
from threading import Thread


class PaymentVerificationThread(Thread):
    def __init__(self, worker_name, tx_id, duration):
        super().__init__(name=worker_name)
        self.tx_id = tx_id
        self.duration = duration

    def run(self):
        tid = threading.get_ident()
        print(
            f"---> [{self.name:<16}] Verifying {self.tx_id} | "
            f"PID={os.getpid()} | TID={tid}"
        )
        time.sleep(self.duration)
        print(f"<--- [{self.name:<16}] Completed {self.tx_id} ({self.duration}s)")


def main():
    if "--rpdb" in sys.argv:
        try:
            import rpdb

            print("[rpdb] Waiting for remote debugger connection on 127.0.0.1:4444 ...")
            rpdb.Rpdb(port=4444).set_trace()
        except ImportError:
            print("[rpdb] Package 'rpdb' not installed. Install with: pip install rpdb")
            return

    start_time = time.perf_counter()
    workers = [
        PaymentVerificationThread("Verifier-Ali",   "TXN-801", 0.5),
        PaymentVerificationThread("Verifier-Sara",  "TXN-802", 0.8),
        PaymentVerificationThread("Verifier-Hamza", "TXN-803", 0.6),
        PaymentVerificationThread("Verifier-Hina",  "TXN-804", 0.4),
    ]

    for w in workers:
        w.start()
    for w in workers:
        w.join()

    elapsed = round(time.perf_counter() - start_time, 2)
    print(f"\nAll 4 payment verification threads finished in {elapsed} seconds.")


if __name__ == "__main__":
    main()
