"""Measure high-precision sinc-DVR refinement against the frozen oracle."""
import json
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from pathlib import Path

import flint
import mpmath as mp
import numpy as np

from dwt.precision import mp_lowest_pair


def main():
    root = Path(__file__).resolve().parents[1]
    config = root / "experiments" / "configs" / "zj_mp_dvr.toml"
    params = tomllib.loads(config.read_text(encoding="utf-8"))
    golden = root / "tests" / "golden" / "reference_values.json"
    reference = json.loads(golden.read_text(encoding="utf-8"))[params["reference_key"]]
    rows = []
    with mp.workdps(max(run["dps"] for run in params["runs"])):
        ref_gap = mp.mpf(reference["dE"])
        for run in params["runs"]:
            even, odd = mp_lowest_pair(params["g"], **run)
            gap = odd - even
            rows.append({
                **run,
                "E_even": mp.nstr(even, 45),
                "E_odd": mp.nstr(odd, 45),
                "gap": mp.nstr(gap, 35),
                "relative_gap_error": mp.nstr(gap / ref_gap - 1, 15),
            })
    result = {
        "metadata": {
            "git_commit": subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip(),
            "includes_uncommitted_changes": bool(subprocess.check_output(
                ["git", "status", "--porcelain", "--", "src/dwt/precision.py", "experiments"],
                cwd=root, text=True,
            ).strip()),
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "mpmath": mp.__version__,
            "python_flint": flint.__version__,
            "params": params,
            "method": "Midpoint parity sinc-DVR with Flint approximate eigensolves",
        },
        "reference_gap": reference["dE"],
        "convergence": rows,
    }
    output = root / "results" / "processed" / "zj_mp_dvr.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
