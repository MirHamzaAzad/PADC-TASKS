"""
Chapter 8 - GPU Computing with Numba: Parallel CUDA Reduction (`@cuda.reduce`)
Book Reference: Chapter08/Numba/reduceNumba.py

Real-World Scenario:
An e-commerce marketplace processes 10,000 daily order totals (in PKR) and uses
Numba's `@cuda.reduce` parallel tree-reduction kernel on an NVIDIA GPU to
compute the grand daily national revenue in a single GPU reduction pass.

Run on a CUDA-capable GPU:
    python 03_cuda_reduce_daily_sales_total.py
"""

from numba import cuda
import numpy as np


@cuda.reduce
def sum_revenue_gpu(a, b):
    return a + b


def main():
    num_orders = 10_000
    # Deterministic order amounts from Rs. 500 upward (10,000 orders)
    order_totals_pkr = (np.arange(num_orders, dtype=np.int64) + 1) * 50

    print(f"=== Numba CUDA Parallel Reduction ({num_orders:,} Daily E-Commerce Orders) ===")
    print("First 10 order amounts (PKR):", order_totals_pkr[:10].tolist())

    gpu_grand_total = int(sum_revenue_gpu(order_totals_pkr))
    cpu_reference = int(np.sum(order_totals_pkr))

    print(f"GPU CUDA Reduce Total : Rs. {gpu_grand_total:,}")
    print(f"CPU Reference Total   : Rs. {cpu_reference:,}")
    assert gpu_grand_total == cpu_reference, "GPU reduction did not match CPU reference!"
    print("Verification          : EXACT MATCH")


if __name__ == "__main__":
    main()
