"""
Chapter 1 - Recipe 1: Python Data Structures & Control Flow for Parallel Workloads
Book Reference: Chapter01/lists.py, Chapter01/flow.py, Chapter01/dir.py

Real-World Scenario:
An e-commerce warehouse (PakExpress Store) manages product catalog entries,
mutable shopping cart lists, immutable shipment route tuples, and SKU price
dictionaries before categorizing order amounts using conditional and loop logic.
"""


def main():
    print("=== 1. Lists, Tuples, and Dictionaries (Warehouse Catalog) ===")
    warehouse_route = ("Karachi Port", "Lahore Hub", "Islamabad Delivery")
    cart_items = ["Wireless Mouse", "USB-C Hub", "Mechanical Keyboard"]
    sku_prices = {
        "Wireless Mouse": 3500,
        "USB-C Hub": 4200,
        "Mechanical Keyboard": 9500,
    }

    # Lists and dicts are mutable; tuples represent fixed route metadata
    cart_items[1] = "USB-C Docking Station"
    sku_prices["USB-C Docking Station"] = 6800

    print("Fixed Route Tuple :", warehouse_route)
    print("Updated Cart List :", cart_items)
    print("Catalog Item Count:", len(sku_prices))

    print("\n=== 2. Conditional Flow (Order Tier Classification) ===")
    order_amounts = [2500, 0, -500, 14500]
    for amount in order_amounts:
        if amount > 10_000:
            tier = "VIP Express (Free Shipping)"
        elif amount > 0:
            tier = "Standard Order"
        elif amount == 0:
            tier = "Empty Cart"
        else:
            tier = "Refund / Credit Adjustment"
        print(f"  Amount Rs. {amount:>7,} -> {tier}")

    print("\n=== 3. For-Loop Aggregation (Daily Net Branch Sales) ===")
    hourly_net_sales = [12_500, 8_400, -1_200, 19_600, 15_300, -800, 22_000]
    total_net = 0
    for val in hourly_net_sales:
        total_net += val
    print(f"  Hourly records: {hourly_net_sales}")
    print(f"  Total Net Revenue: Rs. {total_net:,}")

    print("\n=== 4. While-Loop Batch Counter (Packing 10 Express Parcels) ===")
    total_parcels = 10
    packed = 0
    total_weight_kg = 0
    while packed < total_parcels:
        packed += 1
        total_weight_kg += packed  # Cumulative batch weight simulation
    print(f"  Packed {packed} parcels | Cumulative Batch Weight: {total_weight_kg} kg")


if __name__ == "__main__":
    main()
