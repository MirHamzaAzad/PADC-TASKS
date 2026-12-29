"""
Chapter 5 - Recipe 5: Dealing with `asyncio.Future` & Done Callbacks
Book Reference: Chapter05/asyncio_and_futures.py

Real-World Scenario:
An async payment gateway dispatches two non-blocking verification coroutines
backed by explicit `asyncio.Future` objects:
1. `aggregate_cart_total(future, item_count)`: Sums an order's line-item total.
2. `compute_security_signature(future, complexity)`: Computes a factorial-based
   verification token.
Each `Future` registers a `done_callback` (`on_gateway_result`) that fires the
instant `future.set_result(...)` completes.

Run with default args or custom args:
    python 05_asyncio_futures_payment_callbacks.py
    python 05_asyncio_futures_payment_callbacks.py 15 8
"""

import asyncio
import sys
import time


async def aggregate_cart_total(future, item_count):
    total_pkr = 0
    for i in range(1, item_count + 1):
        total_pkr += i * 500
    await asyncio.sleep(0.8)
    future.set_result(
        f"[Callback 1] Cart Total Settlement ({item_count} items) -> Rs. {total_pkr:,}"
    )


async def compute_security_signature(future, complexity):
    token = 1
    for i in range(2, complexity + 1):
        token *= i
    await asyncio.sleep(1.2)
    future.set_result(
        f"[Callback 2] Payment Security Token ({complexity}!) -> SIG-{token}"
    )


def on_gateway_result(future):
    print(f"  --> Future resolved: {future.result()}")


async def main(item_count, complexity):
    t0 = time.perf_counter()
    loop = asyncio.get_running_loop()

    future_cart = loop.create_future()
    future_sig = loop.create_future()

    future_cart.add_done_callback(on_gateway_result)
    future_sig.add_done_callback(on_gateway_result)

    print(
        f"=== Dispatching Async Payment Futures (items={item_count}, token_complexity={complexity}) ===\n"
    )
    tasks = [
        asyncio.create_task(aggregate_cart_total(future_cart, item_count)),
        asyncio.create_task(compute_security_signature(future_sig, complexity)),
    ]
    await asyncio.wait(tasks)

    print(f"\nBoth Futures resolved and callbacks fired in {round(time.perf_counter() - t0, 2)}s.")


if __name__ == "__main__":
    arg_items = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    arg_complexity = int(sys.argv[2]) if len(sys.argv) > 2 else 7
    asyncio.run(main(arg_items, arg_complexity))
