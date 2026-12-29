"""
Chapter 9 - Debugging Recipe 1: Clean Target Module for `python -m pdb`
Book Reference: Chapter09/pdb/pdb_test.py

Real-World Scenario:
An `OrderBatchProcessor` class that steps through daily orders, applies a
progressive loyalty discount, and sums net revenue. Run normally or inspect
line-by-line from the command line using Python's built-in debugger:

    python 01_order_processor_target.py
    python -m pdb 01_order_processor_target.py
"""


class OrderBatchProcessor:
    def __init__(self, order_amounts):
        self.order_amounts = order_amounts
        self.processed_total = 0.0

    def process_all(self):
        for idx, amount in enumerate(self.order_amounts, start=1):
            discount = 0.10 if amount >= 10_000 else 0.0
            net = round(amount * (1.0 - discount), 2)
            self.processed_total += net
            print(f"  [Order #{idx}] Gross: Rs. {amount:>7,} | Discount: {int(discount * 100):>2}% | Net: Rs. {net:>9,.2f}")
        return round(self.processed_total, 2)


if __name__ == "__main__":
    processor = OrderBatchProcessor([4500, 12000, 8200, 15500, 6000])
    total = processor.process_all()
    print(f"Batch Complete | Total Net Revenue: Rs. {total:,.2f}")
