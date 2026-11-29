"""Record full-grid harmonic oscillator convergence for T001."""
import json
import platform
import subprocess
import tomllib
from datetime import UTC, datetime
from pathlib import Path

import mpmath
import numpy as np

from dwt.potentials import harmonic
from dwt.solvers.sinc_dvr import lowest_levels


def main():
    root = Path(__file__).resolve().parents[1]
    config = root / "experiments" / "configs" / "ho_oracle.toml"
    params = tomllib.loads(config.read_text(encoding="utf-8"))
    exact = np.arange(params["levels"]) + 0.5
    rows = []
    for n in params["grid_points"]:
        energies = lowest_levels(harmonic(), params["levels"], params["half_width"], n)
        rows.append({
            "grid_points": n,
            "energies": energies.tolist(),
            "max_absolute_error": float(np.max(np.abs(energies - exact))),
        })

    result = {
        "metadata": {
            "git_commit": subprocess.check_output(
                ["git", "rev-parse", "HEAD"], cwd=root, text=True
            ).strip(),
            "includes_uncommitted_changes": True,
            "timestamp_utc": datetime.now(UTC).isoformat(),
            "python": platform.python_version(),
            "numpy": np.__version__,
            "mpmath": mpmath.__version__,
            "params": params,
            "method": "Float64 full-grid Colbert–Miller sinc-DVR",
        },
        "convergence": rows,
    }
    output = root / "results" / "processed" / "ho_oracle.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
