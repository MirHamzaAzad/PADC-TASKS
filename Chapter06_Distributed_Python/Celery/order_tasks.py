"""
Chapter 6 - Distributed Python (Celery Distributed Task Queue — Worker Tasks)
Book Reference: Chapter06/Celery/addTask.py

Real-World Scenario:
An E-Commerce Checkout Backend offloads time-consuming post-order tasks
(invoice billing calculation, shipping label generation, and customer receipt
email dispatch) to distributed Celery workers via a message broker (RabbitMQ
by default, matching the book, or Redis via `CELERY_BROKER_URL`).

Start a Celery worker:
    celery -A order_tasks worker --loglevel=info --pool=solo
"""

import os
import time
from celery import Celery

BROKER_URL = os.getenv("CELERY_BROKER_URL", "amqp://guest@localhost//")
RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "rpc://")

app = Celery("order_tasks", broker=BROKER_URL, backend=RESULT_BACKEND)


@app.task
def calculate_order_bill(order_id, item_prices, tax_rate=0.17):
    """Distributed billing task: calculates subtotal, GST, and final total."""
    subtotal = sum(item_prices)
    tax = round(subtotal * tax_rate, 2)
    grand_total = round(subtotal + tax, 2)
    return {
        "order_id": order_id,
        "subtotal_pkr": subtotal,
        "gst_pkr": tax,
        "grand_total_pkr": grand_total,
    }


@app.task
def generate_shipping_label(order_id, customer_name, city):
    """Simulate asynchronous warehouse barcode & shipping label generation."""
    time.sleep(1.0)
    tracking_code = f"TRK-{city[:3].upper()}-{order_id}"
    return {
        "order_id": order_id,
        "customer": customer_name,
        "destination": city,
        "tracking_code": tracking_code,
        "status": "LABEL_READY",
    }


@app.task
def send_order_confirmation(order_id, customer_email, total_pkr):
    """Simulate dispatching a confirmation email receipt to the customer."""
    time.sleep(0.5)
    return f"Confirmation email queued for {customer_email} (Order {order_id}, Rs. {total_pkr:,.2f})"
