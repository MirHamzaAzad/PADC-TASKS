"""
Chapter 6 - Distributed Python (TCP File Transfer Server 2)
Book Reference: Chapter06/socket/server2.py

Real-World Scenario:
A Central Billing Document Server listens on TCP port 9998 and streams
official company invoice files (`sample_invoice.txt`) in 1024-byte chunks to
authorized branch clients requesting a copy for printing/archiving.
(Also fixes the original book recipe's bug where `f.close()` and `conn.close()`
were indented inside the chunk loop.)

Run server:
    python 02_invoice_transfer_server.py
    python 02_invoice_transfer_server.py --max-requests 1
"""

import argparse
from pathlib import Path
import socket

HOST = "127.0.0.1"
PORT = 9998
INVOICE_FILE = Path(__file__).resolve().parent / "sample_invoice.txt"


def start_file_server(host=HOST, port=PORT, max_requests=0):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((host, port))
    server.listen(15)
    print(f"[Invoice Server] Listening on {host}:{port} (serving '{INVOICE_FILE.name}')...")

    handled = 0
    try:
        while True:
            conn, addr = server.accept()
            print(f"[Invoice Server] Connection established with {addr}")
            try:
                request_msg = conn.recv(1024).decode("utf-8", errors="replace").strip()
                print(f"[Invoice Server] Received request: '{request_msg}'")

                bytes_sent = 0
                with open(INVOICE_FILE, "rb") as f:
                    chunk = f.read(1024)
                    while chunk:
                        conn.sendall(chunk)
                        bytes_sent += len(chunk)
                        chunk = f.read(1024)

                footer = "\n-> Transfer verified by Central Billing Server.\n".encode("utf-8")
                conn.sendall(footer)
                bytes_sent += len(footer)
                print(f"[Invoice Server] Transfer complete ({bytes_sent} bytes sent).")
            finally:
                conn.close()

            handled += 1
            if max_requests > 0 and handled >= max_requests:
                print(f"[Invoice Server] Completed {handled} transfer(s). Shutting down.")
                break
    except KeyboardInterrupt:
        print("\n[Invoice Server] Shutting down (KeyboardInterrupt).")
    finally:
        server.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="TCP Invoice File Transfer Server")
    parser.add_argument("--host", default=HOST)
    parser.add_argument("--port", type=int, default=PORT)
    parser.add_argument("--max-requests", type=int, default=0, help="0 = run indefinitely")
    args = parser.parse_args()
    start_file_server(args.host, args.port, args.max_requests)
