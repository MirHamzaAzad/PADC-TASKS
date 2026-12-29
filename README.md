# Parallel and Distributed Computing (PADC) — Complete Book Tasks Repository

Real-world Python implementations of **all 9 chapters (Chapters 1–9)** from ***Python Parallel Programming Cookbook — Second Edition*** (Giancarlo Zaccone, Packt Publishing), organized into dedicated chapter folders.

> **Book Reference:** [PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition](https://github.com/PacktPublishing/Python-Parallel-Programming-Cookbook-Second-Edition)

---

## 📌 Complete Chapter Overview

| Folder | Book Chapter | Core Paradigm / Technologies | Real-World Scenarios Implemented |
| :--- | :--- | :--- | :--- |
| [`Chapter01_Getting_Started_Parallel_Computing/`](./Chapter01_Getting_Started_Parallel_Computing/) | **Chapter 1:** Getting Started with Parallel Computing | Python fundamentals, `threading`, `multiprocessing`, GIL analysis | Warehouse catalog & control flow, bank OOP & ledger file I/O, Monte Carlo fraud risk scoring (Serial vs. Threads vs. Processes) + CPU-bound vs. I/O-bound benchmark |
| [`Chapter02_Thread_Based_Parallelism/`](./Chapter02_Thread_Based_Parallelism/) | **Chapter 2:** Thread-Based Parallelism | `threading` (`Thread`, `Lock`) | Joint business bank account withdrawal (coarse-grained lock vs. race condition) & sequential receipt generator with parallel transaction processing (fine-grained lock vs. race condition) — imported unchanged from [Threads-PADC](https://github.com/MirHamzaAzad/Threads-PADC) |
| [`Chapter03_Process_Based_Parallelism/`](./Chapter03_Process_Based_Parallelism/) | **Chapter 3:** Process-Based Parallelism | `multiprocessing` (`Process`, `Queue`, `Pipe`, `Barrier`, `Lock`, `Pool`) | E-commerce order spawning, named bank jobs, daemon telemetry vs. non-daemon audit backup, SLA report timeout termination, branch sales subclasses, restaurant order queue, billing ETL pipe pipeline, PSX stock exchange opening barrier, corporate payroll pool |
| [`Chapter04_Message_Passing_MPI/`](./Chapter04_Message_Passing_MPI/) | **Chapter 4:** Message Passing | `mpi4py`, `numpy` (`send`/`recv`, `sendrecv`, `bcast`, `scatter`, `gather`, `Alltoall`, `Reduce`, `Create_cart`) | Compute cluster node discovery, warehouse point-to-point dispatch, inter-bank clearing deadlock avoidance, central bank FX rate broadcast, regional sales audit scatter, daily branch report gather, inter-bank clearing matrix (`Alltoall`), national hourly revenue reduction, 2D weather sensor grid topology |
| [`Chapter05_Asynchronous_Programming/`](./Chapter05_Asynchronous_Programming/) | **Chapter 5:** Asynchronous Programming | `concurrent.futures`, `asyncio` (`EventLoop`, `async`/`await`, `Task`, `Future`) | Invoice tax compliance pooling (Sequential vs. ThreadPool vs. ProcessPool), microservice round-robin health-check scheduler, e-commerce order fulfillment FSM, interleaved async checkout tasks, payment gateway futures & callbacks |
| [`Chapter06_Distributed_Python/`](./Chapter06_Distributed_Python/) | **Chapter 6:** Distributed Python | TCP `socket`, `Pyro4` RMI & Chain Topology, `Celery` Distributed Task Queue | Live treasury FX rate TCP server/client, billing invoice TCP file transfer server/client, Pyro4 remote parcel tracker, 3-city Pyro4 supply-chain approval ring (`Karachi -> Lahore -> Islamabad`), Celery async order billing/label/email worker queue |
| [`Chapter07_Cloud_Computing/`](./Chapter07_Cloud_Computing/) | **Chapter 7:** Cloud Computing | `Flask`, `Docker`, `Docker Compose`, Event-Driven Serverless (FaaS / AWS Lambda pattern) | Containerized PakExpress Cloud Parcel Tracking & Parallel Batch Shipping Estimator REST API (`Dockerfile` + `docker-compose.yml` + automated endpoint test suite) and stateless Serverless Order Billing Function with concurrent local event simulator |
| [`Chapter08_Heterogeneous_GPU_Computing/`](./Chapter08_Heterogeneous_GPU_Computing/) | **Chapter 8:** Heterogeneous GPU Computing | `Numba` (`@guvectorize`, `@cuda.reduce`), `PyCUDA` (`SourceModule`, `gpuarray`), `PyOpenCL` (`Buffer`, `ElementwiseKernel`, Profiling) | CUDA & OpenCL hardware diagnostics, retail quarterly profit matrix multiplication, 10k-order CUDA sales reduction, flash-sale CUDA C price matrix kernel, supply-chain demand forecast GPU multiply, omnichannel OpenCL revenue sum, elementwise order billing, CPU vs. GPU stress benchmark |
| [`Chapter09_Debugging_and_Testing/`](./Chapter09_Debugging_and_Testing/) | **Chapter 9:** Debugging and Testing | `unittest`, `pytest`, `pdb`, `post_mortem`, `rpdb`, multithreaded inspection | E-commerce billing & thread-safe inventory test suites (smoke/truth, exceptions, expected failures, 8-thread concurrency regression, `pytest`/standalone suite) + `pdb` stepping, inline breakpoints, `pdb.run()`, post-mortem crash analysis, and `rpdb` remote/multithread debugging |

---

## 📂 Project Structure

```text
PADC-TASKS/
├── .gitignore
├── README.md
├── Chapter01_Getting_Started_Parallel_Computing/   # Serial vs. Threads vs. Processes & Python basics
├── Chapter02_Thread_Based_Parallelism/             # Threads & Lock synchronization (from Threads-PADC)
├── Chapter03_Process_Based_Parallelism/            # Multiprocessing, Queue, Pipe, Barrier, Pool
├── Chapter04_Message_Passing_MPI/                  # MPI point-to-point, collectives & 2D topologies
├── Chapter05_Asynchronous_Programming/             # concurrent.futures, asyncio event loops, FSM, tasks, futures
├── Chapter06_Distributed_Python/                   # TCP Sockets, Pyro4 RMI/Ring & Celery Task Queue
├── Chapter07_Cloud_Computing/                      # Dockerized Flask Microservice & Serverless FaaS
├── Chapter08_Heterogeneous_GPU_Computing/          # Numba, PyCUDA & PyOpenCL GPU Kernels
└── Chapter09_Debugging_and_Testing/                # unittest, pytest, concurrency tests, pdb & rpdb
```

---

## 🚀 Quick Start

Each chapter directory has its own `README.md` with exact prerequisites, book mappings, run commands, and verified outputs:

- **Standard-Library Chapters (Run immediately with Python 3):**
  - `Chapter01_Getting_Started_Parallel_Computing/`
  - `Chapter02_Thread_Based_Parallelism/`
  - `Chapter03_Process_Based_Parallelism/`
  - `Chapter05_Asynchronous_Programming/`
  - `Chapter06_Distributed_Python/Socket/`
  - `Chapter07_Cloud_Computing/Serverless_Order_Function/`
  - `Chapter09_Debugging_and_Testing/`
- **External Runtime / Hardware Chapters:**
  - `Chapter04_Message_Passing_MPI/` — requires MS-MPI / OpenMPI + `pip install -r requirements.txt`
  - `Chapter06_Distributed_Python/Pyro4/` & `Celery/` — requires `pip install -r requirements.txt` (+ RabbitMQ/Redis for Celery)
  - `Chapter07_Cloud_Computing/Dockerized_Parcel_API/` — runs locally with `flask` (`python test_api.py`) or via `docker compose up --build`
  - `Chapter08_Heterogeneous_GPU_Computing/` — requires Numba/PyCUDA/PyOpenCL + CUDA/OpenCL GPU driver (or Google Colab T4 GPU)

---

## 💡 Original Chapter 2 Repository
- **Chapter 2 (Thread-Based Parallelism & Synchronization):** [MirHamzaAzad/Threads-PADC](https://github.com/MirHamzaAzad/Threads-PADC) (copied verbatim into `Chapter02_Thread_Based_Parallelism/`)
