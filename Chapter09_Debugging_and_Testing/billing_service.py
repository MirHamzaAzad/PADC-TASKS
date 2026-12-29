"""
Chapter 9 - Domain Module Under Test: E-Commerce Billing & Thread-Safe Inventory
Shared real-world business logic tested and debugged across Chapter 9 scripts.
"""

import threading

FREE_SHIPPING_THRESHOLD_PKR = 5_000.0
VALID_COUPONS = {
    "WELCOME10": 0.10,
    "VIP20": 0.20,
}


def calculate_order_total(subtotal, tax_rate=0.17, coupon_code=None):
    """Calculate final order total with optional coupon discount and GST."""
    if not isinstance(subtotal, (int, float)) or isinstance(subtotal, bool):
        raise TypeError("Subtotal must be an int or float")
    if subtotal < 0:
        raise ValueError(f"Subtotal cannot be negative: {subtotal}")
    if not (0.0 <= tax_rate <= 1.0):
        raise ValueError(f"Tax rate must be between 0 and 1: {tax_rate}")

    discount_rate = 0.0
    if coupon_code is not None:
        code = coupon_code.strip().upper()
        if code not in VALID_COUPONS:
            raise ValueError(f"Invalid coupon code: {coupon_code}")
        discount_rate = VALID_COUPONS[code]

    discounted = subtotal * (1.0 - discount_rate)
    return round(discounted * (1.0 + tax_rate), 2)


def qualifies_for_free_shipping(order_total):
    """Return True if an order meets the free express shipping threshold."""
    return order_total >= FREE_SHIPPING_THRESHOLD_PKR


def split_invoice_per_item(total_amount, item_count):
    """Divide total invoice amount equally across `item_count` items."""
    if item_count == 0:
        raise ZeroDivisionError("Cannot split invoice across 0 items")
    if item_count < 0:
        raise ValueError("Item count must be positive")
    return total_amount / item_count


class ThreadSafeInventory:
    """Thread-safe warehouse stock tracker protected by a mutex lock."""

    def __init__(self, initial_stock):
        self._stock = initial_stock
        self._lock = threading.Lock()

    @property
    def stock(self):
        with self._lock:
            return self._stock

    def reserve(self, qty):
        if qty <= 0:
            raise ValueError("Reservation quantity must be positive")
        with self._lock:
            if self._stock < qty:
                return False
            self._stock -= qty
            return True
