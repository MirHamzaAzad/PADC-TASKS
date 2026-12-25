"""
Local Event Simulator for the Chapter 7 Serverless Order Function.
Simulates concurrent cloud API Gateway events triggering `lambda_handler`
simultaneously using `ThreadPoolExecutor` (mimicking parallel FaaS invocations).
"""

from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import json
import time
from lambda_handler import lambda_handler


@dataclass
class MockLambdaContext:
    function_name: str = "pakshop-order-billing-lambda"
    memory_limit_in_mb: int = 256
    aws_request_id: str = "req-local-000"


SAMPLE_CLOUD_EVENTS = [
    {
        "body": json.dumps({
            "order_id": "ORD-901",
            "customer": "Ali Raza",
            "items": [
                {"name": "SSD 1TB", "qty": 1, "unit_price": 18500},
                {"name": "SATA Cable", "qty": 2, "unit_price": 450},
            ],
        })
    },
    {
        "body": json.dumps({
            "order_id": "ORD-902",
            "customer": "Sara Khan",
            "items": [
                {"name": "27-inch Monitor", "qty": 1, "unit_price": 42000},
            ],
        })
    },
    {
        "body": json.dumps({
            "order_id": "ORD-903",
            "customer": "Mir Hamza Azad",
            "items": [
                {"name": "Mechanical Keyboard", "qty": 1, "unit_price": 9800},
                {"name": "Desk Mat", "qty": 1, "unit_price": 1800},
            ],
        })
    },
    {
        # Intentionally malformed event to verify 400 validation
        "body": json.dumps({
            "order_id": "ORD-BAD",
            "customer": "Unknown",
            "items": [],
        })
    },
]


def invoke_event(idx_and_event):
    idx, event = idx_and_event
    ctx = MockLambdaContext(aws_request_id=f"req-cloud-{idx:03d}")
    return idx, lambda_handler(event, ctx)


def main():
    start = time.time()
    print("=== Simulating 4 Concurrent Cloud Serverless Invocations ===\n")

    with ThreadPoolExecutor(max_workers=4) as executor:
        responses = list(executor.map(invoke_event, enumerate(SAMPLE_CLOUD_EVENTS, start=1)))

    for idx, resp in responses:
        parsed = json.loads(resp["body"])
        status = resp["statusCode"]
        if status == 200:
            print(
                f"[Event #{idx}] HTTP {status} | {parsed['invoice_ref']} | "
                f"{parsed['order_id']} ({parsed['customer']}) | "
                f"Subtotal: Rs. {parsed['subtotal_pkr']:,.2f} | "
                f"Discount ({parsed['discount_rate']}): -Rs. {parsed['discount_pkr']:,.2f} | "
                f"GST: Rs. {parsed['gst_pkr']:,.2f} | "
                f"Total: Rs. {parsed['grand_total_pkr']:,.2f}"
            )
        else:
            print(f"[Event #{idx}] HTTP {status} | Validation Error: {parsed['error']}")

    print(f"\nCompleted {len(responses)} serverless invocations in {round((time.time() - start) * 1000, 2)} ms.")


if __name__ == "__main__":
    main()
