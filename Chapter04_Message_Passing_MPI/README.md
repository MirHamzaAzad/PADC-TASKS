# Chapter 4 — Message Passing with MPI (`mpi4py`)

Real-world implementations of all **9 Chapter 4** recipes from *Python Parallel Programming Cookbook — Second Edition* using the **Message Passing Interface (MPI)** via `mpi4py` and `numpy`.

---

## 📌 Book Recipe Mapping & Real-World Scenarios

| Script | Book Reference | Real-World Scenario | MPI Primitives |
| :--- | :--- | :--- | :--- |
| `01_mpi_hello_cluster_nodes.py` | `helloworld_MPI.py` | Distributed E-Commerce Compute Cluster Discovery | `MPI.COMM_WORLD`, `Get_rank()`, `Get_size()`, `Get_processor_name()` |
| `02_point_to_point_warehouse_dispatch.py` | `pointToPointCommunication.py` | Logistics Hub Point-to-Point Shipment & Restock Dispatch | `comm.send()`, `comm.recv()` with explicit `dest`, `source`, `tag` |
| `03_deadlock_avoidance_bank_clearing.py` | `deadLockProblems.py` | Inter-Bank Cheque Clearing House Settlement | Deadlock avoidance via asymmetric `send`/`recv` ordering & atomic `comm.sendrecv()` |
| `04_broadcast_exchange_rates.py` | `broadcast.py` | Central Bank Daily FX Rate Broadcast to Regional Branches | `comm.bcast(data, root=0)` (one-to-all) |
| `05_scatter_regional_sales_audit.py` | `scatter.py` | Retail Chain High-Value Transaction Audit Distribution | `comm.scatter(chunks, root=0)` (one-to-all partitioning) |
| `06_gather_branch_daily_reports.py` | `gather.py` | Multi-Branch Daily Closing Revenue Collection at Head Office | `comm.gather(report, root=0)` (all-to-one collection) |
| `07_alltoall_interbranch_settlement.py` | `alltoall.py` | Inter-Branch Bank Clearing Matrix & Net Settlement Position | `comm.Alltoall(senddata, recvdata)` (all-to-all matrix transpose) |
| `08_reduction_national_revenue_sum.py` | `reduction.py` | National Hourly Sales Aggregation (`SUM`) & Peak Detection (`MAX`) | `comm.Reduce(..., root=0, op=MPI.SUM / MPI.MAX)` |
| `09_virtual_topology_weather_sensor_grid.py` | `virtualTopology.py` | Smart City 2D Weather Sensor Mesh & Stencil Smoothing | `Create_cart()`, `Get_coords()`, `Shift()`, neighbor `sendrecv()` |

---

## ⚙️ Prerequisites & Installation

MPI programs require an OS-level MPI implementation plus `mpi4py`:

- **Windows:**
  1. Download and install **Microsoft MPI (MS-MPI)** (`msmpisetup.exe` and `msmpisdk.msi`) from Microsoft Learn.
  2. Install Python packages:
     ```bash
     pip install -r requirements.txt
     ```
- **Linux / WSL (Ubuntu/Debian):**
  ```bash
  sudo apt-get update && sudo apt-get install -y openmpi-bin libopenmpi-dev
  pip install -r requirements.txt
  ```
- **macOS (Homebrew):**
  ```bash
  brew install open-mpi
  pip install -r requirements.txt
  ```

---

## 🚀 How to Run

Execute each script with `mpiexec` (or `mpirun` on Linux/macOS):

```bash
mpiexec -n 4 python 01_mpi_hello_cluster_nodes.py
mpiexec -n 4 python 02_point_to_point_warehouse_dispatch.py
mpiexec -n 2 python 03_deadlock_avoidance_bank_clearing.py
mpiexec -n 2 python 03_deadlock_avoidance_bank_clearing.py --mode sendrecv
mpiexec -n 4 python 04_broadcast_exchange_rates.py
mpiexec -n 4 python 05_scatter_regional_sales_audit.py
mpiexec -n 4 python 06_gather_branch_daily_reports.py
mpiexec -n 4 python 07_alltoall_interbranch_settlement.py
mpiexec -n 4 python 08_reduction_national_revenue_sum.py
mpiexec -n 4 python 09_virtual_topology_weather_sensor_grid.py
mpiexec -n 9 python 09_virtual_topology_weather_sensor_grid.py
```

