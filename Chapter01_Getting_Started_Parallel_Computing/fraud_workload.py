"""
Chapter 1 - Shared CPU-Bound Workload Module
Book Reference: Chapter01/do_something.py

Real-World Scenario:
Simulates a CPU-intensive Monte Carlo payment fraud risk-scoring batch:
generates `sample_count` randomized transaction risk samples and records them
for downstream actuarial/risk aggregation.
"""

import random


def run_risk_simulation(sample_count, out_list):
    """Populate `out_list` with `sample_count` simulated transaction risk scores."""
    rng = random.Random(42)
    for _ in range(sample_count):
        out_list.append(rng.random())
    return len(out_list)
