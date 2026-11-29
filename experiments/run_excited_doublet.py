"""Compare the leading excited-doublet formula with refined DVR and ZJJ II."""

import hashlib
import json
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from pathlib import Path

import flint
import mpmath as mp
import numpy as np

from dwt.precision import mp_parity_pair
from dwt.semiclassical import delta_excited_instanton


def run_cases(params, golden):
    benchmark = golden[params["benchmark_key"]]
    tolerance = mp.mpf(params["reference_rtol"])
    cases = []
    for coupling in params["couplings"]:
        g = mp.mpf(coupling)
        leading = delta_excited_instanton(g, 1)
        last_gap = None
        refinements = []
        for run in params["runs"]:
            options = {name: run[name] for name in ("L", "n", "dps")}
            even, odd = mp_parity_pair(coupling, 1, **options)
            gap = odd - even
            if gap <= 0:
                raise ValueError(f"Nonpositive excited gap at g={coupling}")
            refinements.append({
                **run, "even": mp.nstr(even, 55), "odd": mp.nstr(odd, 55),
                "gap": mp.nstr(gap, 45),
                "relative_gap_change": None if last_gap is None else mp.nstr(abs(last_gap / gap - 1), 22),
            })
            last_gap = gap
        checks = [mp.mpf(row["relative_gap_change"]) for row in refinements[1:]]
        case = {
            "g": coupling, "level": 1, "leading_gap": mp.nstr(leading, 45),
            "dvr_gap": mp.nstr(gap, 45), "signed_leading_relative_error": mp.nstr(leading / gap - 1, 22),
            "normalized_dvr_to_leading_ratio": mp.nstr(gap / leading, 30),
            "converged": all(change <= tolerance for change in checks),
            "refinements": refinements,
        }
        if coupling == params["benchmark_g"]:
            published_even = mp.mpf(benchmark["E_plus_N1"])
            published_odd = mp.mpf(params["benchmark_odd"])
            published_gap = published_odd - published_even
            even_difference = even - published_even
            odd_difference = odd - published_odd
            case["published_benchmark"] = {
                "source": params["benchmark_source"],
                "even": benchmark["E_plus_N1"], "odd": params["benchmark_odd"],
                "gap_from_printed_levels": mp.nstr(published_gap, 40),
                "even_difference": mp.nstr(even_difference, 22),
                "odd_difference": mp.nstr(odd_difference, 22),
                "relative_gap_difference": mp.nstr(abs(gap / published_gap - 1), 22),
                "matches_at_reference_tolerance": max(
                    abs(even_difference), abs(odd_difference), abs(gap - published_gap)
                ) / published_gap <= tolerance,
            }
        cases.append(case)
    return cases


def main():
    root = Path(__file__).resolve().parents[1]
    config = root / "experiments" / "configs" / "excited_doublet.toml"
    oracle = root / "tests" / "golden" / "reference_values.json"
    params = tomllib.loads(config.read_text(encoding="utf-8"))
    golden = json.loads(oracle.read_bytes())
    with mp.workdps(70):
        cases = run_cases(params, golden)
    sources = (
        Path(__file__).resolve(), config, oracle, root / "src" / "dwt" / "semiclassical.py",
        root / "src" / "dwt" / "precision.py",
    )
    record = {
        "metadata": {
            "git_commit": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip(),
            "includes_uncommitted_changes": bool(subprocess.check_output(
                ["git", "status", "--porcelain", "--", *(str(path.relative_to(root)) for path in sources)],
                cwd=root, text=True,
            ).strip()),
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(), "numpy": np.__version__, "mpmath": mp.__version__,
            "python_flint": flint.__version__, "params": params,
            "method": "Leading fixed-index instanton formula and high-precision parity sinc-DVR",
            "source_sha256": {
                path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in sources
            },
        },
        "cases": cases,
    }
    output = root / "results" / "processed" / "excited_doublet.json"
    output.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    published = [row["published_benchmark"] for row in cases if "published_benchmark" in row]
    return bool(published) and all(row["matches_at_reference_tolerance"] for row in published) and all(
        row["converged"] for row in cases
    )


if __name__ == "__main__":
    raise SystemExit(0 if main() else 1)