---

## 🔍 Sample Execution Outputs

### Head Office Consolidated Report (`06_gather_branch_daily_reports.py`, `-n 4`)
```text
=== Head Office Consolidated Daily Closing Report (4 Branches) ===
Rank   Branch           Orders    Revenue (Rs.)    Avg Basket
--------------------------------------------------------------
0      Karachi             120          185,000      1,541.67
1      Lahore              155          370,000      2,387.10
2      Islamabad           190          555,000      2,921.05
3      Peshawar            225          740,000      3,288.89
--------------------------------------------------------------
NATIONAL TOTAL              690        1,850,000
```

### Inter-Branch Clearing Matrix (`07_alltoall_interbranch_settlement.py`, `-n 4`)
```text
[Bank Rank 0] Outgoing (k PKR): [0, 30, 35, 40] (Total Out: 105) | Incoming (k PKR): [0, 45, 65, 85] (Total In: 195) | Net Position: +90k PKR
[Bank Rank 1] Outgoing (k PKR): [45, 0, 55, 60] (Total Out: 160) | Incoming (k PKR): [30, 0, 70, 90] (Total In: 190) | Net Position: +30k PKR
[Bank Rank 2] Outgoing (k PKR): [65, 70, 0, 80] (Total Out: 215) | Incoming (k PKR): [35, 55, 0, 95] (Total In: 185) | Net Position: -30k PKR
[Bank Rank 3] Outgoing (k PKR): [85, 90, 95, 0] (Total Out: 270) | Incoming (k PKR): [40, 60, 80, 0] (Total In: 180) | Net Position: -90k PKR
```

### National Revenue Reduction (`08_reduction_national_revenue_sum.py`, `-n 4`)
```text
=== Headquarters Aggregated Report (4 Regions via MPI.Reduce) ===
  Hour 09:00 | National Total: Rs.   150,000 | Peak Region: Rs.   60,000
  Hour 10:00 | National Total: Rs.   220,000 | Peak Region: Rs.   88,000
  ...
  Hour 16:00 | National Total: Rs.   280,000 | Peak Region: Rs.  112,000
  Grand 8-Hour National Revenue: Rs. 2,800,000
```

### 2D Weather Sensor Grid (`09_virtual_topology_weather_sensor_grid.py`, `-n 4`)
```text
Building 2 x 2 periodic 2D Weather Sensor Grid (using 4/4 processes)...

[Sensor Rank 0 @ (0,0)] Local=28.0C | Neighbors(N=2, S=2, W=1, E=1) | Smoothed Temp=29.08C
[Sensor Rank 1 @ (0,1)] Local=28.9C | Neighbors(N=3, S=3, W=0, E=0) | Smoothed Temp=29.26C
[Sensor Rank 2 @ (1,0)] Local=29.8C | Neighbors(N=0, S=0, W=3, E=3) | Smoothed Temp=29.44C
[Sensor Rank 3 @ (1,1)] Local=30.7C | Neighbors(N=1, S=1, W=2, E=2) | Smoothed Temp=29.62C
```

---

## 💡 Key Takeaways
- **No Shared Memory Needed:** MPI scales seamlessly from multi-core laptops to multi-node supercomputing clusters through explicit message passing.
- **Deadlock Prevention:** Never let two ranks simultaneously block on `recv()` before sending; use asymmetric send/recv order or `comm.sendrecv()`.
- **Uppercase vs Lowercase Methods:** Lowercase (`bcast`, `scatter`, `gather`) serialize arbitrary Python objects via pickle; uppercase (`Alltoall`, `Reduce`) transfer typed NumPy memory buffers directly at near-C speed.
