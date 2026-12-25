"""
Chapter 6 - Distributed Python (TCP Socket Server 1)
Book Reference: Chapter06/socket/server.py

Real-World Scenario:
A Bank Treasury Live Exchange Rate & Timestamp Server listening on TCP port 9999.
Branch terminals connect over TCP, send a currency code (`USD`, `EUR`, `GBP`,
`SAR`, or `ALL`), and receive an authoritative server timestamp plus live PKR rate.

Run server:
    python 01_currency_rate_server.py
    python 01_currency_rate_server.py --max-requests 2
"""

import argparse
import socket
import time

HOST = "127.0.0.1"
PORT = 9999

EXCHANGE_RATES = {
    "USD": 278.50,
    "EUR": 302.10,
    "GBP": 354.75,
    "SAR": 74.25,
}


def format_quote(query):
    timestamp = time.ctime(time.time())
    code = query.strip().upper() or "ALL"

    if code == "ALL":
        rates_str = " | ".join(f"1 {k} = Rs. {v:.2f}" for k, v in EXCHANGE_RATES.items())
        return f"[{timestamp}] LIVE FX RATES -> {rates_str}\r\n"
    if code in EXCHANGE_RATES:
        return f"[{timestamp}] 1 {code} = Rs. {EXCHANGE_RATES[code]:.2f}\r\n"
    return f"[{timestamp}] ERROR: Unknown currency '{code}'. Supported: {', '.join(EXCHANGE_RATES)}\r\n"


def start_server(host=HOST, port=PORT, max_requests=0):
    serversocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serversocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    serversocket.bind((host, port))
    serversocket.listen(5)
    print(f"[FX Server] Listening on {host}:{port} ...")

    handled = 0
    try:
        while True:
            clientsocket, addr = serversocket.accept()
            print(f"[FX Server] Connected with branch client {addr}")
            try:
                raw_query = clientsocket.recv(1024).decode("utf-8", errors="replace")
                response = format_quote(raw_query)
                clientsocket.sendall(response.encode("utf-8"))
                print(f"[FX Server] Query='{raw_query.strip() or 'ALL'}' -> Sent quote")
            finally:
                clientsocket.close()

            handled += 1
            if max_requests > 0 and handled >= max_requests:
                print(f"[FX Server] Served {handled} request(s). Shutting down cleanly.")
                break
    except KeyboardInterrupt:
        print("\n[FX Server] Shutting down (KeyboardInterrupt).")
    finally:
        serversocket.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Live FX Rate & Timestamp TCP Server")
    parser.add_argument("--host", default=HOST)
    parser.add_argument("--port", type=int, default=PORT)
    parser.add_argument("--max-requests", type=int, default=0, help="0 = run indefinitely")
    args = parser.parse_args()
    start_server(args.host, args.port, args.max_requests)
