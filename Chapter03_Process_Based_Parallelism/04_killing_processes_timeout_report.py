"""
Chapter 3 - Recipe 4: Killing / Terminating a Process
Book Reference: Chapter03/killing_processes.py

Real-World Scenario:
A Business Intelligence (BI) server enforces a strict 2-second SLA timeout for
ad-hoc analytics queries. When an unoptimized 10-second report query runs too
long, the supervisor checks `is_alive()`, terminates the runaway process using
`terminate()`, reaps it with `join()`, and inspects its non-zero `exitcode`.
"""

import multiprocessing
import time


def generate_heavy_analytics_report():
    """Simulate a slow, runaway database report query taking ~8 seconds."""
    print("[ReportWorker] Starting heavy yearly sales aggregation...", flush=True)
    for step in range(1, 9):
        print(f"[ReportWorker] Scanning partition {step}/8...", flush=True)
        time.sleep(1)
    print("[ReportWorker] Report finished successfully.", flush=True)


if __name__ == "__main__":
    SLA_TIMEOUT_SECONDS = 2.5

    report_proc = multiprocessing.Process(
        name="HeavyAnalyticsReport",
        target=generate_heavy_analytics_report,
    )

    print("Before execution :", report_proc, "| Alive:", report_proc.is_alive(), flush=True)

    report_proc.start()
    print("Process started  :", report_proc, "| Alive:", report_proc.is_alive(), flush=True)

    # Allow the worker to run up to the SLA timeout
    report_proc.join(timeout=SLA_TIMEOUT_SECONDS)

    if report_proc.is_alive():
        print(f"\n[Supervisor] SLA timeout ({SLA_TIMEOUT_SECONDS}s) exceeded! Terminating worker...", flush=True)
        report_proc.terminate()
        print("After terminate():", report_proc, "| Alive:", report_proc.is_alive(), flush=True)

        # Always join() after terminate() to update exit status and free OS resources
        report_proc.join()
        print("After join()     :", report_proc, "| Alive:", report_proc.is_alive(), flush=True)
        print("Process exit code:", report_proc.exitcode, "(non-zero indicates forced termination)", flush=True)
    else:
        print("Report completed within SLA. Exit code:", report_proc.exitcode, flush=True)
