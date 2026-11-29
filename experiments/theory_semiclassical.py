"""Reproduce the T005 formula comparisons at the frozen ZJJ2 benchmark."""
import json
import platform
import subprocess
from datetime import UTC, datetime
from pathlib import Path

import mpmath as mp

from dwt import semiclassical as sc


def main():
    root = Path(__file__).resolve().parents[1]
    reference_key = "zjj2_g0.007"
    reference = json.loads(
        (root / "tests" / "golden" / "reference_values.json").read_text(encoding="utf-8")
    )[reference_key]
    with mp.workdps(50):
        g = mp.mpf(reference["g"])
        exact = mp.mpf(reference["dE"])
        instanton = [sc.delta_instanton(g, loops) for loops in (1, 2, 3)]
        ll = sc.delta_ll(g)
        garg = sc.delta_garg_wkb(g)
        action_at_minimum = sc.wkb_action(g, E=0)
        action_at_barrier = sc.wkb_action(mp.mpf("0.0625"))
        assert mp.almosteq(action_at_minimum, 1 / (6 * g))
        assert action_at_barrier == 0
        result = {
            "metadata": {
                "git_commit": subprocess.check_output(
                    ["git", "rev-parse", "HEAD"], cwd=root, text=True
                ).strip(),
                "includes_uncommitted_changes": bool(subprocess.check_output(
                    ["git", "status", "--porcelain", "--", "src/dwt/semiclassical.py",
                     "experiments/theory_semiclassical.py"], cwd=root, text=True
                ).strip()),
                "timestamp_utc": datetime.now(UTC).isoformat(),
                "python": platform.python_version(),
                "mpmath": mp.__version__,
                "params": {"reference_key": reference_key, "g": reference["g"], "dps": mp.mp.dps},
                "method": "ZJJ instanton series and Garg and Landau–Lifshitz WKB",
            },
            "reference_gap": reference["dE"],
            "instanton": [
                {"loops": loops, "gap": mp.nstr(gap, 30),
                 "relative_error": mp.nstr(gap / exact - 1, 20)}
                for loops, gap in enumerate(instanton, start=1)
            ],
            "wkb": {
                "action_at_well_minimum": mp.nstr(action_at_minimum, 30),
                "action_at_barrier_top": mp.nstr(action_at_barrier, 30),
                "ll_gap": mp.nstr(ll, 30),
                "garg_gap": mp.nstr(garg, 30),
                "ll_over_garg": mp.nstr(ll / garg, 30),
                "garg_A": mp.nstr(sc.garg_A_quartic_numeric(), 30),
                "garg_closed_gap": mp.nstr(sc.delta_garg_closed(g), 30),
            },
        }
    output = root / "results" / "processed" / "theory_semiclassical.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
