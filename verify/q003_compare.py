"""Compare the recorded blind Q003 run after it has been unblinded."""
import hashlib
import json
from decimal import Decimal
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    output_dir = root / "results" / "verification"
    blind_bytes = (output_dir / "Q003.json").read_bytes()
    blind = json.loads(blind_bytes)["reported"]
    dvr_cases = json.loads((root / "results" / "processed" / "zj_dvr.json").read_bytes())["cases"]
    dvr = next(case for case in dvr_cases if case["g"] == 0.08)["parity_history"][-1]
    # Zinn-Justin and Jentschura I, Figure 2.1, checked after the blind run.
    published = {"even": "0.3178513646", "odd": "0.5661147594"}
    tolerance = Decimal("2e-10")
    levels = {}
    for parity, caption in published.items():
        independent = Decimal(blind[f"{parity}_energy"])
        dvr_energy = Decimal(str(dvr[f"E_{parity}"]))
        from_caption = independent - Decimal(caption)
        from_dvr = independent - dvr_energy
        levels[parity] = {
            "blind": str(independent),
            "published": caption,
            "sinc_dvr": str(dvr_energy),
            "blind_minus_published": str(from_caption),
            "blind_minus_sinc_dvr": str(from_dvr),
            "published_within_tolerance": abs(from_caption) < tolerance,
            "sinc_dvr_within_tolerance": abs(from_dvr) < tolerance,
        }
    result = {
        "source": "https://arxiv.org/html/quant-ph/0501136#Ch2.F1",
        "blind_sha256": hashlib.sha256(blind_bytes).hexdigest(),
        "absolute_tolerance": str(tolerance),
        "levels": levels,
    }
    (output_dir / "Q003_comparison.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
