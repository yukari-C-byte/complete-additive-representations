"""Verify the file manifest and the version record using the standard library."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def check():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--strict", action="store_true", help="also reject extra files outside .git")
    args = ap.parse_args()
    files = {}
    for line in (ROOT / "SHA256SUMS").read_text("utf8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([a-zA-Z0-9_./-]+)", line)
        if not match:
            raise SystemExit(f"Invalid manifest entry {line!r}")
        digest, name = match.groups()
        if name in files or name == "SHA256SUMS" or name.startswith(".git/"):
            raise SystemExit(f"Unexpected entry {name}")
        item = ROOT / name
        if (any(part in ("", ".", "..") for part in name.split("/"))
                or item.resolve() != item or not item.is_file()):
            raise SystemExit(f"Missing file or unsafe path {name}")
        if hashlib.sha256(item.read_bytes()).hexdigest() != digest:
            raise SystemExit(f"SHA-256 mismatch for {name}")
        files[name] = digest
    if args.strict:
        disk = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                if p.relative_to(ROOT).parts[0] != ".git" and (p.is_file() or p.is_symlink())}
        extra = disk - files.keys() - {"SHA256SUMS"}
        if extra:
            raise SystemExit(f"Unexpected files {sorted(extra)}")
    if "VERSION.json" not in files:
        raise SystemExit("No version record in manifest")
    version = json.loads((ROOT / "VERSION.json").read_bytes())
    for name in ("manuscript", "source", "bibliography", "theorem_map", "verification"):
        if version[name] not in version["sha256"]:
            raise SystemExit(f"Missing version digest for {name}")
    for name, digest in version["sha256"].items():
        if files.get(name) != digest:
            raise SystemExit(f"Version record mismatch for {name}")
    print(f"{version['tag']} verified {len(files)} files against SHA256SUMS and checked VERSION.json.")


if __name__ == "__main__":
    check()
