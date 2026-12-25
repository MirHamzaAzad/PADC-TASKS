# Parallel and Distributed Computing (PADC) — Tasks Repository

Real-world Python implementations of Chapters **2, 3, 4, 6, and 7** from ***Python Parallel Programming Cookbook — Second Edition*** (Giancarlo Zaccone, Packt Publishing), organized into dedicated chapter folders.

> **Book Reference:** [PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition)

---

## 📌 Repository Overview

| Folder | Book Chapter | Core Paradigm / Technologies | Real-World Scenarios Implemented |
| :--- | :--- | :--- | :--- |
| [`Chapter02_Thread_Based_Parallelism/`](./Chapter02_Thread_Based_Parallelism/) | **Chapter 2:** Thread-Based Parallelism | `threading` (`Thread`, `Lock`) | Joint business bank account withdrawal (coarse-grained lock vs. race condition) & sequential receipt generator with parallel transaction processing (fine-grained lock vs. race condition) — imported unchanged from [Threads-PADC](https://github.com/MirHamzaAzad/Threads-PADC) |
| [`Chapter03_Process_Based_Parallelism/`](./Chapter03_Process_Based_Parallelism/) | **Chapter 3:** Process-Based Parallelism | `multiprocessing` (`Process`, `Queue`, `Pipe`, `Barrier`, `Lock`, `Pool`) | E-commerce order spawning, named bank jobs, daemon telemetry vs non-daemon audit backup, SLA report timeout termination, branch sales subclasses, restaurant order queue, billing ETL pipe pipeline, PSX stock exchange opening barrier, corporate payroll pool |
| [`Chapter04_Message_Passing_MPI/`](./Chapter04_Message_Passing_MPI/) | **Chapter 4:** Message Passing | `mpi4py`, `numpy` (`send`/`recv`, `sendrecv`, `bcast`, `scatter`, `gather`, `Alltoall`, `Reduce`, `Create_cart`) | Compute cluster node discovery, warehouse point-to-point dispatch, inter-bank clearing deadlock avoidance, central bank FX rate broadcast, regional sales audit scatter, daily branch report gather, inter-bank clearing matrix (`Alltoall`), national hourly revenue reduction, 2D weather sensor grid topology |
| [`Chapter06_Distributed_Python/`](./Chapter06_Distributed_Python/) | **Chapter 6:** Distributed Python | TCP `socket`, `Pyro4` RMI & Chain Topology, `Celery` Distributed Task Queue | Live treasury FX rate TCP server/client, billing invoice TCP file transfer server/client, Pyro4 remote parcel tracker, 3-city Pyro4 supply-chain approval ring (`Karachi -> Lahore -> Islamabad`), Celery async order billing/label/email worker queue |
| [`Chapter07_Cloud_Computing/`](./Chapter07_Cloud_Computing/) | **Chapter 7:** Cloud Computing | `Flask`, `Docker`, `Docker Compose`, Event-Driven Serverless (FaaS / AWS Lambda pattern) | Containerized PakExpress Cloud Parcel Tracking & Parallel Batch Shipping Estimator REST API (`Dockerfile` + `docker-compose.yml` + automated endpoint test suite) and stateless Serverless Order Billing Function with concurrent local event simulator |

---

## 📂 Project Structure

```text
PADC-TASKS/
├── .gitignore
├── README.md
├── Chapter02_Thread_Based_Parallelism/
│   ├── .gitignore
│   ├── README.md
│   ├── thread_no_lock.py
│   ├── thread_with_lock.py
│   ├── thread_2_no_lock.py
│   └── thread_2_with_lock.py
├── Chapter03_Process_Based_Parallelism/
│   ├── README.md
│   ├── order_worker.py
│   ├── 01_spawning_processes_orders.py
│   ├── 02_naming_processes_bank_departments.py
│   ├── 03a_background_daemon_monitoring.py
│   ├── 03b_background_non_daemon_monitoring.py
│   ├── 04_killing_processes_timeout_report.py
│   ├── 05_process_subclass_branch_sales.py
│   ├── 06_queue_producer_consumer_restaurant.py
│   ├── 07_pipe_pipeline_invoice_etl.py
│   ├── 08_barrier_sync_stock_market_opening.py
│   └── 09_process_pool_payroll_tax_calculator.py
├── Chapter04_Message_Passing_MPI/
│   ├── README.md
│   ├── requirements.txt
│   ├── 01_mpi_hello_cluster_nodes.py
│   ├── 02_point_to_point_warehouse_dispatch.py
│   ├── 03_deadlock_avoidance_bank_clearing.py
│   ├── 04_broadcast_exchange_rates.py
│   ├── 05_scatter_regional_sales_audit.py
│   ├── 06_gather_branch_daily_reports.py
│   ├── 07_alltoall_interbranch_settlement.py
│   ├── 08_reduction_national_revenue_sum.py
│   └── 09_virtual_topology_weather_sensor_grid.py
├── Chapter06_Distributed_Python/
│   ├── README.md
│   ├── requirements.txt
│   ├── Socket/
│   │   ├── 01_currency_rate_server.py
│   │   ├── 01_currency_rate_client.py
│   │   ├── 02_invoice_transfer_server.py
│   │   ├── 02_invoice_transfer_client.py
│   │   └── sample_invoice.txt
│   ├── Pyro4/
│   │   ├── Basic_Parcel_Tracker/
│   │   │   ├── parcel_server.py
│   │   │   └── parcel_client.py
│   │   └── Supply_Chain_Ring/
│   │       ├── approval_node.py
│   │       ├── warehouse_karachi.py
│   │       ├── warehouse_lahore.py
│   │       ├── warehouse_islamabad.py
│   │       └── dispatch_client.py
│   └── Celery/
│       ├── order_tasks.py
│       └── submit_orders.py
└── Chapter07_Cloud_Computing/
    ├── README.md
    ├── Dockerized_Parcel_API/
    │   ├── Dockerfile
    │   ├── .dockerignore
    │   ├── docker-compose.yml
    │   ├── requirements.txt
    │   ├── app.py
    │   └── test_api.py
    └── Serverless_Order_Function/
        ├── lambda_handler.py
        └── test_local_invoke.py
```

---

## 🚀 Quick Start

Each chapter folder includes its own dedicated `README.md` with setup instructions, book recipe mapping, exact commands, and sample execution outputs:

1. **Chapter 2 (No external packages — Python 3 standard library):**
   ```bash
   cd Chapter02_Thread_Based_Parallelism
   python thread_no_lock.py
   python thread_with_lock.py
   ```
2. **Chapter 3 (No external packages — Python 3 standard library):**
   ```bash
   cd Chapter03_Process_Based_Parallelism
   python 01_spawning_processes_orders.py
   ```
3. **Chapter 4 (Requires MPI runtime such as MS-MPI / OpenMPI + `mpi4py` & `numpy`):**
   ```bash
   cd Chapter04_Message_Passing_MPI
   pip install -r requirements.txt
   mpiexec -n 4 python 04_broadcast_exchange_rates.py
   ```
4. **Chapter 6 (Sockets use standard library; Pyro4 & Celery install via `requirements.txt`):**
   ```bash
   cd Chapter06_Distributed_Python/Socket
   python 01_currency_rate_server.py
   # In a second terminal:
   python 01_currency_rate_client.py --currency USD
   ```
5. **Chapter 7 (Flask API runnable via Docker or directly in Python; Serverless function uses standard library):**
   ```bash
   cd Chapter07_Cloud_Computing/Dockerized_Parcel_API
   python test_api.py
   # Or build & run in Docker:
   docker compose up --build
   ```

---

## 💡 Original Chapter 2 Repository
- **Chapter 2 (Thread-Based Parallelism & Synchronization):** [MirHamzaAzad/Threads-PADC](https://github.com/MirHamzaAzad/Threads-PADC) (copied verbatim into `Chapter02_Thread_Based_Parallelism/`)
