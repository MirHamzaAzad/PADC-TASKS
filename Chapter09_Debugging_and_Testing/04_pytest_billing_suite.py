"""
Chapter 9 - Recipe 4: Function & Class Test Suite (`pytest` / Modern Successor to `nose`)
Book Reference: Chapter09/nosetest.py, Chapter09/testset.py, Chapter09/testset1.py

Real-World Scenario:
The book originally used `nose` (now unmaintained on Python 3.12+). This module
implements the exact same clean function-based and class-based test patterns
for PakExpress billing — compatible with `pytest` AND directly executable with
standard `python 04_pytest_billing_suite.py` (no external install required).

Run:
    python 04_pytest_billing_suite.py
    # Or, if pytest is installed:
    pytest -v 04_pytest_billing_suite.py
"""

import math
from billing_service import (
    calculate_order_total,
    split_invoice_per_item,
)


def test_order_total_integer_amount():
    assert calculate_order_total(1000, tax_rate=0.17) == 1170.0


def test_order_total_zero_tax():
    assert calculate_order_total(2500, tax_rate=0.0) == 2500.0


def test_order_total_float_with_vip_coupon():
    # 5000 -> 20% off = 4000 -> +10% tax = 4400.0
    assert calculate_order_total(5000.0, tax_rate=0.10, coupon_code="VIP20") == 4400.0


def test_order_total_rejects_string_input():
    try:
        calculate_order_total("invalid")
        assert False, "Expected TypeError"
    except TypeError:
        assert True


class TestInvoiceSplittingSuite:
    """Class-based suite mirroring Chapter09/testset.py (non-test methods are ignored)."""

    def test_even_invoice_split(self):
        assert split_invoice_per_item(2000, 10) == 200.0

    def test_repeating_decimal_split(self):
        assert math.isclose(split_invoice_per_item(1, 3), 0.33333333, rel_tol=1e-7)

    def ignored_helper_method(self):
        """Not prefixed with `test_`, so test runners ignore it (mirrors book's `ignored()`)."""
        return "helper-not-executed-as-test"


def _run_standalone():
    """Built-in lightweight runner so this file works even without `pytest` installed."""
    tests = [
        ("test_order_total_integer_amount", test_order_total_integer_amount),
        ("test_order_total_zero_tax", test_order_total_zero_tax),
        ("test_order_total_float_with_vip_coupon", test_order_total_float_with_vip_coupon),
        ("test_order_total_rejects_string_input", test_order_total_rejects_string_input),
    ]
    suite_instance = TestInvoiceSplittingSuite()
    for attr in dir(suite_instance):
        if attr.startswith("test_"):
            tests.append((f"TestInvoiceSplittingSuite.{attr}", getattr(suite_instance, attr)))

    print(f"=== Running {len(tests)} Billing Suite Tests ===")
    for name, fn in tests:
        fn()
        print(f"  [PASS] {name}")
    print(f"\nAll {len(tests)} tests PASSED!")


if __name__ == "__main__":
    _run_standalone()
