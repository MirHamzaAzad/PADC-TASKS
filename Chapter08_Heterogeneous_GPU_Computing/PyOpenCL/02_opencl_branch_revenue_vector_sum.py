"""
Chapter 8 - GPU Computing with PyOpenCL: OpenCL C Vector Addition Kernel
Book Reference: Chapter08/PyOpenCL/vectorSumPyopencl.py

Real-World Scenario:
A national retail network aggregates daily Online Sales and In-Store POS Sales
across 100 branches simultaneously on an OpenCL compute device using an OpenCL C
kernel (`combineRevenue`), explicit `cl.Buffer` allocations, and `cl.enqueue_copy`.
"""

import numpy as np
import numpy.linalg as la
import pyopencl as cl

NUM_BRANCHES = 100


def main():
    rng = np.random.default_rng(10)
    online_sales = rng.integers(5000, 50000, size=NUM_BRANCHES, dtype=np.int32)
    instore_sales = rng.integers(8000, 60000, size=NUM_BRANCHES, dtype=np.int32)

    platform = cl.get_platforms()[0]
    device = platform.get_devices()[0]
    context = cl.Context([device])
    queue = cl.CommandQueue(context)

    mf = cl.mem_flags
    online_buf = cl.Buffer(context, mf.READ_ONLY | mf.COPY_HOST_PTR, hostbuf=online_sales)
    instore_buf = cl.Buffer(context, mf.READ_ONLY | mf.COPY_HOST_PTR, hostbuf=instore_sales)
    total_buf = cl.Buffer(context, mf.WRITE_ONLY, online_sales.nbytes)

    program = cl.Program(
        context,
        """
        __kernel void combineRevenue(__global const int *online_g,
                                     __global const int *instore_g,
                                     __global int *total_g)
        {
            int gid = get_global_id(0);
            total_g[gid] = online_g[gid] + instore_g[gid];
        }
        """,
    ).build()

    program.combineRevenue(queue, online_sales.shape, None, online_buf, instore_buf, total_buf)

    total_sales = np.empty_like(online_sales)
    cl.enqueue_copy(queue, total_sales, total_buf)

    expected = online_sales + instore_sales
    assert la.norm(total_sales - expected) < 1e-5

    print("=== PyOpenCL Omnichannel Branch Revenue Combiner (100 Branches) ===")
    print(f"Platform Selected  : {platform.name}")
    print(f"Device Selected    : {device.name}")
    print("First 8 Online     :", online_sales[:8].tolist())
    print("First 8 In-Store   :", instore_sales[:8].tolist())
    print("First 8 Combined   :", total_sales[:8].tolist())
    print(f"National Daily Sum : Rs. {int(np.sum(total_sales)):,}")
    print("L2 Norm Validation : PASSED")


if __name__ == "__main__":
    main()
