"""
Chapter 8 - GPU Computing with PyCUDA: Querying NVIDIA CUDA Devices
Book Reference: Chapter08/PyCUDA/dealingWithPycuda.py

Real-World Scenario:
A GPU cluster scheduler inspects every NVIDIA graphics card installed on a
compute node (device name, CUDA compute capability, total VRAM) before
assigning deep-learning or financial simulation jobs.

Run on an NVIDIA CUDA machine (with `pycuda` installed):
    python 01_pycuda_device_inspector.py
"""

import pycuda.driver as drv


def main():
    drv.init()
    count = drv.Device.count()
    print(f"=== PyCUDA Hardware Inspector: {count} CUDA Device(s) Found ===")
    for ordinal in range(count):
        dev = drv.Device(ordinal)
        major, minor = dev.compute_capability()
        mem_mb = dev.total_memory() // (1024 * 1024)
        print(f"  Device #{ordinal}: {dev.name()}")
        print(f"    Compute Capability : {major}.{minor}")
        print(f"    Total VRAM         : {mem_mb:,} MB ({dev.total_memory() // 1024:,} KB)")


if __name__ == "__main__":
    main()
