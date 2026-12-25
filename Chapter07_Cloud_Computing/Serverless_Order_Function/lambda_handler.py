"""
Chapter 7 - Cloud Computing: Event-Driven Serverless Function (FaaS / AWS Lambda Style)
Book Reference: Chapter 7 - Cloud Computing (Serverless Applications)

Real-World Scenario:
An event-driven cloud order-billing function triggered automatically whenever
an e-commerce checkout event hits an API Gateway or cloud queue.
It requires zero permanently running servers, scales horizontally per event,
validates incoming payloads, calculates volume discounts + 17% GST, and
returns a standard HTTP JSON response (`statusCode`, `headers`, `body`).
"""

from datetime import datetime, timezone
import hashlib
import json

GST_RATE = 0.17


def lambda_handler(event, context=None):
    """Stateless cloud function entry point compatible with AWS Lambda / FaaS."""
    body = event.get("body", event)
    if isinstance(body, str):
        try:
            body = json.loads(body)
        except json.JSONDecodeError:
            return _http_response(400, {"error": "Invalid JSON body"})

    order_id = body.get("order_id")
    customer = body.get("customer")
    items = body.get("items")

    if not order_id or not customer or not isinstance(items, list) or not items:
        return _http_response(
            400,
            {"error": "Missing required fields: 'order_id', 'customer', and non-empty 'items'"},
        )

    subtotal = 0.0
    for item in items:
        qty = int(item.get("qty", 1))
        unit_price = float(item.get("unit_price", 0))
        if qty <= 0 or unit_price < 0:
            return _http_response(400, {"error": f"Invalid item values in order {order_id}"})
        subtotal += qty * unit_price

    # Automatic volume discount for larger orders
    discount_rate = 0.10 if subtotal >= 20_000 else (0.05 if subtotal >= 10_000 else 0.0)
    discount_amount = round(subtotal * discount_rate, 2)
    taxable_amount = subtotal - discount_amount
    gst_amount = round(taxable_amount * GST_RATE, 2)
    grand_total = round(taxable_amount + gst_amount, 2)

    digest = hashlib.sha256(f"{order_id}:{customer}:{grand_total}".encode("utf-8")).hexdigest()[:8].upper()
    invoice_ref = f"CLD-INV-{digest}"

    result = {
        "invoice_ref": invoice_ref,
        "order_id": order_id,
        "customer": customer,
        "item_count": sum(int(i.get("qty", 1)) for i in items),
        "subtotal_pkr": round(subtotal, 2),
        "discount_rate": f"{int(discount_rate * 100)}%",
        "discount_pkr": discount_amount,
        "gst_pkr": gst_amount,
        "grand_total_pkr": grand_total,
        "processed_at": datetime.now(timezone.utc).isoformat(),
        "function_name": getattr(context, "function_name", "local-order-billing-fn"),
    }
    return _http_response(200, result)


def _http_response(status_code, payload):
    return {
        "statusCode": status_code,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(payload),
    }
