# T009 referee package

T007 computes the ground-doublet splitting across the quartic scan. T008 recomputes the same coordinates with an independent parity harmonic-oscillator basis. The ledger carries the new claims as proposed for referee review.

## Reproduction

Run with the existing Python environment and `OMP_NUM_THREADS=4`. Choose a fresh path for a from-scratch DVR run. The default command resumes a saved scan and validates its source and environment fingerprints.

```text
uv run python experiments/run_scan.py
uv run python experiments/plot_scan.py
uv run python -m verify.t008_scan solve --coordinates results/verification/T008_coordinates.json --output results/verification/T008_blind.json
uv run python -m verify.t008_scan compare --scan results/processed/scan_S0.json --blind results/verification/T008_blind.json --output results/verification/T008_comparison.json
uv run pytest -m "not slow" -q
uv run python scripts/check_protected.py
```

For a blind replay, run the solve step in an isolated copy containing only the two verifier modules and the coordinate manifest. Capture its hash before comparison. For a comparison replay using the recorded blind run, keep the recorded artifact and write the comparison to a fresh path. Timestamps make a fresh solve artifact byte-distinct.

| Evidence | SHA-256 |
|---|---|
| `results/processed/scan_S0.json` | `d6f28e0fb5663acc69dc434748d4344ec99dbf4980b9d8c787551729a93914ad` |
| `results/verification/T008_coordinates.json` | `7a0ca7c76abcb135f51dd0a75ebe85b8f8d57d8097202a17710b05adbc7122cb` |
| `results/verification/T008_blind.json` | `956ba8b84577a0a91d64639199de8c8b2f9865cf00e4871c0223a5a460ec956b` |
| `results/verification/T008_comparison.json` | `1d73796972699a7e15caf8cacfa57a071f61753a0ca25428cb5643c20fc85b42` |

## Claims and falsification

The scan command above supports C008, C010, and C015–C020 through `results/processed/scan_S0.json`. The compare command supports C021 through `results/verification/T008_comparison.json`.

| Claim | Evidence in the artifact | What would falsify it |
|---|---|---|
| C008 | One-loop first and persistent threshold brackets and signed error at each endpoint | A converged gap putting either endpoint on the wrong side, a later sampled failure, or a bracket outside the hypothesis tolerance |
| C010 | Method, roundoff indicator and history for the float64 points through the scan cap | A float64 row whose resolution or independent refinement checks fail the requested relative tolerance |
| C015 | Every stored grid, box and applicable working precision refinement | A stored point whose independent changes exceed tolerance or whose reference changes beyond tolerance under adequate further refinement |
| C016 | LL WKB first and persistent sampled brackets | A sign classification reversal at either bracket endpoint or a later sampled failure through the upper bound |
| C017 | Garg WKB threshold brackets and two fixed-energy WKB domain statuses | An incorrect permitted-domain classification, bracket endpoint reversal, or later sampled failure |
| C018 | Matching Garg closed-form and one-loop brackets and approximation values | Different quartic predictions beyond numerical rounding or different threshold classifications |
| C019 | Two-loop lower endpoint qualifies, followed by an exit and a persistent re-entry | A contradictory lower endpoint classification, exit or re-entry witness, or later sampled failure |
| C020 | Three-loop classifications bracket an entry, exit, and persistent re-entry | A sign classification reversal at a stated bracket endpoint or later sampled failure |
| C021 | Blind HO and DVR gaps, their relative differences at each shared coordinate, and the recalculated 5% classifications | A missing required witness, an unconverged point, a converged pair differing beyond tolerance, or a changed cutoff classification |

## Scope and test integrity

- The scan uses `S0 = 1/(6g)`, `V0 = 3*S0/16` and fixed WKB energy `E = 1/2`. The artifact records the exact WKB domain boundary and signed errors. The plot uses absolute errors on a logarithmic axis. The unmeasured part of the initial two-loop entry lies below the scan's lower bound.
- Persistence concerns the sampled suffix through the upper bound. A denser grid can reveal an extra crossing. The LL WKB sampled result and its asymptotic claim C009 have different scopes.
- Both reference methods use finite discretizations. Refinement differences and the HO residuals are numerical convergence evidence. They provide no rigorous enclosure of the continuous spectrum.
- The fast suite and protection check passed before the scan edits. The pre-existing workspace already contained the D003 oracle replacement and its matching manifest. T007 and T008 added scan-focused tests and left protected paths as found. Review the baseline status separately from this run's changes.
- The scan artifacts record local source provenance. The repository runner still needs to commit the producing sources and update the ledger's commit fields. T009 remains open for the referee verdict.
