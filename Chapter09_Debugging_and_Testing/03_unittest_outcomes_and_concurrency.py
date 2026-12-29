"""
Chapter 9 - Recipe 3: Test Outcomes (Pass / Expected Failure / Error) & Concurrency Tests
Book Reference: Chapter09/pdb/unittest_fail.py & Chapter09/nosetest.py

Real-World Scenario:
1. Demonstrates precision checks (`assertAlmostEqual` for repeating decimals)
   and `unittest` test outcomes (PASS, EXPECTED FAILURE, and optional
   `--demo-failures` flag reproducing the book's deliberate FAIL + ERROR run).
2. Includes a **multithreaded concurrency regression test** spawning 8 threads
   to reserve warehouse stock concurrently, asserting zero overselling!

Run:
    python 03_unittest_outcomes_and_concurrency.py -v
    python 03_unittest_outcomes_and_concurrency.py --demo-failures
"""

import sys
import threading
import unittest
from billing_service import (
    ThreadSafeInventory,
    split_invoice_per_item,
)


class OutcomesAndConcurrencyTest(unittest.TestCase):
    def test_pass_repeating_decimal_split(self):
        # 1000 / 3 = 333.333333...
        self.assertAlmostEqual(split_invoice_per_item(1000, 3), 333.3333333, places=6)

    @unittest.expectedFailure
    def test_known_bug_rounding_demonstration(self):
        """Models a known failing assertion without failing CI exit code."""
        self.assertEqual(split_invoice_per_item(10, 4), 3.0)

    def test_concurrent_inventory_reservations_thread_safe(self):
        """Spawn 8 threads each trying to reserve 10 units from 50 available units."""
        inventory = ThreadSafeInventory(initial_stock=50)
        successes = []
        lock = threading.Lock()

        def buyer_worker():
            ok = inventory.reserve(10)
            with lock:
                successes.append(ok)

        threads = [threading.Thread(target=buyer_worker) for _ in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(sum(successes), 5, "Exactly 5 of 8 buyers should succeed")
        self.assertEqual(inventory.stock, 0, "Remaining stock must never go negative")


class DeliberateFailureDemo(unittest.TestCase):
    """Reproduces Chapter09/pdb/unittest_fail.py (1 Pass, 1 Fail, 1 Error)."""

    def test_pass(self):
        self.assertTrue(True)

    def test_fail(self):
        self.assertFalse(True, "Deliberate assertion failure demo")

    def test_error(self):
        raise RuntimeError("Deliberate unhandled runtime error demo")


if __name__ == "__main__":
    if "--demo-failures" in sys.argv:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(DeliberateFailureDemo)
        unittest.TextTestRunner(verbosity=2).run(suite)
    else:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(OutcomesAndConcurrencyTest)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        sys.exit(0 if result.wasSuccessful() else 1)
