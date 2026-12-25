# Chapter 6 — Distributed Python (Sockets, Pyro4 & Celery)

Real-world distributed systems implementations covering all **Chapter 6** modules from *Python Parallel Programming Cookbook — Second Edition*:
1. **TCP Sockets** (`Socket/`) — Client-server network services and document streaming.
2. **Pyro4 Remote Method Invocation** (`Pyro4/`) — Transparent remote Python objects and a 3-node distributed ring topology.
3. **Celery Distributed Task Queue** (`Celery/`) — Asynchronous background worker queues backed by RabbitMQ or Redis.

---

## 📂 Structure & Book Recipe Mapping

```text
Chapter06_Distributed_Python/
├── requirements.txt
├── Socket/
│   ├── 01_currency_rate_server.py      # Book: socket/server.py (Live FX Rate & Timestamp Server)
│   ├── 01_currency_rate_client.py      # Book: socket/client.py
│   ├── 02_invoice_transfer_server.py   # Book: socket/server2.py (Invoice Document File Server)
│   ├── 02_invoice_transfer_client.py   # Book: socket/client2.py
│   └── sample_invoice.txt              # Book: socket/mytext.txt
├── Pyro4/
│   ├── Basic_Parcel_Tracker/           # Book: Pyro4/First Example
│   │   ├── parcel_server.py
│   │   └── parcel_client.py
│   └── Supply_Chain_Ring/              # Book: Pyro4/Second Example (Chain Topology)
│       ├── approval_node.py
│       ├── warehouse_karachi.py
│       ├── warehouse_lahore.py
│       ├── warehouse_islamabad.py
│       └── dispatch_client.py
└── Celery/                             # Book: Celery/addTask.py & addTask_main.py
    ├── order_tasks.py
    └── submit_orders.py
```

---

## 🚀 How to Run Each Distributed Architecture

### 1. TCP Sockets (Standard Library — No extra install needed)

#### Scenario A: Live Bank Treasury FX Rate & Timestamp Server (Port `9999`)
- **Terminal 1 (Server):**
  ```bash
  cd Socket
  python 01_currency_rate_server.py
  ```
- **Terminal 2 (Client):**
  ```bash
  cd Socket
  python 01_currency_rate_client.py --currency USD
  python 01_currency_rate_client.py --currency ALL
  ```
- **Observed Output:**
  ```text
  [Branch Terminal] Server Response: [Sat Dec 26 01:55:11 2026] 1 USD = Rs. 278.50
  [Branch Terminal] Server Response: [Sat Dec 26 01:55:12 2026] LIVE FX RATES -> 1 USD = Rs. 278.50 | 1 EUR = Rs. 302.10 | 1 GBP = Rs. 354.75 | 1 SAR = Rs. 74.25
  ```

#### Scenario B: Central Billing Invoice File Transfer Server (Port `9998`)
> **Note:** Uses port `9998` instead of the book's `60000` to avoid Windows Hyper-V/WSL excluded port conflicts (`WinError 10013`), and fixes the book's loop bug so multi-chunk streaming completes cleanly.

- **Terminal 1 (Server):**
  ```bash
  cd Socket
  python 02_invoice_transfer_server.py
  ```
- **Terminal 2 (Client):**
  ```bash
  cd Socket
  python 02_invoice_transfer_client.py --invoice-id INV-2026-0042
  ```
- **Observed Output:**
  ```text
  [Branch Client] Requested INV-2026-0042 from 127.0.0.1:9998
  [Branch Client] Successfully downloaded 'received_invoice.txt' (1144 bytes).
  ```

---

### 2. Pyro4 Remote Method Invocation (RMI)

Install Pyro4:
```bash
pip install -r requirements.txt
```

#### Scenario A: Remote Parcel Tracking Service (`Pyro4/Basic_Parcel_Tracker/`)
Run each command in a separate terminal:
```bash
# Terminal 1: Start Pyro4 Name Server
pyro4-ns

# Terminal 2: Start Parcel Tracking Service
cd Pyro4/Basic_Parcel_Tracker
python parcel_server.py

# Terminal 3: Query Remote Service from Client
cd Pyro4/Basic_Parcel_Tracker
python parcel_client.py PK-1003
```
**Expected Client Output:**
```text
[Pyro4 Client] Connected to ParcelTrackingService. Available IDs: ['PK-1001', 'PK-1002', 'PK-1003']
[Pyro4 Client] Remote Response:
  Tracking PK-1003 | Recipient: Mir Hamza Azad | Route: Islamabad -> Peshawar | Status: Delivered - Signed at Reception
```

#### Scenario B: Multi-Hub Supply Chain Approval Ring (`Pyro4/Supply_Chain_Ring/`)
Models a 3-node distributed ring (`Karachi -> Lahore -> Islamabad -> Karachi`) where each regional warehouse stamps and forwards a cargo clearance request until it returns to origin:
```bash
# Terminal 1: Start Pyro4 Name Server
pyro4-ns

# Terminals 2, 3, 4: Start the 3 Warehouse Nodes
cd Pyro4/Supply_Chain_Ring
python warehouse_karachi.py
python warehouse_lahore.py
python warehouse_islamabad.py

# Terminal 5: Trigger Distributed Ring Clearance
python dispatch_client.py
```
**Expected Output:**
```text
=== Distributed Multi-Hub Clearance Audit Trail ===
  Step 1: Approved by Karachi Hub
  Step 2: Approved by Lahore Hub
  Step 3: Approved by Islamabad Hub
  Step 4: CLEARANCE_FINALIZED at Karachi
```

---

### 3. Celery Distributed Task Queue (`Celery/`)

Requires a running message broker — **RabbitMQ** (`amqp://guest@localhost//`, default matching the book) or **Redis** (override via `CELERY_BROKER_URL=redis://localhost:6379/0`):

```bash
# Terminal 1: Start Celery Worker (use --pool=solo on Windows)
cd Celery
celery -A order_tasks worker --loglevel=info --pool=solo

# Terminal 2: Submit Customer Orders Asynchronously
cd Celery
python submit_orders.py
# Or wait for returned task results if result backend is active:
python submit_orders.py --wait
```

---

## 💡 Key Takeaways
- **Sockets** give low-level control over TCP/IP streams for custom network protocols and file transfer.
- **Pyro4** abstracts away networking so distributed Python objects can be invoked like local classes via a centralized Name Server.
- **Celery** decouples producers (web APIs) from slow workers (billing, shipping labels, email) using reliable message brokers.
