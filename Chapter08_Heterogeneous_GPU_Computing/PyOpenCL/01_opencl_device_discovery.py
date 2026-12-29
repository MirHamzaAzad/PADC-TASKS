"""
Chapter 8 - GPU Computing with PyOpenCL: Heterogeneous Platform & Device Discovery
Book Reference: Chapter08/PyOpenCL/deviceInfoPyopencl.py

Real-World Scenario:
Unlike CUDA (NVIDIA-only), OpenCL runs across NVIDIA GPUs, AMD GPUs, Intel
integrated GPUs, and multi-core CPUs. This diagnostics utility enumerates every
OpenCL platform and compute device along with clock speed, compute units,
local/global memory, and max work-group size.
"""

import pyopencl as cl


def print_device_info():
    print("\n" + "=" * 64)
    print("OpenCL Heterogeneous Platforms & Compute Devices")
    for platform in cl.get_platforms():
        print("=" * 64)
        print(f"Platform Name    : {platform.name}")
        print(f"Platform Vendor  : {platform.vendor}")
        print(f"Platform Version : {platform.version}")
        print(f"Platform Profile : {platform.profile}")

        for device in platform.get_devices():
            print("    " + "-" * 58)
            print(f"    Device Name        : {device.name}")
            print(f"    Device Type        : {cl.device_type.to_string(device.type)}")
            print(f"    Max Clock Speed    : {device.max_clock_frequency} MHz")
            print(f"    Compute Units      : {device.max_compute_units}")
            print(f"    Local Memory       : {device.local_mem_size / 1024.0:.0f} KB")
            print(f"    Constant Memory    : {device.max_constant_buffer_size / 1024.0:.0f} KB")
            print(f"    Global Memory      : {device.global_mem_size / (1024 ** 3):.2f} GB")
            print(f"    Max Buffer Size    : {device.max_mem_alloc_size / (1024 ** 2):.0f} MB")
            print(f"    Max Work Group Size: {device.max_work_group_size}")
    print("=" * 64 + "\n")


if __name__ == "__main__":
    print_device_info()
