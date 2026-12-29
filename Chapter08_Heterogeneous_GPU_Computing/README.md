# Chapter 8 — Heterogeneous GPU Computing (Numba, PyCUDA & PyOpenCL)

Real-world GPU computing implementations of all **10 Chapter 8** recipes from *Python Parallel Programming Cookbook — Second Edition*, organized across the book's three heterogeneous frameworks:
1. **Numba (`Numba/`)** — Python-native JIT `@guvectorize` and `@cuda.reduce` kernels.
2. **PyCUDA (`PyCUDA/`)** — Direct CUDA C kernels, explicit host/device memory management, and `gpuarray`.
3. **PyOpenCL (`PyOpenCL/`)** — Vendor-neutral heterogeneous compute (NVIDIA, AMD, Intel GPUs & CPUs) with hardware event profiling.

---

## 📂 Structure & Book Recipe Mapping

```text
Chapter08_Heterogeneous_GPU_Computing/
├── requirements.txt
├── Numba/
│   ├── 01_gpu_device_detection.py               # Book: numba_cuda_detection.py
│   ├── 02_matrix_mul_branch_revenue.py          # Book: matMulNumba.py (@guvectorize)
│   └── 03_cuda_reduce_daily_sales_total.py      # Book: reduceNumba.py (@cuda.reduce)
├── PyCUDA/
│   ├── 01_pycuda_device_inspector.py            # Book: dealingWithPycuda.py
│   ├── 02_pycuda_flash_sale_price_kernel.py     # Book: heterogenousPycuda.py (fixes stride bug!)
│   └── 03_pycuda_matrix_mul_demand_forecast.py  # Book: memManagementPycuda.py (gpuarray)
└── PyOpenCL/
    ├── 01_opencl_device_discovery.py            # Book: deviceInfoPyopencl.py
    ├── 02_opencl_branch_revenue_vector_sum.py   # Book: vectorSumPyopencl.py
    ├── 03_opencl_elementwise_order_totals.py    # Book: elementwisePyopencl.py
    └── 04_opencl_cpu_vs_gpu_benchmark.py        # Book: testApplicationPyopencl.py
```

---

## ⚙️ Hardware & Driver Prerequisites

| Framework | Hardware / Driver Needed | Install Command |
| :--- | :--- | :--- |
| **Numba** | CPU for `@guvectorize`; NVIDIA GPU + CUDA Toolkit for `@cuda.reduce` / `cuda.detect()` | `pip install numba numpy` |
| **PyCUDA** | NVIDIA GPU + CUDA Toolkit + C/C++ compiler (`nvcc`) | `pip install pycuda numpy` |
| **PyOpenCL** | Any OpenCL-compatible device (NVIDIA, AMD, Intel GPU, or CPU PoCL ICD) | `pip install pyopencl numpy` |

> **Note:** On machines without a dedicated NVIDIA GPU, you can run `Numba/` and `PyCUDA/` seamlessly in **Google Colab** (with a free T4 GPU runtime) or any CUDA-enabled workstation.

---

## 🚀 How to Run

### 1. Numba
```bash
cd Numba
python 01_gpu_device_detection.py
python 02_matrix_mul_branch_revenue.py
python 03_cuda_reduce_daily_sales_total.py
```

### 2. PyCUDA
```bash
cd PyCUDA
python 01_pycuda_device_inspector.py
python 02_pycuda_flash_sale_price_kernel.py
python 03_pycuda_matrix_mul_demand_forecast.py
```

### 3. PyOpenCL
```bash
cd PyOpenCL
python 01_opencl_device_discovery.py
python 02_opencl_branch_revenue_vector_sum.py
python 03_opencl_elementwise_order_totals.py
python 04_opencl_cpu_vs_gpu_benchmark.py
```

---

## 💡 Key Engineering Improvements Over Book Code
- Fixed the stride bug in `PyCUDA/02_pycuda_flash_sale_price_kernel.py` (`threadIdx.x + threadIdx.y * width` instead of the book's hardcoded `* 4` on a `5x5` matrix).
- Replaced deprecated/private `cl._enqueue_read_buffer` in `PyOpenCL/04_opencl_cpu_vs_gpu_benchmark.py` with public `cl.enqueue_copy`.
- Added strict numerical verification (`np.array_equal`, `np.allclose`, `np.linalg.norm`) comparing GPU results against CPU NumPy baselines in every compute script.
