"""Compare the saved T006 blind result with the frozen oracle and sinc-DVR."""
import hashlib
import json
from decimal import Decimal, localcontext
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    output_dir = root / "results" / "verification"
    blind_bytes = (output_dir / "T006.json").read_bytes()
    blind = json.loads(blind_bytes)
    reference_key = "zjj2_g0.007"
    oracle = json.loads((root / "tests" / "golden" / "reference_values.json").read_bytes())
    dvr = json.loads((root / "results" / "processed" / "zj_dvr.json").read_bytes())
    case = next(case for case in dvr["cases"] if case["reference_key"] == reference_key)
    with localcontext() as context:
        context.prec = 65
        gap = Decimal(blind["reported"]["splitting"])
        published = Decimal(oracle[reference_key]["dE"])
        cross = Decimal(str(case["parity_history"][-1]["gap"]))
        oracle_error = abs(gap / published - 1)
        cross_error = abs(cross / gap - 1)
        result = {
            "blind_sha256": hashlib.sha256(blind_bytes).hexdigest(),
            "reference_key": reference_key,
            "blind_gap": str(gap),
            "published_gap": str(published),
            "oracle_relative_error": str(oracle_error),
            "oracle_pass": oracle_error < Decimal("1e-8"),
            "dvr_cross_parity_gap": str(cross),
            "dvr_cross_parity_relative_error": str(cross_error),
            "dvr_direct_relative_errors": [
                str(abs(Decimal(str(row["direct_gap"])) / gap - 1))
                for row in case["parity_history"]
            ],
        }
    (output_dir / "T006_comparison.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
