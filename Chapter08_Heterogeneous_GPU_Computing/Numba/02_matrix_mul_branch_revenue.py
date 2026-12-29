"""
Chapter 8 - GPU Computing with Numba: Generalized UFunc Matrix Multiplication
Book Reference: Chapter08/Numba/matMulNumba.py

Real-World Scenario:
A national retail chain multiplies two business matrices using Numba's
`@guvectorize` JIT-compiled kernel:
- Matrix A (6 branches x 4 products): Units sold per product at each city branch
- Matrix B (4 products x 4 quarters): Unit profit (PKR hundreds) per quarter
- Result C = A x B (6 branches x 4 quarters): Quarterly profit per city branch
"""

from numba import guvectorize
import numpy as np


@guvectorize(
    ["void(int64[:,:], int64[:,:], int64[:,:])"],
    "(m,n),(n,p)->(m,p)",
)
def compute_branch_profit_matrix(units_matrix, margin_matrix, profit_matrix):
    m, n = units_matrix.shape
    _, p = margin_matrix.shape
    for i in range(m):
        for j in range(p):
            acc = 0
            for k in range(n):
                acc += units_matrix[i, k] * margin_matrix[k, j]
            profit_matrix[i, j] = acc


def main():
    rng = np.random.default_rng(42)
    branches = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Quetta", "Multan"]

    # Units sold (6 branches x 4 product lines)
    units_sold = rng.integers(10, 60, size=(6, 4), dtype=np.int64)
    # Profit per unit in PKR hundreds (4 product lines x 4 quarters)
    unit_margin = rng.integers(5, 25, size=(4, 4), dtype=np.int64)

    quarterly_profit = compute_branch_profit_matrix(units_sold, unit_margin)
    expected = np.matmul(units_sold, unit_margin)
    assert np.array_equal(quarterly_profit, expected), "Matrix multiplication mismatch!"

    print("=== Numba @guvectorize Retail Quarterly Profit Matrix (A x B = C) ===")
    print("\nMatrix A — Units Sold (6 Branches x 4 Products):\n", units_sold)
    print("\nMatrix B — Unit Margin in 100 PKR (4 Products x 4 Quarters):\n", unit_margin)
    print("\nMatrix C — Quarterly Profit by Branch (100 PKR):")
    print(f"{'Branch':<12} {'Q1':>8} {'Q2':>8} {'Q3':>8} {'Q4':>8}")
    print("-" * 48)
    for idx, city in enumerate(branches):
        row = quarterly_profit[idx]
        print(f"{city:<12} {row[0]:>8,} {row[1]:>8,} {row[2]:>8,} {row[3]:>8,}")
    print("\nVerified identical to NumPy `np.matmul`: True")


if __name__ == "__main__":
    main()
