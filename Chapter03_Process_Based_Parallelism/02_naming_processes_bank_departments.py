"""
Chapter 3 - Recipe 2: Naming Processes
Book Reference: Chapter03/naming_processes.py

Real-World Scenario:
A commercial bank runs multiple concurrent backend verification jobs.
Assigning descriptive process names makes system logs, monitoring, and
debugging immediately clear compared to default auto-generated names (`Process-N`).
"""

import multiprocessing
import os
import time


def run_bank_job(task_description, duration):
    """Execute a banking department task and log its process name and OS PID."""
    proc_name = multiprocessing.current_process().name
    pid = os.getpid()
    print(f"[START] Process='{proc_name}' (PID={pid}) -> {task_description}")
    time.sleep(duration)
    print(f"[EXIT ] Process='{proc_name}' (PID={pid}) -> Finished: {task_description}")


if __name__ == "__main__":
    start_time = time.time()

    # Explicitly named processes for clear audit logs
    loan_process = multiprocessing.Process(
        name="LoanVerificationDept",
        target=run_bank_job,
        args=("Verifying home loan application for Hamza", 1.5),
    )

    fraud_process = multiprocessing.Process(
        name="FraudDetectionDept",
        target=run_bank_job,
        args=("Scanning international card transactions", 1.0),
    )

    # Process using Python's default auto-assigned name (e.g., Process-3)
    default_process = multiprocessing.Process(
        target=run_bank_job,
        args=("Generating routine ATM cash summary", 1.2),
    )

    loan_process.start()
    fraud_process.start()
    default_process.start()

    loan_process.join()
    fraud_process.join()
    default_process.join()

    print(f"\nAll banking department jobs completed in {round(time.time() - start_time, 2)} seconds.")
