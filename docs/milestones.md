# Definition of Done (runner stops only when all boxes are ticked AND the Referee writes state/DONE)
- [ ] M0 env: `uv sync` OK; HO oracle E_n=n+½ to 1e−12; CI green on windows-latest + ubuntu-latest.
- [ ] M1 converged ΔE(S0) for S0∈[2,40] (≥40 points), parity split, rel. error bars from refinement; float64 ≤25, mp beyond.
- [ ] M2 semiclassical.py implements §3 formulas; unit tests vs Garg A=ln2 and ZJJ g=0.005/0.007 oracles.
- [ ] M3 err(S0) plots for LL, Garg, 1/2/3-loop; first-crossing and persistent S0* with uncertainty, in V0/ħω too.
- [ ] M4 Verifier's independent method agrees on ΔE to ≤1e−6 rel (S0≤25) and ≤1e−4 rel (S0≤40); all M1–M3 claims "verified".
- [ ] M5 dynamics: transfer time πħ/ΔE within 1e−3; tilt: transfer amplitude vs b matches two-level formula.
- [ ] M6 paper/main.tex builds; every number traceable to an accepted claim id; Referee sign-off.
