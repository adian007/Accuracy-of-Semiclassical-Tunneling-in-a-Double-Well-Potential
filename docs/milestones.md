# Definition of Done (runner stops only when all boxes are ticked AND the Referee writes state/DONE)
- [x] M0 env: `uv sync` OK; HO oracle E_n=n+½ to 1e−12; CI green on windows-latest + ubuntu-latest.
- [x] M1 converged ΔE(S0) for S0∈[2,40] (≥40 points), parity split, rel. error bars from refinement; float64 ≤25, mp beyond.
- [x] M2 semiclassical.py implements §3 formulas; unit tests vs Garg A=ln2 and ZJJ g=0.005/0.007 oracles.
- [x] M3 error plots for LL, Garg and the instanton loop truncations. Report first-entry and persistent-suffix brackets on the sampled range, with uncertainty in S0 and V0/ħω. Separately report verified asymptotic conclusions about global persistence and identify any unresolved global cutoff locations (C008, C015–C021, C028, C029, D013).
- [x] M4 Verifier's independent method agrees on ΔE to ≤1e−6 rel (S0≤25) and ≤1e−4 rel (S0≤40); all M1–M3 claims "verified".
- [x] M5 dynamics: transfer time πħ/ΔE within 1e−3 relative. Tilt: both localized and half-space peak probabilities agree with the converged split-operator reference within 1e−3 absolute across the original scan. The independently verified corrected model may include the tilted doublet and higher states. Preserve the original two-level comparison and its misses (C022, C023, C025, D010).
- [x] M6 paper/main.tex builds; every number traceable to an accepted claim id; Referee sign-off.
