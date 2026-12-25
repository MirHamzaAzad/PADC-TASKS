"""
Chapter 3 - Recipe 7: Inter-Process Communication using multiprocessing.Pipe
Book Reference: Chapter03/communicating_with_pipe.py

Real-World Scenario:
A 3-stage Billing ETL (Extract -> Transform -> Load) pipeline connected by
two `multiprocessing.Pipe` channels:
- Stage 1 (`extract_raw_orders`): Reads raw customer purchases and streams them
  into Pipe 1.
- Stage 2 (`apply_tax_and_discount`): Receives raw records from Pipe 1, applies
  loyalty discounts and 17% GST, and streams finalized invoices into Pipe 2.
- Stage 3 (Main Process): Reads finalized invoices from Pipe 2 until `EOFError`
  and prints the billing ledger.
"""

import multiprocessing

GST_RATE = 0.17


def extract_raw_orders(pipe_1_send):
    """Stage 1: Push raw order dictionaries into Pipe 1."""
    raw_orders = [
        {"order_id": "INV-1001", "customer": "Ali",    "subtotal": 4500,  "discount_pct": 0.05},
        {"order_id": "INV-1002", "customer": "Sara",   "subtotal": 12000, "discount_pct": 0.10},
        {"order_id": "INV-1003", "customer": "Hamza",  "subtotal": 8000,  "discount_pct": 0.00},
        {"order_id": "INV-1004", "customer": "Ayesha", "subtotal": 15000, "discount_pct": 0.15},
        {"order_id": "INV-1005", "customer": "Bilal",  "subtotal": 6200,  "discount_pct": 0.05},
    ]
    for record in raw_orders:
        pipe_1_send.send(record)
    pipe_1_send.close()


def apply_tax_and_discount(pipe_1_recv, pipe_2_send):
    """Stage 2: Transform raw orders into tax-calculated invoices over Pipe 2."""
    try:
        while True:
            order = pipe_1_recv.recv()
            discount = order["subtotal"] * order["discount_pct"]
            taxable = order["subtotal"] - discount
            gst = taxable * GST_RATE
            grand_total = taxable + gst

            invoice = {
                "order_id": order["order_id"],
                "customer": order["customer"],
                "subtotal": order["subtotal"],
                "discount": round(discount, 2),
                "gst": round(gst, 2),
                "grand_total": round(grand_total, 2),
            }
            pipe_2_send.send(invoice)
    except EOFError:
        pipe_1_recv.close()
        pipe_2_send.close()


if __name__ == "__main__":
    # Create two duplex pipes: Pipe 1 (Stage 1 -> Stage 2), Pipe 2 (Stage 2 -> Main)
    pipe_1_recv, pipe_1_send = multiprocessing.Pipe(True)
    pipe_2_recv, pipe_2_send = multiprocessing.Pipe(True)

    stage_1 = multiprocessing.Process(
        name="ExtractOrders",
        target=extract_raw_orders,
        args=(pipe_1_send,),
    )
    stage_2 = multiprocessing.Process(
        name="TaxCalculator",
        target=apply_tax_and_discount,
        args=(pipe_1_recv, pipe_2_send),
    )

    stage_1.start()
    stage_2.start()

    # Close ends owned by child processes in the parent so EOFError triggers cleanly
    pipe_1_send.close()
    pipe_1_recv.close()
    pipe_2_send.close()

    print("=== Finalized Invoice Ledger (via Pipe Pipeline) ===")
    total_billed = 0.0
    try:
        while True:
            inv = pipe_2_recv.recv()
            total_billed += inv["grand_total"]
            print(
                f"{inv['order_id']} | {inv['customer']:<6} | "
                f"Subtotal: Rs. {inv['subtotal']:>7,.2f} | "
                f"Discount: Rs. {inv['discount']:>7,.2f} | "
                f"GST (17%): Rs. {inv['gst']:>7,.2f} | "
                f"Total: Rs. {inv['grand_total']:>9,.2f}"
            )
    except EOFError:
        pipe_2_recv.close()
        print("-" * 88)
        print(f"Pipeline End | Grand Total Billed: Rs. {total_billed:,.2f}")

    stage_1.join()
    stage_2.join()
