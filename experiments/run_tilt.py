"""Compare tilted split-operator transfer probabilities with the two-level model."""

from run_dynamics import run_experiment


if __name__ == "__main__":
    raise SystemExit(0 if run_experiment("tilt", include_tilt=True) else 1)
