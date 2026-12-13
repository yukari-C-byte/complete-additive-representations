"""Run the five finite checks with Python 3.10 or later and the standard library."""
import sys

sys.dont_write_bytecode = True
if not __debug__:
    raise SystemExit("Assertions must be enabled. Run python -B checks/run.py without -O.")
if sys.version_info < (3, 10):
    raise SystemExit("Python 3.10 or later is required.")

from difflib import unified_diff
from pathlib import Path
from subprocess import PIPE, run

HERE = Path(__file__).resolve().parent
CASES = ("reduction", "extrema", "crt", "blocks", "retention")


def replay(name):
    result = run(
        [sys.executable, "-B", "-X", "utf8", name + ".py"],
        cwd=HERE,
        stdout=PIPE,
        encoding="utf-8",
    )
    if result.returncode:
        raise SystemExit(f"{name}.py failed with exit status {result.returncode}.")
    reference = HERE / "expected" / (name + ".txt")
    expected = reference.read_text(encoding="utf-8")
    if result.stdout != expected:
        difference = unified_diff(
            expected.splitlines(keepends=True),
            result.stdout.splitlines(keepends=True),
            fromfile="expected/" + reference.name,
            tofile=name + ".py output",
        )
        sys.stderr.writelines(difference)
        raise SystemExit(f"Output mismatch in {name}.py.")
    print(f"PASS {name}.py ({len(expected.splitlines())} lines matched)")


if __name__ == "__main__":
    for case in CASES:
        replay(case)
    print("All finite checks passed. The asymptotic results rely on the proofs.")
