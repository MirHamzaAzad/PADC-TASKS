"""
Chapter 5 - Recipe 4: Manipulating Tasks Concurrently with `asyncio.create_task`
Book Reference: Chapter05/asyncio_task_manipulation.py

Real-World Scenario:
During checkout, an e-commerce backend runs 3 independent asynchronous tasks
concurrently on a single event loop (yielding at `await asyncio.sleep(...)` to
simulate non-blocking remote API / database steps):
1. `compute_loyalty_tier_bonus`: Progressive reward multiplier computation
2. `build_installment_schedule`: Monthly installment progression sequence
3. `evaluate_bundle_combinations`: Promotional combo count calculation C(n, k)
"""

import asyncio
import time


async def compute_loyalty_tier_bonus(tiers):
    multiplier = 1
    for step in range(2, tiers + 1):
        print(f"[Task 1 - LoyaltyBonus  ] Evaluating tier {step}/{tiers}...")
        await asyncio.sleep(0.2)
        multiplier *= step
    print(f"[Task 1 - LoyaltyBonus  ] DONE -> Tier Score ({tiers}!) = {multiplier:,}")
    return multiplier


async def build_installment_schedule(months):
    a, b = 0, 1
    for m in range(1, months + 1):
        print(f"[Task 2 - Installments  ] Computing plan weight for month {m}/{months}...")
        await asyncio.sleep(0.2)
        a, b = b, a + b
    print(f"[Task 2 - Installments  ] DONE -> {months}-month progressive index = {a}")
    return a


async def evaluate_bundle_combinations(catalog_items, bundle_size):
    combos = 1.0
    for i in range(1, bundle_size + 1):
        combos = combos * (catalog_items - i + 1) / i
        print(f"[Task 3 - PromoBundles  ] Evaluating combo size {i}/{bundle_size}...")
        await asyncio.sleep(0.2)
    combos = int(round(combos))
    print(f"[Task 3 - PromoBundles  ] DONE -> C({catalog_items}, {bundle_size}) = {combos:,} valid promo bundles")
    return combos


async def main():
    t0 = time.perf_counter()
    print("=== Running 3 Async Checkout Tasks Concurrently via asyncio.create_task ===\n")

    tasks = [
        asyncio.create_task(compute_loyalty_tier_bonus(6)),
        asyncio.create_task(build_installment_schedule(6)),
        asyncio.create_task(evaluate_bundle_combinations(12, 6)),
    ]

    done, _ = await asyncio.wait(tasks)
    elapsed = round(time.perf_counter() - t0, 2)
    print(f"\nAll {len(done)} concurrent tasks finished in {elapsed}s (serial would take ~3.4s).")


if __name__ == "__main__":
    asyncio.run(main())
