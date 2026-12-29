# Chapter 9 — Debugging and Testing Parallel Python Applications

Real-world implementations of all **Chapter 9** testing and debugging recipes from *Python Parallel Programming Cookbook — Second Edition*, modernized for Python 3.12–3.14 (`unittest` modern assertions, `pytest`-compatible suites replacing unmaintained `nose`, multithreaded concurrency regression tests, `pdb`, post-mortem debugging, and `rpdb` remote socket debugging).

---

## 📂 Structure & Book Recipe Mapping

```text
Chapter09_Debugging_and_Testing/
├── billing_service.py                        # Shared E-Commerce Billing & ThreadSafeInventory module under test
├── 01_unittest_smoke_and_truth.py            # Book: simplicisticTest.py & unittest_truth.py
├── 02_unittest_exceptions.py                 # Book: unittest_exception.py
├── 03_unittest_outcomes_and_concurrency.py   # Book: pdb/unittest_fail.py + multithreaded lock regression test
├── 04_pytest_billing_suite.py                # Book: nosetest.py, testset.py, testset1.py (pytest + standalone)
├── 05_remote_and_multithread_debugging.py    # Book: rpdb_code_example.py & winpdb_reborn_code_example.py
└── pdb_debugging/
    ├── 01_order_processor_target.py          # Book: pdb/pdb_test.py
    ├── 02_inline_pdb_breakpoint.py           # Book: pdb/inside_code_to_debug_pdb.py
    ├── 03_interpreter_pdb_run.py             # Book: pdb/using_python_interpreter_pdb.py
    └── 04_postmortem_debugging.py            # Book: pdb/postmortem.py
```

---

## 🔍 Verified Execution Outputs

### 1. Unit Testing & Concurrency Regression (`01`–`04`)
```text
# 01_unittest_smoke_and_truth.py
Ran 5 tests in 0.000s — OK

# 02_unittest_exceptions.py
Ran 4 tests in 0.000s — OK

# 03_unittest_outcomes_and_concurrency.py
test_concurrent_inventory_reservations_thread_safe ... ok
test_known_bug_rounding_demonstration              ... expected failure
test_pass_repeating_decimal_split                  ... ok
Ran 3 tests in 0.004s — OK (expected failures=1)

# 04_pytest_billing_suite.py
All 6 tests PASSED!
```

### 2. Post-Mortem Crash Inspection (`pdb_debugging/04_postmortem_debugging.py`)
```text
=== Post-Mortem Crash Inspection ===
Exception Caught : ZeroDivisionError: division by zero
Failing Function : compute_unit_prices (line 24)
Captured Locals  : order_id='ORD-102', total_pkr=4500, qty=0
```

### 3. Multithreaded Worker Inspection (`05_remote_and_multithread_debugging.py`)
```text
---> [Verifier-Ali    ] Verifying TXN-801 | PID=12680 | TID=20840
---> [Verifier-Sara   ] Verifying TXN-802 | PID=12680 | TID=12384
---> [Verifier-Hamza  ] Verifying TXN-803 | PID=12680 | TID=26948
---> [Verifier-Hina   ] Verifying TXN-804 | PID=12680 | TID=13920
...
All 4 payment verification threads finished in 0.8 seconds.
```

---

## 🚀 How to Run

### Automated Testing Suites (Standard Library — Zero External Installs)
```bash
python 01_unittest_smoke_and_truth.py
python 02_unittest_exceptions.py
python 03_unittest_outcomes_and_concurrency.py
# Optional: see deliberate PASS + FAIL + ERROR report matching book's unittest_fail.py
python 03_unittest_outcomes_and_concurrency.py --demo-failures
python 04_pytest_billing_suite.py
```

### Interactive & Post-Mortem Debugging (`pdb` & `rpdb`)
```bash
# 1. Step through a script from line 1 with pdb
python -m pdb pdb_debugging/01_order_processor_target.py

# 2. Run inline `pdb.set_trace()` interactively (preview mode without --interactive)
python pdb_debugging/02_inline_pdb_breakpoint.py --interactive

# 3. Launch programmatic `pdb.run(...)`
python pdb_debugging/03_interpreter_pdb_run.py --interactive

# 4. Enter post-mortem debugger after ZeroDivisionError
python pdb_debugging/04_postmortem_debugging.py --interactive

# 5. Multithreaded inspection (or remote debugging via `pip install rpdb` + `telnet 127.0.0.1 4444`)
python 05_remote_and_multithread_debugging.py
python 05_remote_and_multithread_debugging.py --rpdb
```

---

## 💡 Key Takeaways
- **Modern `unittest`:** Replaced Python 3.12-removed `failUnless`/`failIf` with `assertTrue`/`assertFalse`, and replaced legacy `nose` with a `pytest`-compatible & standalone suite.
- **Concurrency Testing:** Always stress-test shared mutable structures (like `ThreadSafeInventory`) under concurrent worker threads to catch race conditions early.
- **Post-Mortem & Remote Debugging:** `pdb.post_mortem(tb)` inspects crashed production stack frames without rerunning, while `rpdb` exposes a TCP socket debugger for headless/background processes.
