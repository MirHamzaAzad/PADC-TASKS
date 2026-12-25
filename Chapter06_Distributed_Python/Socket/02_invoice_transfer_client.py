"""
Chapter 6 - Distributed Python (TCP File Transfer Client 2)
Book Reference: Chapter06/socket/client2.py

Real-World Scenario:
A branch accounting workstation requests invoice `INV-2026-0042` from the
Central Billing Document Server over TCP, receives streamed file chunks, saves
them to `received_invoice.txt`, and displays the verified document.

Run client (after starting 02_invoice_transfer_server.py):
    python 02_invoice_transfer_client.py
"""

import argparse
from pathlib import Path
import socket

HOST = "127.0.0.1"
PORT = 9998
OUTPUT_FILE = Path(__file__).resolve().parent / "received_invoice.txt"


def download_invoice(invoice_id="INV-2026-0042", host=HOST, port=PORT, output_path=OUTPUT_FILE):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(f"REQUEST_INVOICE:{invoice_id}".encode("utf-8"))
        print(f"[Branch Client] Requested {invoice_id} from {host}:{port}")

        total_bytes = 0
        with open(output_path, "wb") as f:
            while True:
                data = s.recv(1024)
                if not data:
                    break
                f.write(data)
                total_bytes += len(data)

    print(f"[Branch Client] Successfully downloaded '{output_path.name}' ({total_bytes} bytes).\n")
    print(output_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TCP Invoice File Transfer Client")
    parser.add_argument("--invoice-id", default="INV-2026-0042")
    parser.add_argument("--host", default=HOST)
    parser.add_argument("--port", type=int, default=PORT)
    args = parser.parse_args()
    download_invoice(args.invoice_id, args.host, args.port)
