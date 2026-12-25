"""
Chapter 6 - Distributed Python (TCP Socket Client 1)
Book Reference: Chapter06/socket/client.py

Real-World Scenario:
A regional bank branch terminal connecting to the Treasury Exchange Rate Server
over TCP to fetch live currency quotes and authoritative server time.

Run client (after starting 01_currency_rate_server.py):
    python 01_currency_rate_client.py
    python 01_currency_rate_client.py --currency USD
"""

import argparse
import socket

HOST = "127.0.0.1"
PORT = 9999


def fetch_quote(currency="ALL", host=HOST, port=PORT):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(currency.encode("utf-8"))
        response = s.recv(1024).decode("utf-8")
    print(f"[Branch Terminal] Server Response: {response.strip()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Branch Terminal FX Rate TCP Client")
    parser.add_argument("--currency", default="ALL", help="Currency code (USD, EUR, GBP, SAR, or ALL)")
    parser.add_argument("--host", default=HOST)
    parser.add_argument("--port", type=int, default=PORT)
    args = parser.parse_args()
    fetch_quote(args.currency, args.host, args.port)
