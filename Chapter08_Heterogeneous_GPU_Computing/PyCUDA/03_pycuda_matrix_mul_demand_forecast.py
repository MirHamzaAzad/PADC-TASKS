"""
Chapter 8 - GPU Computing with PyCUDA: High-Level GPUArray Matrix Multiplication
Book Reference: Chapter08/PyCUDA/memManagementPycuda.py

Real-World Scenario:
A Supply-Chain Demand Forecasting service computes regional warehouse stock
requirements by multiplying a 5x5 Store-Traffic Matrix (`A`) with a 5x5
Category-Demand Weight Matrix (`B`) directly on the GPU using `pycuda.gpuarray`
and a templated CUDA C `MatrixMulKernel`, validating results against NumPy.
"""

import numpy as np
import pycuda.autoinit  # noqa: F401 - initializes CUDA context
from pycuda import compiler, gpuarray

MATRIX_SIZE = 5

KERNEL_TEMPLATE = """
__global__ void MatrixMulKernel(float *a, float *b, float *c)
{
    int tx = threadIdx.x;
    int ty = threadIdx.y;
    float acc = 0.0f;
    for (int k = 0; k < %(MATRIX_SIZE)s; ++k) {
        float a_elem = a[ty * %(MATRIX_SIZE)s + k];
        float b_elem = b[k * %(MATRIX_SIZE)s + tx];
        acc += a_elem * b_elem;
    }
    c[ty * %(MATRIX_SIZE)s + tx] = acc;
}
"""


def main():
    rng = np.random.default_rng(12)
    traffic_cpu = rng.uniform(10.0, 50.0, size=(MATRIX_SIZE, MATRIX_SIZE)).astype(np.float32)
    weights_cpu = rng.uniform(0.5, 2.5, size=(MATRIX_SIZE, MATRIX_SIZE)).astype(np.float32)

    forecast_cpu = np.dot(traffic_cpu, weights_cpu)

    # Transfer matrices to GPU using high-level gpuarray abstraction
    a_gpu = gpuarray.to_gpu(traffic_cpu)
    b_gpu = gpuarray.to_gpu(weights_cpu)
    c_gpu = gpuarray.empty((MATRIX_SIZE, MATRIX_SIZE), np.float32)

    mod = compiler.SourceModule(KERNEL_TEMPLATE % {"MATRIX_SIZE": MATRIX_SIZE})
    matmul_kernel = mod.get_function("MatrixMulKernel")
    matmul_kernel(a_gpu, b_gpu, c_gpu, block=(MATRIX_SIZE, MATRIX_SIZE, 1))

    forecast_gpu = c_gpu.get()
    max_diff = float(np.max(np.abs(forecast_cpu - forecast_gpu)))

    print("=== PyCUDA GPUArray Supply-Chain Demand Forecast (5x5 Matrix Multiply) ===")
    print("Store Traffic Matrix A (GPU):\n", np.round(a_gpu.get(), 2))
    print("\nDemand Weights Matrix B (GPU):\n", np.round(b_gpu.get(), 2))
    print("\nForecasted Demand Matrix C = A x B (GPU):\n", np.round(forecast_gpu, 2))
    print(f"\nMax |CPU - GPU| difference : {max_diff:.6f}")
    assert np.allclose(forecast_cpu, forecast_gpu, rtol=1e-4)
    print("Validation (np.allclose)   : PASSED")


if __name__ == "__main__":
    main()
