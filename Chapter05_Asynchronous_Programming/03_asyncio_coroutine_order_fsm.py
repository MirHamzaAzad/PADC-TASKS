"""
Chapter 5 - Recipe 3: Handling Coroutines (Finite State Machine with `async`/`await`)
Book Reference: Chapter05/asyncio_coroutine.py

Real-World Scenario:
An E-Commerce Order Fulfillment Finite State Machine (FSM) built with modern
Python `async def` / `await` coroutines (replacing legacy `@asyncio.coroutine`
and `yield from` removed in Python 3.11+):
    OrderPlaced -> PaymentVerification -> WarehousePacking -> QualityAudit -> Delivered
Includes realistic retry transitions when quality checks or payment retries occur.
"""

import asyncio
import random

random.seed(42)


async def order_placed(order_id):
    print(f"[{order_id}] State: ORDER_PLACED -> Routing to initial verification...")
    await asyncio.sleep(0.25)
    fast_track = random.randint(0, 1)
    if fast_track == 1:
        trail = await warehouse_packing(order_id, "FAST_TRACK_PREPAID")
    else:
        trail = await payment_verification(order_id, "STANDARD_CHECKOUT")
    print(f"\n=== Complete FSM Transition Summary for {order_id} ===\nOrderPlaced -> {trail}")


async def payment_verification(order_id, reason):
    print(f"[{order_id}] State: PAYMENT_VERIFICATION (trigger={reason})")
    await asyncio.sleep(0.25)
    approved = random.randint(0, 1)
    if approved == 1:
        next_trail = await warehouse_packing(order_id, "PAYMENT_APPROVED")
    else:
        next_trail = await quality_audit(order_id, "MANUAL_RISK_CHECK")
    return f"PaymentVerification({reason}) -> {next_trail}"


async def warehouse_packing(order_id, reason):
    print(f"[{order_id}] State: WAREHOUSE_PACKING (trigger={reason})")
    await asyncio.sleep(0.25)
    next_trail = await quality_audit(order_id, "PARCEL_SEALED")
    return f"WarehousePacking({reason}) -> {next_trail}"


async def quality_audit(order_id, reason, attempt=1):
    print(f"[{order_id}] State: QUALITY_AUDIT (trigger={reason}, attempt={attempt})")
    await asyncio.sleep(0.25)
    passed = random.randint(0, 1) or attempt >= 2
    if passed:
        next_trail = await order_delivered(order_id, "QA_PASSED")
    else:
        next_trail = await warehouse_packing(order_id, "REPACK_REQUESTED")
    return f"QualityAudit({reason}) -> {next_trail}"


async def order_delivered(order_id, reason):
    print(f"[{order_id}] State: ORDER_DELIVERED (trigger={reason}) -> FSM Complete!")
    await asyncio.sleep(0.1)
    return f"OrderDelivered({reason})"


if __name__ == "__main__":
    print("=== E-Commerce Order Fulfillment Finite State Machine (Asyncio Coroutines) ===\n")
    asyncio.run(order_placed("ORD-2026-771"))
