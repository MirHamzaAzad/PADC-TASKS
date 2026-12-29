"""
Chapter 9 - Debugging Recipe 3: Running Code Under `pdb.run()` from Python
Book Reference: Chapter09/pdb/using_python_interpreter_pdb.py

Real-World Scenario:
Shows how to launch an object method inside Python's debugger programmatically
using `pdb.run(...)`, or run the target processor directly to verify output.

Run:
    python 03_interpreter_pdb_run.py                # Executes non-interactively
    python 03_interpreter_pdb_run.py --interactive  # Launches live `pdb.run(...)`
"""

import importlib.util
from pathlib import Path
import pdb
import sys


def _load_target_module():
    path = Path(__file__).resolve().parent / "01_order_processor_target.py"
    spec = importlib.util.spec_from_file_location("order_processor_target", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


if __name__ == "__main__":
    target_mod = _load_target_module()
    if "--interactive" in sys.argv:
        # Launches (Pdb) stepping through OrderBatchProcessor.process_all()
        pdb.run("target_mod.OrderBatchProcessor([5000, 12500, 9000]).process_all()")
    else:
        print("Non-interactive verification (pass `--interactive` to step through `pdb.run(...)`):\n")
        total = target_mod.OrderBatchProcessor([5000, 12500, 9000]).process_all()
        print(f"Verified result: Rs. {total:,.2f}")
