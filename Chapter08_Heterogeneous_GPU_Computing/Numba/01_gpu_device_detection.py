"""
Chapter 8 - GPU Computing with Numba: CUDA Hardware & Driver Detection
Book Reference: Chapter08/Numba/numba_cuda_detection.py

Real-World Scenario:
Before dispatching heavy financial or ML workloads to GPU compute nodes, a
pre-flight diagnostics script checks whether CUDA libraries and compatible
NVIDIA GPUs are accessible to Numba.

Run on a CUDA-enabled machine (after `pip install numba`):
    python 01_gpu_device_detection.py
"""

import numba.cuda
import numba.cuda.cudadrv.libs


def main():
    print("=== Pre-Flight GPU Diagnostics (Numba CUDA) ===\n")
    print("1. Checking CUDA driver & runtime libraries:")
    numba.cuda.cudadrv.libs.test()

    print("\n2. Detecting available CUDA GPU devices:")
    numba.cuda.detect()

    if numba.cuda.is_available():
        gpu = numba.cuda.get_current_device()
        print(f"\nActive GPU ready for compute: {gpu.name}")
    else:
        print("\nNo CUDA-capable GPU detected on this host.")


if __name__ == "__main__":
    main()
