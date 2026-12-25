"""
Chapter 3 - Recipe 3B: Running a Process WITHOUT Daemon Mode (daemon=False)
Book Reference: Chapter03/run_background_processes_no_daemons.py

Real-World Scenario:
Compare this directly with `03a_background_daemon_monitoring.py`.
Here, the secondary job is `AuditLedgerBackup` with `daemon=False`.
Because saving financial audit records is mission-critical, the program MUST NOT
terminate early — Python waits for ALL non-daemon processes to finish cleanly.
"""

import multiprocessing
import time


def service_worker():
    name = multiprocessing.current_process().name
    print(f"Starting {name}", flush=True)

    if name == "AuditLedgerBackup":
        for batch in range(1, 6):
            print(f"  [AuditBackup] Flushing ledger batch #{batch}/5 to disk", flush=True)
            time.sleep(0.45)
        print(f"Exiting {name} (all 5 ledger batches safely saved!)", flush=True)
    else:
        for order_no in range(1, 4):
            print(f"  [Checkout]    Processing customer payment #{order_no}", flush=True)
            time.sleep(0.3)
        print(f"Exiting {name} (checkout batch complete)", flush=True)


if __name__ == "__main__":
    print("=== Non-Daemon Process Demo (daemon=False) ===", flush=True)
    audit_backup = multiprocessing.Process(
        name="AuditLedgerBackup",
        target=service_worker,
    )
    audit_backup.daemon = False

    foreground_checkout = multiprocessing.Process(
        name="ForegroundCheckoutBatch",
        target=service_worker,
    )
    foreground_checkout.daemon = False

    audit_backup.start()
    foreground_checkout.start()

    foreground_checkout.join()
    print("Main: Checkout done, waiting for non-daemon AuditLedgerBackup to finish...", flush=True)
    audit_backup.join()
    print("Main: All critical processes finished cleanly.", flush=True)
