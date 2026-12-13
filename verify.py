"""Replay the finite examples. Run without Python optimization flags."""
from pathlib import Path
import runpy

if not __debug__:
    raise SystemExit("Run without -O or -OO.")
runpy.run_path(str(Path(__file__).resolve().parent / "checks" / "run.py"),
               run_name="__main__")
