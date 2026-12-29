"""
Chapter 8 - GPU Computing with PyOpenCL: CPU vs. GPU Profiling Benchmark
Book Reference: Chapter08/PyOpenCL/testApplicationPyopencl.py

Real-World Scenario:
Compares sequential Python CPU evaluation against a hardware-profiled OpenCL
GPU kernel (`cl.command_queue_properties.PROFILING_ENABLE`) on a compute-heavy
10,000-element financial portfolio valuation stress test, verifying numerical
equivalence via `numpy.linalg.norm`.
(Modernized from private `cl._enqueue_read_buffer` to standard `cl.enqueue_copy`.)
"""

import importlib.util
from pathlib import Path
import time
import numpy as np
import numpy.linalg as la
import pyopencl as cl

VECTOR_LEN = 10_000
STRESS_ITERS = 2_000


def _load_device_info():
    mod_path = Path(__file__).resolve().parent / "01_opencl_device_discovery.py"
    spec = importlib.util.spec_from_file_location("opencl_device_discovery", mod_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def benchmark_cpu(asset_a, asset_b):
    result_cpu = np.empty_like(asset_a)
    t0 = time.perf_counter()
    for i in range(VECTOR_LEN):
        val = np.float32(0.0)
        for _ in range(STRESS_ITERS):
            val = asset_a[i] + asset_b[i]
        result_cpu[i] = val
    elapsed = time.perf_counter() - t0
    print(f"CPU Sequential Time       : {elapsed:.4f} s")
    return result_cpu, elapsed


def benchmark_gpu(asset_a, asset_b):
    platform = cl.get_platforms()[0]
    device = platform.get_devices()[0]
    context = cl.Context([device])
    queue = cl.CommandQueue(
        context,
        properties=cl.command_queue_properties.PROFILING_ENABLE,
    )

    mf = cl.mem_flags
    a_buf = cl.Buffer(context, mf.READ_ONLY | mf.COPY_HOST_PTR, hostbuf=asset_a)
    b_buf = cl.Buffer(context, mf.READ_ONLY | mf.COPY_HOST_PTR, hostbuf=asset_b)
    c_buf = cl.Buffer(context, mf.WRITE_ONLY, asset_a.nbytes)

    kernel_src = f"""
    __kernel void stress_sum(__global const float *a,
                             __global const float *b,
                             __global float *c)
    {{
        int i = get_global_id(0);
        float val = 0.0f;
        for (int j = 0; j < {STRESS_ITERS}; j++) {{
            val = a[i] + b[i];
        }}
        c[i] = val;
    }}
    """
    program = cl.Program(context, kernel_src).build()

    t0 = time.perf_counter()
    event = program.stress_sum(queue, asset_a.shape, None, a_buf, b_buf, c_buf)
    event.wait()
    kernel_sec = 1e-9 * (event.profile.end - event.profile.start)

    result_gpu = np.empty_like(asset_a)
    cl.enqueue_copy(queue, result_gpu, c_buf).wait()
    total_gpu_sec = time.perf_counter() - t0

    print(f"OpenCL Kernel Time        : {kernel_sec:.6f} s")
    print(f"OpenCL Total Wall Time    : {total_gpu_sec:.4f} s")
    return result_gpu, total_gpu_sec


if __name__ == "__main__":
    device_info = _load_device_info()
    device_info.print_device_info()

    rng = np.random.default_rng(99)
    a = rng.random(VECTOR_LEN, dtype=np.float32)
    b = rng.random(VECTOR_LEN, dtype=np.float32)

    cpu_res, cpu_time = benchmark_cpu(a, b)
    gpu_res, gpu_time = benchmark_gpu(a, b)

    diff = float(la.norm(cpu_res - gpu_res))
    assert diff < 1e-4, f"CPU/GPU mismatch: {diff}"
    print(f"L2 Norm |CPU - GPU|       : {diff:.8f} (PASSED)")
    print(f"Speedup (CPU / GPU)       : {cpu_time / gpu_time:.2f}x")
