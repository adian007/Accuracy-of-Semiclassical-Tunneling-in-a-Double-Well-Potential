"""Write SHA-256 digests for the protected files."""
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parents[1]
protected = {root / "tests/test_oracles.py", root / "docs/conventions.md"}
for pattern in ("tests/golden/*", "scripts/*", ".github/**/*"):
    protected.update(path for path in root.glob(pattern) if path.is_file())

manifest = "".join(
    f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(root).as_posix()}\n"
    for path in sorted(protected, key=lambda path: path.relative_to(root).as_posix())
)
(root / "state/protected.sha256").write_bytes(manifest.encode("utf-8"))
