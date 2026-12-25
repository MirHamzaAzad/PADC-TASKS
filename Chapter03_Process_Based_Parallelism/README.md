# Chapter 3 — Process-Based Parallelism (`multiprocessing`)

Real-world implementations of all **Chapter 3** recipes from *Python Parallel Programming Cookbook — Second Edition* using Python's built-in `multiprocessing` module to achieve true multi-core parallelism without Global Interpreter Lock (GIL) contention.

---

## 📌 Book Recipe Mapping & Real-World Scenarios

| Script | Book Reference | Real-World Scenario | Key Concepts |
| :--- | :--- | :--- | :--- |
| `01_spawning_processes_orders.py` + `order_worker.py` | `spawning_processes.py`, `spawning_processes_namespace.py`, `myFunc.py` | E-Commerce Order Fulfillment (Sequential vs Parallel) | `multiprocessing.Process`, external worker module namespace, speedup measurement |
| `02_naming_processes_bank_departments.py` | `naming_processes.py` | Commercial Bank Concurrent Department Jobs | Custom process names vs default names (`Process-N`), `current_process().name`, `os.getpid()` |
| `03a_background_daemon_monitoring.py` | `run_background_processes.py` | Payment Gateway with Background Telemetry Monitor (`daemon=True`) | Daemon processes terminate automatically when foreground jobs finish |
| `03b_background_non_daemon_monitoring.py` | `run_background_processes_no_daemons.py` | Payment Gateway with Critical Audit Ledger Backup (`daemon=False`) | Non-daemon processes run to completion before program exit |
| `04_killing_processes_timeout_report.py` | `killing_processes.py` | BI Analytics Query SLA Timeout Enforcer | `is_alive()`, `join(timeout=...)`, `terminate()`, `join()`, non-zero `exitcode` |
| `05_process_subclass_branch_sales.py` | `process_in_subclass.py` | 5-City Retail Chain End-of-Day Branch Audits | Subclassing `multiprocessing.Process` and overriding `run()` |
| `06_queue_producer_consumer_restaurant.py` | `communicating_with_queue.py` | Restaurant Order Counter & Kitchen Chef Pipeline | Producer-Consumer IPC with `multiprocessing.Queue` and graceful `None` sentinel |
| `07_pipe_pipeline_invoice_etl.py` | `communicating_with_pipe.py` | 3-Stage Billing ETL Pipeline (Extract -> Tax/Discount -> Ledger) | Point-to-point IPC with chained `multiprocessing.Pipe` channels & `EOFError` termination |
| `08_barrier_sync_stock_market_opening.py` | `processes_barrier.py` | Stock Exchange Opening Bell Synchronization | `multiprocessing.Barrier` + `Lock` vs unsynchronized staggered starts |
| `09_process_pool_payroll_tax_calculator.py` | `process_pool.py` | Corporate Monthly Payroll & Tax Bracket Engine | `multiprocessing.Pool(processes=4)` with `pool.map()` vs serial execution |

---

## 🔍 Selected Execution Outputs

### 1. Order Spawning: Sequential vs Parallel (`01_spawning_processes_orders.py`)
```text
=== Mode 1: Spawning Processes Sequentially (join inside loop) ===
[PID 27868] Started Order #101 | Customer: Ali    | Item: Wireless Mouse     | Amount: Rs. 3,500
[PID 27868] Completed Order #101 | Customer: Ali    | Status: Dispatched
...
--- Sequential process execution time: 5.92 seconds ---

=== Mode 2: Spawning Processes in Parallel (join after starting all) ===
...
--- Parallel process execution time: 1.84 seconds ---

Summary: Sequential = 5.92s | Parallel = 1.84s
Speedup achieved: 3.22x
```

### 2. Daemon vs Non-Daemon Comparison (`03a` vs `03b`)
- **With `daemon=True` (`03a_background_daemon_monitoring.py`):**
  ```text
  === Daemon Background Process Demo (daemon=True) ===
  Starting BackgroundTelemetryMonitor
    [Telemetry] Heartbeat #1 - CPU & Memory OK
  Starting ForegroundCheckoutBatch
    [Checkout]  Processing customer payment #1
    [Telemetry] Heartbeat #2 - CPU & Memory OK
    [Checkout]  Processing customer payment #2
    [Telemetry] Heartbeat #3 - CPU & Memory OK
    [Checkout]  Processing customer payment #3
    [Telemetry] Heartbeat #4 - CPU & Memory OK
  Exiting ForegroundCheckoutBatch (checkout batch complete)
  Main process exiting -> daemon telemetry monitor will stop automatically.
  ```
- **With `daemon=False` (`03b_background_non_daemon_monitoring.py`):**
  ```text
  Exiting ForegroundCheckoutBatch (checkout batch complete)
  Main: Checkout done, waiting for non-daemon AuditLedgerBackup to finish...
    [AuditBackup] Flushing ledger batch #4/5 to disk
    [AuditBackup] Flushing ledger batch #5/5 to disk
  Exiting AuditLedgerBackup (all 5 ledger batches safely saved!)
  Main: All critical processes finished cleanly.
  ```

### 3. Stock Market Barrier Synchronization (`08_barrier_sync_stock_market_opening.py`)
```text
[OPEN - NO BARRIER] Desk-Peshawar (Unsynced)   started trading at 01:55:14.801
[OPEN - NO BARRIER] Desk-Quetta (Unsynced)     started trading at 01:55:15.612
[BOOT] Desk-Karachi (Synced)      initializing order book (0.5s)...
[OPEN - BARRIER]    Desk-Karachi (Synced)      started trading at 01:55:16.292
[BOOT] Desk-Lahore (Synced)       initializing order book (1.2s)...
[OPEN - BARRIER]    Desk-Lahore (Synced)       started trading at 01:55:16.292
[BOOT] Desk-Islamabad (Synced)    initializing order book (1.8s)...
[OPEN - BARRIER]    Desk-Islamabad (Synced)    started trading at 01:55:16.304
```

### 4. Process Pool Payroll Engine (`09_process_pool_payroll_tax_calculator.py`)
```text
Total Net Disbursement : Rs. 1,525,350.00
Serial Execution Time  : 3.011s
Pool (4 workers) Time  : 1.987s
Results Identical      : True
```

---

## 🚀 How to Run

No third-party dependencies are required (uses Python 3 standard library only):

```bash
python 01_spawning_processes_orders.py
python 02_naming_processes_bank_departments.py
python 03a_background_daemon_monitoring.py
python 03b_background_non_daemon_monitoring.py
python 04_killing_processes_timeout_report.py
python 05_process_subclass_branch_sales.py
python 06_queue_producer_consumer_restaurant.py
python 07_pipe_pipeline_invoice_etl.py
python 08_barrier_sync_stock_market_opening.py
python 09_process_pool_payroll_tax_calculator.py
```

---

## 💡 Key Takeaways
- **True Multi-Core Execution:** Each `multiprocessing.Process` gets its own OS PID and Python interpreter instance, bypassing the GIL for CPU-bound work.
- **IPC Choices:** Use `Queue` for multi-producer/multi-consumer workflows and `Pipe` for lightweight two-endpoint data pipelines.
- **Windows Safety:** Always guard process creation with `if __name__ == "__main__":` and keep worker functions picklable at top level.
