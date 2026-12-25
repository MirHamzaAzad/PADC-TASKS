"""
Chapter 3 - Recipe 5: Using Processes in a Subclass
Book Reference: Chapter03/process_in_subclass.py

Real-World Scenario:
A national retail chain subclasses `multiprocessing.Process` to encapsulate
each regional branch's end-of-day sales audit logic cleanly inside an object-
oriented `BranchAuditProcess` class overriding `run()`.
"""

import multiprocessing
import os
import time


class BranchAuditProcess(multiprocessing.Process):
    """Custom Process subclass representing a regional branch's daily audit."""

    def __init__(self, branch_city, transactions):
        super().__init__(name=f"Audit-{branch_city}")
        self.branch_city = branch_city
        self.transactions = transactions

    def run(self):
        pid = os.getpid()
        print(f"[{self.name:<16}] (PID {pid}) Auditing {len(self.transactions)} transactions...")
        time.sleep(0.5)
        total_revenue = sum(self.transactions)
        avg_ticket = total_revenue / len(self.transactions)
        print(
            f"[{self.name:<16}] (PID {pid}) Total Revenue: Rs. {total_revenue:>9,} | "
            f"Avg Sale: Rs. {avg_ticket:>7,.2f}"
        )


if __name__ == "__main__":
    start_time = time.time()

    branch_data = {
        "Karachi":   [12500, 8400, 22000, 15600, 9100],
        "Lahore":    [18200, 14300, 7500, 19800],
        "Islamabad": [25000, 11000, 16400],
        "Peshawar":  [6800, 9200, 11500, 8700],
        "Quetta":    [7400, 6300, 10900],
    }

    processes = [
        BranchAuditProcess(city, sales)
        for city, sales in branch_data.items()
    ]

    for proc in processes:
        proc.start()

    for proc in processes:
        proc.join()

    print(f"\nAll 5 regional branch audits completed in {round(time.time() - start_time, 2)} seconds.")
