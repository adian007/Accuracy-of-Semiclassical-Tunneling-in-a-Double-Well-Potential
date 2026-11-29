"""Plot absolute relative errors from the completed T007 scan."""

import json
from fractions import Fraction
from pathlib import Path

import matplotlib.pyplot as plt


FORMULAS = (
    ("ll", "Landau–Lifshitz WKB", "#75549b", "-"),
    ("garg_wkb", "Garg WKB", "#b24428", "-"),
    ("instanton_1", "One-loop instanton and Garg closed form", "#155883", "-"),
    ("garg_closed", "Garg closed form", "#f4f7fa", (0, (2, 4))),
    ("instanton_2", "Two-loop instanton", "#31734a", "-"),
    ("instanton_3", "Three-loop instanton", "#835918", "-"),
)


def main():
    root = Path(__file__).resolve().parents[1]
    results = root / "results"
    scan = json.loads((results / "processed" / "scan_S0.json").read_text(encoding="utf-8"))
    if scan["status"] != "complete":
        raise ValueError("The scan must finish before plotting.")
    points = scan["points"]
    actions = [point["S0"] for point in points]
    boundary = float(Fraction(8, 3))

    fig, ax = plt.subplots(figsize=(9, 5.2), layout="constrained")
    ax.axvspan(actions[0], boundary, color="#e8e9ed", zorder=0)
    ax.axvline(boundary, color="#5d626c", linestyle=":", label="Fixed-energy WKB boundary")
    ax.axhline(5, color="#323740", linestyle="--", linewidth=1.1, label="5% error")
    for key, label, color, linestyle in FORMULAS:
        errors = [point["approximations"][key]["relative_error"] for point in points]
        percentages = [100 * abs(error) if error else None for error in errors]
        kwargs = {"marker": ".", "markersize": 2.3}
        if key == "garg_closed":
            # The quartic closed form and one-loop predictions coincide.
            label = "_nolegend_"
            kwargs = {"zorder": 3}
        ax.plot(actions, percentages, label=label, color=color, linestyle=linestyle, **kwargs)

    ax.set(
        xlabel=r"Instanton action $S_0/\hbar$",
        ylabel="Absolute relative splitting error (%)",
        xlim=(actions[0], actions[-1]),
        yscale="log",
    )
    ax.grid(axis="y", which="major", color="#dce0e5", linewidth=0.7)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False)

    output = results / "figures"
    output.mkdir(parents=True, exist_ok=True)
    fig.savefig(output / "scan_S0_errors.png", dpi=200)
    fig.savefig(output / "scan_S0_errors.pdf")
    plt.close(fig)


if __name__ == "__main__":
    main()
