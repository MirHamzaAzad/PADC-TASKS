"""
Chapter 9 - Recipe 1: Unit Testing Smoke Checks & Truth Assertions
Book Reference: Chapter09/simplicisticTest.py & Chapter09/unittest_truth.py

Real-World Scenario:
Verifies core e-commerce business rules (free shipping eligibility, coupon
calculation, and baseline smoke check) using modern Python 3 `unittest.TestCase`
assertions (`assertTrue`, `assertFalse`, `assertEqual` — replacing deprecated
`failUnless` / `failIf` removed in Python 3.12).

Run:
    python 01_unittest_smoke_and_truth.py -v
"""

import unittest
from billing_service import (
    calculate_order_total,
    qualifies_for_free_shipping,
)


class BillingTruthAndSmokeTest(unittest.TestCase):
    """Smoke tests and boolean truth assertions for PakExpress checkout rules."""

    def test_smoke_billing_module_loaded(self):
        self.assertTrue(callable(calculate_order_total))

    def test_free_shipping_above_threshold(self):
        self.assertTrue(qualifies_for_free_shipping(7_500.0))

    def test_free_shipping_at_exact_threshold(self):
        self.assertTrue(qualifies_for_free_shipping(5_000.0))

    def test_free_shipping_below_threshold(self):
        self.assertFalse(qualifies_for_free_shipping(3_200.0))

    def test_order_total_with_gst_and_coupon(self):
        # 10,000 -> 10% off = 9,000 -> +17% GST = 10,530.00
        total = calculate_order_total(10_000, tax_rate=0.17, coupon_code="WELCOME10")
        self.assertEqual(total, 10_530.00)


if __name__ == "__main__":
    unittest.main(verbosity=2)
