"""
Chapter 8 - GPU Computing with PyOpenCL: High-Level ElementwiseKernel
Book Reference: Chapter08/PyOpenCL/elementwisePyopencl.py

Real-World Scenario:
An e-commerce checkout batch engine combines Order Subtotals and Shipping Fees
across 100 pending customer orders in parallel on an OpenCL device using
`pyopencl.elementwise.ElementwiseKernel` and `pyopencl.array.to_device`.
"""

import numpy as np
import pyopencl as cl
import pyopencl.array as cl_array
from pyopencl.elementwise import ElementwiseKernel

NUM_ORDERS = 100


def main():
    rng = np.random.default_rng(21)
    context = cl.create_some_context()
    queue = cl.CommandQueue(context)

    subtotals_host = rng.integers(1500, 25000, size=NUM_ORDERS, dtype=np.int32)
    shipping_host = rng.integers(150, 900, size=NUM_ORDERS, dtype=np.int32)

    subtotals_dev = cl_array.to_device(queue, subtotals_host)
    shipping_dev = cl_array.to_device(queue, shipping_host)
    grand_totals_dev = cl_array.empty_like(subtotals_dev)

    compute_order_total = ElementwiseKernel(
        context,
        "int *subtotal, int *shipping, int *total",
        "total[i] = subtotal[i] + shipping[i]",
        "compute_order_total",
    )
    compute_order_total(subtotals_dev, shipping_dev, grand_totals_dev)

    totals_host = grand_totals_dev.get()
    assert np.array_equal(totals_host, subtotals_host + shipping_host)

    print(f"=== PyOpenCL ElementwiseKernel Order Billing ({NUM_ORDERS} Orders) ===")
    print("Sample Subtotals (PKR):", subtotals_host[:8].tolist())
    print("Sample Shipping  (PKR):", shipping_host[:8].tolist())
    print("Sample Totals    (PKR):", totals_host[:8].tolist())
    print(f"Batch Grand Total     : Rs. {int(np.sum(totals_host)):,}")
    print("Verification          : PASSED")


if __name__ == "__main__":
    main()
