# Chapter 5 — Asynchronous Programming (`concurrent.futures` & `asyncio`)

Real-world implementations of all **5 Chapter 5** recipes from *Python Parallel Programming Cookbook — Second Edition*, fully modernized for Python 3.10–3.14 (`time.perf_counter()`, `async def`/`await`, `asyncio.create_task()`, `loop.create_future()`).

---

## 📌 Book Recipe Mapping & Real-World Scenarios

| Script | Book Reference | Real-World Scenario | Key Concepts |
| :--- | :--- | :--- | :--- |
| `01_concurrent_futures_invoice_pooling.py` | `concurrent_futures_pooling.py` | E-Commerce Invoice Tax & Compliance Audit Batch | Sequential vs. `ThreadPoolExecutor` vs. `ProcessPoolExecutor` |
| `02_asyncio_event_loop_server_scheduler.py` | `asyncio_event_loop.py` | Microservice Round-Robin Health-Check Scheduler | `asyncio.new_event_loop()`, `call_soon()`, `call_later()`, `stop()` |
| `03_asyncio_coroutine_order_fsm.py` | `asyncio_coroutine.py` | E-Commerce Order Fulfillment Finite State Machine (FSM) | Chained `async def` / `await` coroutines & state transitions |
| `04_asyncio_tasks_checkout_pipeline.py` | `asyncio_task_manipulation.py` | Interleaved Checkout Tasks (Loyalty, Installments, Promo Bundles) | `asyncio.create_task()` & `asyncio.wait()` on a single event loop |
| `05_asyncio_futures_payment_callbacks.py` | `asyncio_and_futures.py` | Async Payment Settlement & Security Signature Gateway | `loop.create_future()`, `set_result()`, `add_done_callback()` |

---

## 🔍 Verified Execution Outputs

### 1. `concurrent.futures` Pooling (`01_concurrent_futures_invoice_pooling.py`)
```text
=== Summary ===
Sequential   : 0.648s
ThreadPool   : 0.736s  (CPU-bound -> GIL limits speedup)
ProcessPool  : 0.524s  (Speedup: 1.24x via multi-core processes)
```

### 2. Asyncio Order Fulfillment FSM (`03_asyncio_coroutine_order_fsm.py`)
```text
[ORD-2026-771] State: ORDER_PLACED -> Routing to initial verification...
[ORD-2026-771] State: PAYMENT_VERIFICATION (trigger=STANDARD_CHECKOUT)
[ORD-2026-771] State: QUALITY_AUDIT (trigger=MANUAL_RISK_CHECK, attempt=1)
[ORD-2026-771] State: ORDER_DELIVERED (trigger=QA_PASSED) -> FSM Complete!

=== Complete FSM Transition Summary for ORD-2026-771 ===
OrderPlaced -> PaymentVerification(STANDARD_CHECKOUT) -> QualityAudit(MANUAL_RISK_CHECK) -> OrderDelivered(QA_PASSED)
```

### 3. `asyncio.Future` Done Callbacks (`05_asyncio_futures_payment_callbacks.py`)
```text
=== Dispatching Async Payment Futures (items=10, token_complexity=7) ===

  --> Future resolved: [Callback 1] Cart Total Settlement (10 items) -> Rs. 27,500
  --> Future resolved: [Callback 2] Payment Security Token (7!) -> SIG-5040

Both Futures resolved and callbacks fired in 1.22s.
```

---

## 🚀 How to Run

Uses Python 3 standard library only:
```bash
python 01_concurrent_futures_invoice_pooling.py
python 02_asyncio_event_loop_server_scheduler.py
python 03_asyncio_coroutine_order_fsm.py
python 04_asyncio_tasks_checkout_pipeline.py
python 05_asyncio_futures_payment_callbacks.py
# Or pass custom item count and security complexity:
python 05_asyncio_futures_payment_callbacks.py 15 8
```

---

## 💡 Key Takeaways
- **`concurrent.futures`** provides a clean, unified `Executor` API for swapping between thread pools (I/O-bound) and process pools (CPU-bound).
- **`asyncio`** achieves high concurrency inside a single thread using cooperative multitasking (`await`), avoiding thread context-switching overhead and mutex races.
- **`Future` Callbacks** trigger downstream handlers immediately when asynchronous operations resolve.
