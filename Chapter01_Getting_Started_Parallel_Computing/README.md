# Chapter 1 — Getting Started with Parallel Computing and Python

Real-world implementations of all **Chapter 1** recipes from *Python Parallel Programming Cookbook — Second Edition*, covering Python data structures, OOP/file I/O fundamentals, and the foundational **Serial vs. Multithreading vs. Multiprocessing** performance comparison demonstrating Python's Global Interpreter Lock (GIL).

---

## 📌 Book Recipe Mapping & Real-World Scenarios

| Script | Book Reference | Real-World Scenario | Key Concepts |
| :--- | :--- | :--- | :--- |
| `01_python_data_structures_inventory.py` | `lists.py`, `flow.py`, `dir.py` | PakExpress Warehouse Catalog & Order Flow Control | Lists, tuples, dictionaries, `if/elif/else`, `for`, `while` |
| `02_file_io_and_oop_accounts.py` | `classes.py`, `file.py` | Commercial Bank Account Hierarchy & Ledger I/O | Class vs. instance attributes, inheritance (`BankAccount` -> `SavingsAccount`), safe file read/write |
| `fraud_workload.py` | `do_something.py` | Monte Carlo Payment Fraud Risk-Scoring Engine | Shared CPU-bound simulation module imported by all benchmarks |
| `03_serial_risk_scoring.py` | `serial_test.py` | Single-Core Serial Risk Scoring (18M samples) | Sequential execution timing baseline |
| `04_multithreading_risk_scoring.py` | `multithreading_test.py` | 6-Thread CPU Risk Scoring (Fixes book's `target=...` bug!) | Demonstrates CPython GIL impact on CPU-bound threads |
| `05_multiprocessing_risk_scoring.py` | `multiprocessing_test.py` | 6-Process CPU Risk Scoring | Multi-core execution bypassing the GIL |
| `06_benchmark_serial_vs_threads_vs_processes.py` | `thread_and_processes.py` | Head-to-Head CPU-Bound & I/O-Bound Enterprise Benchmark | Proves Processes win CPU-bound work while Threads win I/O-bound work |

---

## 🔍 Verified Execution Benchmark (`06_benchmark_serial_vs_threads_vs_processes.py`)

```text
=== Workload A: CPU-Bound Risk Scoring (6 x 3,000,000 samples, CPUs=8) ===
  Serial          :  1.701s  (1.00x baseline)
  Multithreading  :  1.744s  (0.98x — limited by CPython GIL)
  Multiprocessing :  0.670s  (2.54x — true multi-core speedup)

=== Workload B: I/O-Bound Payment Gateway Checks (6 requests x 0.4s latency) ===
  Serial          :  2.403s  (1.00x baseline)
  Multithreading  :  0.402s  (5.98x — ideal for I/O-bound tasks)
  Multiprocessing :  0.558s  (4.31x — higher OS spawn overhead)
```

---

## 🚀 How to Run

Uses Python 3 standard library only:
```bash
python 01_python_data_structures_inventory.py
python 02_file_io_and_oop_accounts.py
python 03_serial_risk_scoring.py
python 04_multithreading_risk_scoring.py
python 05_multiprocessing_risk_scoring.py
python 06_benchmark_serial_vs_threads_vs_processes.py
```

---

## 💡 Key Takeaways
- **GIL Impact:** For pure-Python CPU-bound tasks, `threading` cannot exceed single-core speed (`0.98x`), whereas `multiprocessing` scales across cores (`2.54x`).
- **I/O Concurrency:** For I/O-bound tasks (network/API waits), `threading` releases the GIL while waiting and achieves near-ideal speedup (`5.98x` on 6 concurrent calls) with far less startup overhead than OS processes.
- **Book Bug Fixed:** The original `Chapter01/multithreading_test.py` wrote `Thread(target=do_something(size, out_list))` (invoking synchronously instead of passing `args=`). Here, `target=run_risk_simulation, args=(...)` properly dispatches work onto threads.
