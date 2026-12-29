"""
Chapter 8 - GPU Computing with PyCUDA: Custom CUDA C Kernel & Host/Device Copies
Book Reference: Chapter08/PyCUDA/heterogenousPycuda.py

Real-World Scenario:
An e-commerce dynamic-pricing engine updates a 5x5 warehouse-by-category price
matrix in parallel on the GPU using a custom CUDA C kernel (`SourceModule`),
allocating VRAM with `cuda.mem_alloc`, transferring with `memcpy_htod`, running
a 5x5 thread block, and reading back with `memcpy_dtoh`.
(Fixes the original book script's stride bug where `threadIdx.y * 4` was used
instead of `threadIdx.y * 5` for a 5x5 matrix!)
"""

import numpy as np
import pycuda.autoinit  # noqa: F401 - initializes CUDA context
import pycuda.driver as cuda
from pycuda.compiler import SourceModule

MATRIX_DIM = 5
DISCOUNT_FACTOR = np.float32(0.85)  # 15% Flash-Sale Discount


def main():
    rng = np.random.default_rng(7)
    prices_cpu = rng.uniform(1000.0, 9000.0, size=(MATRIX_DIM, MATRIX_DIM)).astype(np.float32)

    # Allocate device memory and copy host matrix -> GPU
    prices_gpu = cuda.mem_alloc(prices_cpu.nbytes)
    cuda.memcpy_htod(prices_gpu, prices_cpu)

    mod = SourceModule(
        """
        __global__ void apply_flash_sale(float *prices, float factor, int width)
        {
            int idx = threadIdx.x + threadIdx.y * width;
            prices[idx] *= factor;
        }
        """
    )

    kernel = mod.get_function("apply_flash_sale")
    kernel(prices_gpu, DISCOUNT_FACTOR, np.int32(MATRIX_DIM), block=(MATRIX_DIM, MATRIX_DIM, 1))

    discounted_cpu = np.empty_like(prices_cpu)
    cuda.memcpy_dtoh(discounted_cpu, prices_gpu)

    expected = prices_cpu * DISCOUNT_FACTOR
    assert np.allclose(discounted_cpu, expected, rtol=1e-5)

    print("=== PyCUDA Flash-Sale Price Matrix Kernel (15% Off on 5x5 Grid) ===")
    print("Original Warehouse Prices (PKR):\n", np.round(prices_cpu, 2))
    print("\nDiscounted Prices after GPU Execution (PKR):\n", np.round(discounted_cpu, 2))
    print("\nCPU vs GPU Verification (np.allclose): PASSED")


if __name__ == "__main__":
    main()
