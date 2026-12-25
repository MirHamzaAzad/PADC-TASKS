"""
Chapter 3 - Recipe 9: Using a Process Pool (`multiprocessing.Pool`)
Book Reference: Chapter03/process_pool.py

Real-World Scenario:
An HR & Payroll system must calculate monthly tax brackets, provident fund
deductions, and net take-home salaries for a batch of company employees.
Using `multiprocessing.Pool(processes=4)` and `pool.map()`, the CPU-intensive
payroll calculations are distributed across 4 worker processes in parallel.
"""

import multiprocessing
import os
import time


def compute_employee_payroll(employee):
    """Calculate progressive income tax, provident fund, and net salary."""
    emp_id, name, gross_salary = employee

    # Simulate CPU work (e.g., multi-tier compliance & overtime calculations)
    checksum = 0
    for i in range(900_000):
        checksum += (i * i) % 97

    # Progressive monthly tax slabs (PKR)
    if gross_salary <= 50_000:
        tax_rate = 0.00
    elif gross_salary <= 100_000:
        tax_rate = 0.05
    elif gross_salary <= 200_000:
        tax_rate = 0.12
    else:
        tax_rate = 0.20

    tax = round(gross_salary * tax_rate, 2)
    provident_fund = round(gross_salary * 0.08, 2)
    net_salary = round(gross_salary - tax - provident_fund, 2)

    return {
        "emp_id": emp_id,
        "name": name,
        "gross": gross_salary,
        "tax": tax,
        "pf": provident_fund,
        "net": net_salary,
        "worker_pid": os.getpid(),
    }


if __name__ == "__main__":
    employees = [
        ("EMP-01", "Ali",     145_000),
        ("EMP-02", "Sara",    220_000),
        ("EMP-03", "Hamza",   185_000),
        ("EMP-04", "Ayesha",   95_000),
        ("EMP-05", "Bilal",    48_000),
        ("EMP-06", "Zainab",  260_000),
        ("EMP-07", "Usman",   130_000),
        ("EMP-08", "Fatima",  175_000),
        ("EMP-09", "Omar",     82_000),
        ("EMP-10", "Hina",    310_000),
        ("EMP-11", "Tariq",   115_000),
        ("EMP-12", "Nadia",   198_000),
    ]

    # 1. Serial baseline
    t0 = time.time()
    serial_results = [compute_employee_payroll(emp) for emp in employees]
    serial_time = round(time.time() - t0, 3)

    # 2. Parallel Process Pool (4 worker processes)
    t1 = time.time()
    with multiprocessing.Pool(processes=4) as pool:
        pool_results = pool.map(compute_employee_payroll, employees)
    pool_time = round(time.time() - t1, 3)

    print("=== Corporate Monthly Payroll Output (via multiprocessing.Pool) ===")
    print(f"{'ID':<7} {'Name':<8} {'Gross (Rs.)':>12} {'Tax':>10} {'PF (8%)':>10} {'Net Pay':>12} {'Worker PID':>11}")
    print("-" * 76)
    for rec in pool_results:
        print(
            f"{rec['emp_id']:<7} {rec['name']:<8} {rec['gross']:>12,.2f} "
            f"{rec['tax']:>10,.2f} {rec['pf']:>10,.2f} {rec['net']:>12,.2f} {rec['worker_pid']:>11}"
        )

    total_net = sum(r["net"] for r in pool_results)
    print("-" * 76)
    print(f"Total Net Disbursement : Rs. {total_net:,.2f}")
    print(f"Serial Execution Time  : {serial_time}s")
    print(f"Pool (4 workers) Time  : {pool_time}s")
    print(f"Results Identical      : {[r['net'] for r in serial_results] == [r['net'] for r in pool_results]}")
