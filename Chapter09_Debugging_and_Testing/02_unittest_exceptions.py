"""
Chapter 9 - Recipe 2: Testing Expected Exceptions with `unittest`
Book Reference: Chapter09/unittest_exception.py

Real-World Scenario:
Ensures the PakExpress billing service rejects invalid business inputs
(negative subtotals, unknown promo coupons, non-numeric amounts, and zero-item
invoice splits) by testing both manual `try/except` trapping and `assertRaises`.

Run:
    python 02_unittest_exceptions.py -v
"""

import unittest
from billing_service import (
    calculate_order_total,
    split_invoice_per_item,
)


class BillingExceptionTest(unittest.TestCase):
    """Exception-handling unit tests matching Chapter 9's exception recipes."""

    def test_trap_negative_subtotal_locally(self):
        try:
            calculate_order_total(-500)
        except ValueError:
            pass
        else:
            self.fail("Expected ValueError for negative order subtotal")

    def test_assert_raises_invalid_coupon(self):
        self.assertRaises(ValueError, calculate_order_total, 2000, 0.17, "EXPIRED99")

    def test_assert_raises_context_manager_zero_split(self):
        with self.assertRaises(ZeroDivisionError):
            split_invoice_per_item(12_000, 0)

    def test_assert_raises_non_numeric_subtotal(self):
        with self.assertRaises(TypeError):
            calculate_order_total("ten thousand")


if __name__ == "__main__":
    unittest.main(verbosity=2)
