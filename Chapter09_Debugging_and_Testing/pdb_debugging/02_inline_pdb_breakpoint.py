"""
Chapter 9 - Debugging Recipe 2: Setting Inline Breakpoints with `pdb.set_trace()`
Book Reference: Chapter09/pdb/inside_code_to_debug_pdb.py

Real-World Scenario:
Demonstrates embedding an inline `pdb.set_trace()` breakpoint inside an
e-commerce checkout loop to inspect local variables (`idx`, `subtotal`, `tax`)
at each iteration.

Run:
    python 02_inline_pdb_breakpoint.py                 # Non-interactive trace preview
    python 02_inline_pdb_breakpoint.py --interactive   # Pauses at live pdb prompt!
"""

import pdb
import sys


class CheckoutDebuggerDemo:
    def __init__(self, subtotals, interactive=False):
        self.subtotals = subtotals
        self.interactive = interactive

    def run(self):
        running_total = 0.0
        for idx, subtotal in enumerate(self.subtotals, start=1):
            if self.interactive:
                # Drops into interactive (Pdb) prompt — type `p subtotal`, `n`, or `c`
                pdb.set_trace()
            tax = round(subtotal * 0.17, 2)
            total = subtotal + tax
            running_total += total
            print(f"[Step {idx}] subtotal=Rs. {subtotal:,} | gst=Rs. {tax:,.2f} | total=Rs. {total:,.2f}")
        print(f"Final Running Total: Rs. {running_total:,.2f}")


if __name__ == "__main__":
    interactive_mode = "--interactive" in sys.argv
    if not interactive_mode:
        print("Running in non-interactive preview mode (pass `--interactive` to stop at pdb.set_trace()).\n")
    CheckoutDebuggerDemo([2500, 6000, 11500], interactive=interactive_mode).run()
