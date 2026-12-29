"""
Chapter 9 - Debugging Recipe 4: Post-Mortem Debugging (`pdb.post_mortem()` / `pdb.pm()`)
Book Reference: Chapter09/pdb/postmortem.py

Real-World Scenario:
When a production billing script crashes mid-batch on a malformed order
(`quantity = 0` causing `ZeroDivisionError`), post-mortem debugging lets an
engineer inspect the exact failing stack frame and local variables *after* the
crash without re-running the entire batch.

Run:
    python 04_postmortem_debugging.py                # Captures & inspects crash frame
    python 04_postmortem_debugging.py --interactive  # Opens live `pdb.post_mortem()`
"""

import pdb
import sys
import traceback


def compute_unit_prices(orders):
    results = []
    for order_id, total_pkr, qty in orders:
        unit_price = total_pkr / qty  # Crashes when qty == 0
        results.append((order_id, round(unit_price, 2)))
    return results


if __name__ == "__main__":
    batch = [
        ("ORD-101", 9000, 3),
        ("ORD-102", 4500, 0),  # Corrupted order record triggering ZeroDivisionError
        ("ORD-103", 6000, 2),
    ]

    try:
        compute_unit_prices(batch)
    except ZeroDivisionError:
        exc_type, exc_val, tb = sys.exc_info()
        print("=== Post-Mortem Crash Inspection ===")
        print(f"Exception Caught : {exc_type.__name__}: {exc_val}")

        # Walk to innermost failing frame to show what `pdb.post_mortem(tb)` inspects
        last_tb = tb
        while last_tb.tb_next is not None:
            last_tb = last_tb.tb_next
        frame_locals = last_tb.tb_frame.f_locals
        print(f"Failing Function : {last_tb.tb_frame.f_code.co_name} (line {last_tb.tb_lineno})")
        print(
            f"Captured Locals  : order_id={frame_locals.get('order_id')!r}, "
            f"total_pkr={frame_locals.get('total_pkr')}, qty={frame_locals.get('qty')}"
        )

        if "--interactive" in sys.argv:
            print("\nOpening interactive post-mortem debugger (`pdb.post_mortem(tb)`)...")
            pdb.post_mortem(tb)
        else:
            print("\nTraceback summary:")
            traceback.print_exception(exc_type, exc_val, tb)
            print("Tip: Re-run with `--interactive` to enter `pdb.post_mortem(tb)` directly.")
