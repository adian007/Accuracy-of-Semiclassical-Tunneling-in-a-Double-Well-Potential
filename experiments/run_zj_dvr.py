"""Compare the float64 parity DVR against the frozen ZJJ levels."""
import json
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from pathlib import Path

import mpmath
import numpy as np

from dwt.potentials import zj_double_well
from dwt.solvers.sinc_dvr import lowest_levels, lowest_pair


def main():
    root = Path(__file__).resolve().parents[1]
    config = root / "experiments" / "configs" / "zj_dvr.toml"
    params = tomllib.loads(config.read_text(encoding="utf-8"))
    golden = root / "tests" / "golden" / "reference_values.json"
    references = json.loads(golden.read_text(encoding="utf-8"))
    cases = []
    for case in params["cases"]:
        ref = references[case["key"]]
        ref_even, ref_odd = float(ref["E_plus"]), float(ref["E_minus"])
        ref_gap = ref_odd - ref_even
        pot = zj_double_well(case["g"])
        even, odd, info = lowest_pair(pot, rtol=params["rtol"], return_info=True)
        for row in info["history"]:
            row["gap_relative_error"] = row["gap"] / ref_gap - 1
            row["direct_gap_relative_error"] = row["direct_gap"] / ref_gap - 1
        full_grid = []
        for L, n in case.get("full_grid", []):
            levels = lowest_levels(pot, 2, L, n)
            full_grid.append({"L": L, "n": n, "levels": levels.tolist()})
        cases.append({
            "g": case["g"],
            "reference_key": case["key"],
            "reference_gap_from_float_levels": ref_gap,
            "reference_gap_from_decimal_string": ref.get("dE"),
            "even_level_error": even - ref_even,
            "odd_level_error": odd - ref_odd,
            "returned_gap_relative_error": (odd - even) / ref_gap - 1,
            "parity_history": info["history"],
            "full_grid_history": full_grid,
        })

    result = {
        "metadata": {
            "git_commit": subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True,
            ).strip(),
            "includes_uncommitted_changes": bool(subprocess.check_output(
                ["git", "status", "--porcelain", "--", "src", "experiments"],
                cwd=root, text=True,
            ).strip()),
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "mpmath": mpmath.__version__,
            "params": params,
            "method": "Float64 parity-split midpoint sinc-DVR with cross-parity gap",
        },
        "cases": cases,
    }
    output = root / "results" / "processed" / "zj_dvr.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
