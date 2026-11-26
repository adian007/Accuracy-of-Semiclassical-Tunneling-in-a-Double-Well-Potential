"""Exit 1 if any protected file's SHA-256 differs from state/protected.sha256 (created by scripts/freeze.py)."""
import hashlib, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
bad = []
for line in (root / "state/protected.sha256").read_text().splitlines():
    digest, rel = line.split(maxsplit=1)
    p = root / rel
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
        bad.append(rel)
print("PROTECTED OK" if not bad else f"PROTECTED VIOLATION: {bad}")
sys.exit(1 if bad else 0)
