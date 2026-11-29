"""Record the Landau–Lifshitz limiting error and a small-coupling check."""

import hashlib
import json
import platform
import subprocess
from datetime import UTC, datetime
from pathlib import Path

import mpmath as mp
import numpy as np

from dwt.semiclassical import delta_garg_wkb, delta_instanton, delta_ll


COUPLINGS = ("0.001", "0.0001", "0.00001", "0.000001")


def main():
    root = Path(__file__).resolve().parents[1]
    sources = [Path(__file__).resolve(), root / "src" / "dwt" / "semiclassical.py"]
    with mp.workdps(60):
        limit = mp.sqrt(mp.e / mp.pi) - 1
        checks = []
        for coupling in COUPLINGS:
            g = mp.mpf(coupling)
            leading = delta_instanton(g)
            checks.append({
                "g": coupling,
                "garg_wkb_over_leading_instanton": mp.nstr(delta_garg_wkb(g) / leading, 30),
                "ll_relative_to_leading_instanton": mp.nstr(delta_ll(g) / leading - 1, 30),
            })
        record = {
            "metadata": {
                "git_commit": subprocess.check_output(
                    ["git", "rev-parse", "HEAD"], cwd=root, text=True
                ).strip(),
                "includes_uncommitted_changes": bool(subprocess.check_output(
                    ["git", "status", "--porcelain", "--",
                     *(str(path.relative_to(root)) for path in sources)],
                    cwd=root, text=True,
                ).strip()),
                "timestamp_utc": datetime.now(UTC).isoformat(),
                "python": platform.python_version(),
                "numpy": np.__version__,
                "mpmath": mp.__version__,
                "params": {"g": COUPLINGS, "dps": mp.mp.dps},
                "method": "Exact WKB prefactor ratio with leading instanton normalization",
                "source_sha256": {
                    path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                    for path in sources
                },
            },
            "claim": "C009",
            "limit_expression": "sqrt(e/pi) - 1",
            "limiting_relative_error": mp.nstr(limit, 40),
            "limiting_percent_error": mp.nstr(100 * limit, 40),
            "small_coupling_checks": checks,
        }
    output = root / "results" / "processed" / "asymptotic_wkb.json"
    output.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
