"""
Chapter 6 - Distributed Python (Celery Task Producer / Client)
Book Reference: Chapter06/Celery/addTask_main.py

Real-World Scenario:
When customers click "Place Order", the web server does NOT block waiting for
billing, label printing, and email delivery. Instead, it enqueues tasks into
the broker using `.delay(...)` and returns immediately while Celery workers
process the queue asynchronously across worker nodes.

Run (with RabbitMQ/Redis and Celery worker running):
    python submit_orders.py
    python submit_orders.py --wait
"""

import sys
import order_tasks


SAMPLE_ORDERS = [
    {
        "order_id": "ORD-501",
        "customer": "Ali Raza",
        "email": "ali@example.com",
        "city": "Karachi",
        "prices": [3500, 1200, 800],
    },
    {
        "order_id": "ORD-502",
        "customer": "Sara Khan",
        "email": "sara@example.com",
        "city": "Lahore",
        "prices": [9500, 2400],
    },
    {
        "order_id": "ORD-503",
        "customer": "Hamza Azad",
        "email": "hamza@example.com",
        "city": "Islamabad",
        "prices": [15000, 4500, 1800],
    },
]


def main():
    wait_for_results = "--wait" in sys.argv
    pending_jobs = []

    print("=== Submitting E-Commerce Orders to Celery Distributed Queue ===")
    for order in SAMPLE_ORDERS:
        bill_task = order_tasks.calculate_order_bill.delay(order["order_id"], order["prices"])
        label_task = order_tasks.generate_shipping_label.delay(
            order["order_id"], order["customer"], order["city"]
        )
        est_total = round(sum(order["prices"]) * 1.17, 2)
        email_task = order_tasks.send_order_confirmation.delay(
            order["order_id"], order["email"], est_total
        )

        print(
            f"[Enqueued {order['order_id']}] BillTask={bill_task.id} | "
            f"LabelTask={label_task.id} | EmailTask={email_task.id}"
        )
        pending_jobs.append((order["order_id"], bill_task, label_task, email_task))

    if wait_for_results:
        print("\n=== Waiting for Distributed Worker Results ===")
        for order_id, bill_task, label_task, email_task in pending_jobs:
            print(f"\nOrder {order_id}:")
            print("  Bill  :", bill_task.get(timeout=15))
            print("  Label :", label_task.get(timeout=15))
            print("  Email :", email_task.get(timeout=15))
    else:
        print("\nAll tasks dispatched asynchronously! Check your Celery worker terminal for execution logs.")
        print("Tip: Re-run with `--wait` if your result backend is active to fetch task return values.")


if __name__ == "__main__":
    main()
