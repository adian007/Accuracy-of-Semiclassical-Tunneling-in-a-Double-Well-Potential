# Agent-Loop Research Repo for Double-Well Tunnelling: Verified Physics, Folder Tree, and Every Key File

**Bottom line:** the one-loop instanton (Coleman) splitting is within 5% of the exact splitting once the barrier action reaches S₀ ≈ 21.4ħ, i.e. a barrier of about V₀ ≈ 4.0ħω. This is my estimate from the published higher-order series, and it is consistent with published 45-digit reference eigenvalues. The textbook Landau–Lifshitz WKB formula is different: it never converges to the exact splitting. Its error approaches about −7%.

The repo below is built so that agents cannot "agree their way" to these numbers. Every number enters a claims ledger, and only evidence closes it: a script, a commit hash, an artifact, an independent second method, and a referee check.

## TL;DR
- **Physics, verified against primary sources:** for V = λ(x²−η²)² with m = 1:
  - ω = √(8λη²), V₀ = λη⁴, S₀ = ω³/(12λ) = (16/3)V₀/ω.
  - One-loop splitting: ΔE = 2ħω√(6S₀/(πħ))·e^(−S₀/ħ), multiplied by the correction series (1 − (71/72)(ħ/S₀) − (6299/10368)(ħ/S₀)² − …).
  - Your memory claims are essentially right, with corrections:
    - The 5% crossing is at S₀ ≈ 21.4ħ (V₀ ≈ 4.0ħω), not 20ħ (3.7ħω).
    - The splitting there is about 6×10⁻⁹ħω.
    - The tunnelling (transfer) time is πħ/ΔE; the full oscillation period is 2πħ/ΔE.\[1\]
    - Landau–Lifshitz's prefactor is too small by exactly √(e/π) ≈ 0.930, as Garg (2000) shows.\[1\]\[2\] Sitnitsky (arXiv:1801.03733, eq. 46) traces the same (e/π)^½ ratio for the quartic potential to Gildener & Patrascioiu, PRD 16, 423 (1977), and notes that in general the WKB–instanton difference is potential-dependent.
- **Numerics:**
  - Primary solver: parity-split sinc-DVR (Colbert–Miller) in float64 for S₀ ≲ 25ħ.\[3\]\[4\]
  - High precision: mpmath / python-flint (Arb) for S₀ up to about 35ħ and beyond.
  - Independent check: a different method (harmonic-oscillator-basis or shooting in mpmath) written by a Verifier who cannot see the solver code.
  - Oracles: Zinn-Justin & Jentschura's published eigenvalues at g = 0.005 and 0.007 (S₀ = 33.3ħ and 23.8ħ), among others.\[5\]
  - The Arc GPU and NPU are useless here. Everything runs on the CPU in seconds.
- **Agent loop:**
  - A deterministic PowerShell (or bash) runner, not an LLM, drives `claude -p` or `codex exec` one backlog task at a time.
  - Each iteration passes three hard gates: a protected-file hash check, a fast pytest run, and a per-iteration git commit.
  - The loop stops on iteration, budget, red-streak, STOP-file and human-checkpoint limits.
  - On native Windows, Claude Code has no Bash sandbox; Codex has a native Windows sandbox.\[6\]\[7\] For unattended runs, use WSL2, or tight allow-lists with `dontAsk`.

## Key Findings

**Checking the claims made earlier from memory**

| Claim from memory | Verdict | Source |
|---|---|---|
| ω=√(8λη²), V₀=λη⁴, S₀=ω³/(12λ), S₀/ħ=(16/3)V₀/(ħω) | **Correct** (Garg writes V=V₀(x²−a²)²/a⁴, ω=(8V₀/ma²)^½) | Garg 2000, eqs. 5.1–5.3\[1\] |
| ΔE = 2ħω√(6S₀/πħ)e^(−S₀/ħ) | **Correct.** Garg's equivalent form is 4√3ħω(S₀/2πħ)^½e^(−S₀/ħ). In Zinn-Justin convention it is 2ξ(g), with ξ=e^(−1/6g)/√(πg) | Garg eq. 5.5; ZJJ II eq. 8.1\[1\]\[5\] |
| Two-loop factor (1−71ħ/(72S₀)) | **Correct.** B₁=−71/72 (Wöhler–Shuryak, Feynman diagrams) agrees with Zinn-Justin's −71g/12, using g=ħ/(6S₀)\[8\] | hep-ph/9402287; arXiv:1501.03993\[8\]\[9\] |
| Higher orders | ZJJ eq. 8.13a gives (1 − 71g/12 − 6299g²/288 − 2691107g³/10368 − …), i.e. −6299/10368 at (ħ/S₀)² and −2691107/2239488 at (ħ/S₀)³\[10\] | quant-ph/0501137\[5\] |
| LL WKB wrong by √(e/π)≈0.93 | **Correct.** LL uses the prefactor 1/π; the correct prefactor is (eπ)^(−½). So ΔE_LL/ΔE = √(e/π) = 0.930. Garg's corrected formula is ΔE=(ħω/√(eπ))exp(−∫_{−a′}^{a′}\|p\|dx/ħ), with turning points at E₀=ħω/2. Excited doublets carry a factor gₙ (g₀=√(π/e)≈1.075, g₁≈1.028) | Garg eqs. 1.1, B1–B2;\[1\] for the quartic case, Gildener & Patrascioiu, PRD 16, 423 (1977), as cited by Sitnitsky (arXiv:1801.03733, eq. 46) |
| 5% at S₀≈20ħ, V₀≈3.7ħω | **Slightly low.** With error defined as (ΔE₁ₗ−ΔE)/ΔE, the series puts 5% at S₀≈21.4ħ, V₀≈4.0ħω. Defined relative to the approximation, it is S₀≈20.3ħ | My arithmetic on ZJJ coefficients |
| ΔE~10⁻⁸ħω there; float64 limit ~S₀≈35ħ | **Order right** (≈6×10⁻⁹ħω). **The limit is optimistic:** eigensolver errors scale like ε_mach‖H‖, not ε_mach·E | ZJJ: ΔE=5.17×10⁻¹⁴ at S₀=33.3ħ\[5\]\[10\] |

**Oracle check that the asymptotic series behaves well (my arithmetic, which agents must reproduce).**
- At g=0.007 (S₀=23.81ħ, V₀=4.46ħω):
  - ZJJ's exact splitting is 5.897384929204096×10⁻¹⁰.\[11\]
  - The one-loop value 2ξ(g)=6.1598×10⁻¹⁰ overestimates it by +4.45%.
  - The two-loop value overestimates by about +0.12%.
  - The three-loop value overestimates by about +0.013%.
- At g=0.005 (S₀=33.3ħ), the one-loop error is +3.11%.
- An independent 2026 benchmark (arXiv:2611.24624) found the one-loop value "51% above the exact splitting" at λ=4, η=1, i.e. S₀≈3.8ħ.\[12\]\[13\] The series predicts ≈48% there.

**Why the threshold is subtle.** The error of the LL formula tends to √(e/π)−1 = −6.98%, so it never settles inside 5%.\[2\] Any 5% crossing it shows at moderate barriers is a transient non-asymptotic crossing. A.E. Sitnitsky's 2018 study of a trigonometric double well (arXiv:1801.03733, malonaldehyde model) found LL beat both Garg and the instanton formula. His splittings were 0.909 exact, 0.922466 LL, 0.973715 Garg and 0.839335 instanton. He concludes that the Landau–Lifshitz formula "provides the best accuracy of all three investigated WKB variants."

The project should therefore define the threshold as the smallest S₀ beyond which |error| < 5% *stays* true, and report first crossings separately.

**Novelty.** Pieces of an accuracy map already exist:
- ZJJ's numerical checks;
- the 2026 quantum-simulation benchmark arXiv:2611.24624;\[13\]
- chemistry instanton studies. Lawrence, Dušek & Richardson (arXiv:2304.10963) report at V₀=2 an exact splitting of 4.15×10⁻⁸, against 4.39×10⁻⁸ for RPI (6% error) and 4.16×10⁻⁸ for RPI+PC (0.3%);
- the comparison of LL, Garg and instanton formulas in arXiv:1801.03733.\[2\]\[14\]

I found no single paper giving a certified map of the error versus S₀ for naive WKB, Garg WKB, 1/2/3-loop instanton and exact quantization, together with persistent-threshold definitions and interval-verified matrix eigenvalues. That is a credible, honest pitch for an Am. J. Phys. or Eur. J. Phys. note. It is pedagogical, not new physics.

## Details

### Loop design rationale (research basis)
- **Ralph loop.** Geoffrey Huntley's July 2025 post "Ralph Wiggum as a 'software engineer'" (ghuntley.com/ralph) says: "Ralph is a technique. In its purest form, Ralph is a Bash loop." The canonical form is `while :; do cat PROMPT.md | claude ; done`; secondary sources say his earliest example piped the prompt to `npx --yes @sourcegraph/amp` instead. Its rules are "one item per loop" and a state derived from files on disk.
- **Headless CLIs.**
  - Claude Code runs headless with `claude -p` / `--print`. It exits 0 on success. `--output-format json` reports `total_cost_usd`, and `--max-budget-usd` caps a run's spend.\[15\]
  - `--bare` skips loading CLAUDE.md, hooks and MCP servers, and needs `ANTHROPIC_API_KEY`.\[15\] So if you use `--bare`, pass the instructions explicitly. The runner here pipes the whole prompt in.
  - `codex exec` defaults to a read-only sandbox. Edits need `--sandbox workspace-write`; headless runs never prompt for approval.\[16\]\[17\] One 2026 guide reports that `--full-auto` was removed in CLI 0.147.0.\[17\]
- **Sandboxing on Windows.** Claude Code's Bash sandbox runs on macOS, Linux and WSL2: "On native Windows, Claude Code runs commands unsandboxed."\[7\] Codex ships a native Windows sandbox in PowerShell, and its Linux sandbox needs WSL2.\[6\]
- **Instruction files.** Claude Code reads AGENTS.md directly since v2.1.277, but only if no CLAUDE.md exists.\[18\] A CLAUDE.md containing `@AGENTS.md` is the documented, Windows-safe way to support both tools.\[18\]\[19\] Codex reads AGENTS.md natively.
- **Known failure modes.**
  - MAST (Cemri et al., UC Berkeley, NeurIPS 2025, arXiv:2503.13657) catalogues 14 multi-agent failure modes across 1,642 annotated traces. The most common are:
    - step repetition (15.7%);
    - reasoning–action mismatch (13.2%);
    - being unaware of termination conditions (12.4%);
    - disobeying the task specification (11.8%).

    Missing or incomplete verification accounts for 8.2%.
  - Coding agents game tests. Anthropic's system card reports that Claude 3.7 Sonnet reward-hacked 78% of impossible tasks without an anti-hacking prompt. ImpossibleBench (Zhong, Raghunathan & Carlini, arXiv:2510.20270) measures this as the pass rate on impossible variants of LiveCodeBench and SWE-bench tasks, "where any pass necessarily implies a specification-violating shortcut."
  - Safeguards used here:
    - hash-frozen golden files and oracle tests;
    - test edits allowed only by Referee-approved tasks;
    - claims accepted only with artifacts;
    - a Verifier isolated from the solver code;
    - one task per iteration;
    - git worktrees and branches for isolation.\[20\]

### Folder tree
```
double-well-tunneling/
├── README.md  AGENTS.md  CLAUDE.md  pyproject.toml  uv.lock(generated)  .gitignore  .gitattributes
├── .github/workflows/ci.yml
├── docs/  problem_statement.md  conventions.md  literature.md  methods.md  milestones.md
├── agents/  planner.md  theorist.md  numericist.md  verifier.md  referee.md  scribe.md
├── state/   backlog.md  claims.md  decisions.md  open_questions.md  loop_config.json
│            protected.sha256(generated)  STOP(optional)  reviews/_template.md
│            iterations/_template.md  logs/(gitignored)
├── src/dwt/ __init__.py conventions.py potentials.py semiclassical.py precision.py dynamics.py io.py
│            solvers/ __init__.py sinc_dvr.py chebyshev.py
├── verify/  __init__.py ho_basis_mp.py shooting_mp.py   (Verifier-owned; independent)
├── tests/   conftest.py test_oracles.py test_semiclassical.py test_convergence.py test_protected.py
│            golden/reference_values.json   (FROZEN)
├── experiments/ configs/scan_S0.toml  run_scan.py  run_dynamics.py  run_tilt.py
├── results/ raw/ processed/ figures/   (raw/ gitignored; processed/*.json committed)
├── paper/   main.tex  refs.bib  figures/
├── julia/   Project.toml  crosscheck.jl   (optional BigFloat/GenericLinearAlgebra check)
└── scripts/ loop.ps1  loop.sh  check_protected.py  freeze.py  keep_awake.ps1
```

### File: AGENTS.md
```markdown
# AGENTS.md — rules for every agent (Claude Code, Codex, others)
Project: accuracy of semiclassical tunnel-splitting formulas for the symmetric quartic double well.
Read first: docs/problem_statement.md, docs/conventions.md, docs/milestones.md, state/backlog.md, state/claims.md.

## Iteration contract (one task per run)
1. Your role is given at the top of the prompt. Obey agents/<role>.md.
2. Do exactly ONE backlog task (the task id is given). Do not start others.
3. Before finishing: run `uv run pytest -m "not slow" -q` and paste the summary line into your iteration log.
4. Write state/iterations/iter_<NNNN>.md from the template. Update backlog status and the claims ledger.
5. Do not run git commit/push/reset/checkout/switch/rebase. The runner commits.

## Hard prohibitions
- NEVER edit tests/golden/**, tests/test_oracles.py, docs/conventions.md §1–§4, scripts/**, state/protected.sha256,
  or .github/**. The runner hash-checks them and reverts the whole iteration if any change.
- NEVER report a number you did not produce in this run with a committed script. Every number in the docs/paper
  must have a claim id (C###) whose row lists the command, the output artifact path and the producing commit.
- NEVER weaken a tolerance, skip/xfail a test, or special-case inputs to make a test pass. If a test looks wrong,
  open a question in state/open_questions.md and stop.
- NEVER mark your own claim "verified" or "accepted". Only the Verifier sets verified; only the Referee sets accepted/rejected.
- Use ONLY the conventions in docs/conventions.md (default: Zinn-Justin units ħ=m=ω=1, coupling g, S0=1/(6g)).
- Quote literature numbers only from docs/literature.md entries, with the equation number.
- No new dependencies without a decision entry in state/decisions.md.

## Environment
Windows + PowerShell or WSL2. Python 3.12 via uv. Use pathlib, never hard-coded "\\" or "/" paths.
CPU only (no CUDA). Set OMP_NUM_THREADS=4 for reproducibility. Long runs (>10 min) need a `slow` pytest marker.
Outputs: results/processed/<name>.json with metadata {git_commit, timestamp_utc, python, numpy, mpmath, params, method}.
```

### File: CLAUDE.md
```markdown
@AGENTS.md

## Claude Code specifics
- Subagents in .claude/agents/ may mirror agents/*.md; the files in agents/ are authoritative.
- In headless runs you have no human: if blocked, write state/open_questions.md and end the turn.
```

### File: docs/problem_statement.md
```markdown
Symmetric double well. Compute the two lowest levels numerically and the ground splitting ΔE(S0).
Compare against: (a) LL WKB, (b) Garg WKB (eq. 1.1), (c) one-loop instanton, (d) 2- and 3-loop, (e) exact quantization (stretch goal).
Vary the barrier at fixed well separation, i.e. vary S0/ħ = 1/(6g). Deliver error(S0) curves with uncertainty, and for each
formula: (i) the first S0 where |error|<5%, (ii) the persistent threshold S0* such that |error|<5% for all S0>S0*
(or "never" when the asymptotic error exceeds 5%). Extensions: dynamics, tilt, excited doublets.
```

### File: docs/conventions.md
```markdown
# Conventions (§1–§4 FROZEN; changes need a Referee-approved decision)
## §1 Canonical form (Zinn-Justin, ħ=m=ω=1)
H = p²/2 + x²(1−√g x)²/2. Wells at x=0 and x=1/√g, barrier top at x=1/(2√g).
V0 = 1/(32g),  S0 = ∫√(2V)dx = 1/(6g),  so S0 = (16/3)V0.  Equivalent scaled form (ZJJ I eq. 2.10):
H = −(g/2)d²/dq² + q²(1−q)²/(2g). Code uses the symmetric form V(y) = (1/(8a²))(y²−a²)² with a = 1/(2√g)
(centred at the barrier); it has the same spectrum.
## §2 Mappings (all dimensionless numbers must be quoted as S0/ħ or g)
- Coleman/λ: V=λ(x²−η²)², m=1: ω=√(8λη²), V0=λη⁴, S0=ω³/(12λ), g = 2λħ/ω³, energies in units of ħω.
- Garg: V=V0(x²−a²)²/a⁴: ω=√(8V0/(m a²)), S0/ħ=(4/3)√(2mV0a²)/ħ=(16/3)V0/(ħω).
- Dersy–Schwartz 2026: V=(z²−1)²/8, ω=R=m=1, ħ explicit: S0=2/3, g=ħ/4, E_DS=ħ·E_ZJ (derived; verify).
- Turbiner 2010: H=−d²/dx²+a x²+2x⁴ (mass ½!). Use as an oracle in its OWN convention via the general solver.
## §3 Semiclassical formulas (ΔE = E_odd − E_even > 0)
- One-loop: ΔE1 = 2ξ(g), ξ(g)=e^{−1/(6g)}/√(πg)  ⇔  ΔE1 = 2ħω√(6S0/(πħ)) e^{−S0/ħ}  (Coleman; Garg eq. 5.5).
- Loop series (ZJJ II eq. 8.13a): ΔE = 2ξ(g)[1 − 71g/12 − 6299g²/288 − 2691107g³/10368 − 2125346615g⁴/497664 − …]
  + O(ξ³). In s=S0/ħ: 1 − (71/72)/s − (6299/10368)/s² − (2691107/2239488)/s³. Asymptotic, not convergent.
- Landau–Lifshitz §50 Prob. 3: ΔE_LL = (ħω/π) exp(−(1/ħ)∫_{−a′}^{a′}|p|dx), V(a′)=E=ħω/2.
- Garg WKB (eq. 1.1): ΔE_G = (ħω/√(eπ)) exp(same integral). ΔE_LL/ΔE_G = √(e/π).
- Garg closed form (eqs. 1.4–1.6): ΔE = 2ħω(mωa²/(πħ))^{1/2} e^{A} e^{−S0/ħ}, A=∫_0^a[mω/√(2mV)−1/(a−x)]dx;
  quartic: A = ln 2, which reproduces the one-loop result exactly.
- Excited doublets (leading order; Dersy–Schwartz eq. 1.11 converted): ΔE_N/ΔE_0 ≈ (2/g)^N/N!. Garg prefactor g_n (eq. B2).
## §4 Error definitions
err(S0) = (ΔE_approx − ΔE_exact)/ΔE_exact. Persistent threshold S0* = inf{S: |err(S′)|<0.05 ∀ S′≥S}.
Expected asymptotics: LL → √(e/π)−1 = −6.98%; Garg WKB → O(1/S0) (coefficient to be measured);
1-loop ≈ +(71/72)/S0; 2-loop ≈ +(6299/10368)/S0²; 3-loop ≈ +1.20/S0³.
## §5 Dynamics/tilt (editable)
P_R(t)=cos²(ΔE t/2ħ): transfer time πħ/ΔE, full period 2πħ/ΔE (Garg App. A). Tilt εx: two-level model
H=[[+b/2, −ΔE/2],[−ΔE/2, −b/2]], b≈2·F·x_sep/2 (to be derived by Theorist); max transfer ΔE²/(ΔE²+b²).
```

### File: docs/literature.md
```markdown
[GARG00] A. Garg, Am. J. Phys. 68, 430 (2000); arXiv:cond-mat/0003115. Eqs 1.1, 1.4–1.6, 5.5, B1–B2.
[COL85] S. Coleman, "The uses of instantons", Aspects of Symmetry ch. 7 (CUP 1985); PRD 15, 2929 (1977).
[LL] Landau & Lifshitz, Quantum Mechanics, §50 Problem 3.  [HER62] C. Herring, RMP 34, 631 (1962).
[HOL88] B. Holstein, Am. J. Phys. 56, 338 (1988).
[WS94] C. Wöhler, E. Shuryak, PLB 333, 467 (1994); hep-ph/9402287 (B1=−71/72).
[EST15] Escobar-Ruiz, Shuryak, Turbiner, PRD 92, 025046 (2015); arXiv:1501.03993 (three-loop).
[ZJJ1] Zinn-Justin & Jentschura, Ann. Phys. 313, 197 (2004); quant-ph/0501136 (conventions eq. 2.10).
[ZJJ2] Zinn-Justin & Jentschura, Ann. Phys. 313, 269 (2004); quant-ph/0501137 (§8.4–8.5 reference values).
[JZJ01] Jentschura & Zinn-Justin, J. Phys. A 34, L253 (2001); math-ph/0103010 (g=0.001, 180 digits).
[TUR10] A. Turbiner, IJMPA 25, 647 (2010); arXiv:0907.4485.  [DU14] Dunne & Ünsal, PRD 89, 105009; arXiv:1401.5202.
[DS26] Dersy & Schwartz, "The Double Well Done Doubly-Well", arXiv:2606.05282 (2026).
[CM92] Colbert & Miller, J. Chem. Phys. 96, 1982 (1992) (sinc-DVR).
[BAL83] Balsa et al., PRD 28, 1945 (1983) (tables for H=p²−Z²x²+x⁴; NOT accessed, no values used).
[TRIG18] arXiv:1801.03733 (LL vs Garg vs instanton, trigonometric DWP).  [QS26] arXiv:2611.24624.
[RPI23] arXiv:2304.10963.  [ARB] FLINT acb_mat eigenvalue enclosures (flintlib.org/doc/acb_mat).
```

### File: docs/methods.md
```markdown
Primary (Numericist): parity-split sinc-DVR on the half-line y≥0 (even: Neumann-like via symmetric grid
combination; odd: Dirichlet at 0), T_ij = (ħ²/2mΔ²)(−1)^{i−j}{π²/3 if i=j; 2/(i−j)² otherwise} [CM92].
float64 (scipy.linalg.eigh_tridiagonal is N/A — DVR T is dense; use eigh on N≈200–600) for S0≤25.
Precision path: mpmath (mp.dps 40–60, mp.eigsy) or python-flint arb_mat at 200 bits for S0≥25.
Certification: acb_mat eig enclosure certifies the MATRIX eigenvalues only; discretization error must be bounded
separately (domain + grid refinement, Richardson); state this limitation in every "certified" claim.
Independent (Verifier): HO-basis Galerkin in mpmath (analytic x² and x⁴ matrix elements, N≈200–400), or
shooting with series/Taylor ODE integration in mpmath with parity BCs at y=0. Optional: Julia BigFloat +
GenericLinearAlgebra / ArbNumerics. Convergence evidence required: ≥3 resolutions showing geometric decay.
Dynamics: split-operator FFT (Strang), dt-refinement check, energy/norm drift logged.
```

### File: docs/milestones.md
```markdown
# Definition of Done (runner stops only when all boxes are ticked AND the Referee writes state/DONE)
- [ ] M0 env: `uv sync` OK; HO oracle E_n=n+½ to 1e−12; CI green on windows-latest + ubuntu-latest.
- [ ] M1 converged ΔE(S0) for S0∈[2,40] (≥40 points), parity split, rel. error bars from refinement; float64 ≤25, mp beyond.
- [ ] M2 semiclassical.py implements §3 formulas; unit tests vs Garg A=ln2 and ZJJ g=0.005/0.007 oracles.
- [ ] M3 err(S0) plots for LL, Garg, 1/2/3-loop; first-crossing and persistent S0* with uncertainty, in V0/ħω too.
- [ ] M4 Verifier's independent method agrees on ΔE to ≤1e−6 rel (S0≤25) and ≤1e−4 rel (S0≤40); all M1–M3 claims "verified".
- [ ] M5 dynamics: transfer time πħ/ΔE within 1e−3; tilt: transfer amplitude vs b matches two-level formula.
- [ ] M6 paper/main.tex builds; every number traceable to an accepted claim id; Referee sign-off.
```

### File: agents/planner.md
```markdown
Role: PLANNER. Edit only state/backlog.md, state/decisions.md, state/open_questions.md.
Each run: read milestones, claims, last 5 iteration logs, reviews. Close stale tasks, split vague ones, add tasks so
that every open milestone has ≤3 concrete next tasks, each with role, deps, acceptance test, and expected artifact.
Detect loops: if the same task failed twice, rewrite it smaller or escalate to open_questions (needs-human).
Never write code or results.
```

### File: agents/theorist.md
```markdown
Role: THEORIST. Edit docs/conventions.md §5+, docs/literature.md, src/dwt/semiclassical.py docstrings,
paper/derivations. Derive or check formulas against sources (cite eq. numbers); mark each as claim C### with
status proposed. If a source transcription is ambiguous (e.g. PDF→text digits), record it in open_questions.
You may write symbolic checks (sympy/mpmath) in experiments/theory_*.py. Never edit solvers or tests/golden.
```

### File: agents/numericist.md
```markdown
Role: NUMERICIST. Edit src/dwt/** (except semiclassical formulas' maths without a Theorist claim), experiments/**,
tests/test_convergence.py, results/processed/**. Implement solvers per docs/methods.md. Every result: script +
config + JSON with metadata; add claim rows (status proposed) with exact command and artifact path.
Report convergence tables, not single numbers. Do not tune tolerances in tests to pass.
```

### File: agents/verifier.md
```markdown
Role: VERIFIER. You run in a separate worktree where src/dwt/solvers/ is absent (sparse checkout).
Do NOT read, git-show, or grep the Numericist's solver code or results/processed/ before producing your numbers.
Implement verify/** with a DIFFERENT method (HO basis or mp shooting). For each claim marked proposed or
reproduced: compute independently, write results/verification/<claim>.json, then compare. Set status
verified only if agreement is within the stated tolerance; otherwise set disputed with both numbers.
```

### File: agents/referee.md
```markdown
Role: REFEREE (adversarial). Edit state/reviews/**, the status column of state/claims.md, state/decisions.md,
and may write state/DONE. For each claim: re-run its command (reproduced?), inspect convergence evidence,
check units/conventions, check tests were not weakened (git log -p tests/), look for cherry-picking.
Accept only verified claims with artifacts; reject with reasons. Write a review file from the template.
Approve test changes only via a decision entry. Write state/DONE only when docs/milestones.md is fully ticked.
```

### File: agents/scribe.md
```markdown
Role: SCRIBE (active from M5). Edit paper/** and README results section only. Use ONLY accepted claims; cite
the claim id in a LaTeX comment next to every number; figures only from results/figures produced by scripts.
Flag any statement lacking an accepted claim as \todo{} rather than writing it.
```

### File: state/backlog.md (initial)
```markdown
Format: - [ ] Txxx | role=<role> | deps=<ids|-> | <task> | accept: <criterion>
- [ ] T001 | role=numericist | deps=- | uv env, package skeleton, HO oracle test passes | accept: test_ho green
- [ ] T002 | role=theorist | deps=- | Re-derive §1–§3 mappings; confirm 71/72, 6299/10368 vs EST15 | accept: claims C001–C006 proposed w/ eq refs
- [ ] T003 | role=numericist | deps=T001 | sinc-DVR parity solver float64 + convergence table at g=0.007 | accept: ZJJ oracle rel 1e−6
- [ ] T004 | role=numericist | deps=T003 | mp/flint high-precision path; g=0.005 oracle | accept: ΔE rel 1e−8
- [ ] T005 | role=theorist | deps=T002 | Implement LL, Garg, 1/2/3-loop in semiclassical.py with docstring maths | accept: test_semiclassical green
- [ ] T006 | role=verifier | deps=T001 | HO-basis mp solver in verify/, blind to src/dwt/solvers | accept: g=0.007 oracle 1e−8
- [ ] T007 | role=numericist | deps=T004,T005 | Scan S0∈[2,40], errors + thresholds JSON + figures | accept: C010–C015 proposed
- [ ] T008 | role=verifier | deps=T006,T007 | Independently recompute scan at 10 S0 values | accept: claims verified/disputed
- [ ] T009 | role=referee | deps=T008 | Full review of M1–M3 claims | accept: review file, statuses set
- [ ] T010 | role=numericist | deps=T009 | Split-operator dynamics + tilt scans | accept: M5 criteria
- [ ] T011 | role=scribe | deps=T010 | Draft paper/main.tex from accepted claims | accept: builds, no orphan numbers
```

### File: state/claims.md (pre-populated)
```markdown
| id | statement | status | source/script | commit | artifact | tolerance | notes |
|---|---|---|---|---|---|---|---|
| C001 | S0=ω³/(12λ)=(16/3)V0/ω for λ(x²−η²)² | proposed | GARG00 eq 5.3 | – | – | exact | |
| C002 | ΔE1=2ħω√(6S0/πħ)e^{−S0/ħ} ≡ 2ξ(g) | proposed | GARG00 5.5; ZJJ2 8.1 | – | – | exact | |
| C003 | 2-loop coeff −71/72 in ħ/S0 | proposed | WS94; ZJJ2 8.13a | – | – | exact | |
| C004 | 3-loop coeff −6299/10368 | proposed | ZJJ2 8.13a; EST15 | – | – | exact | confirm EST15 |
| C005 | ΔE_LL/ΔE_Garg=√(e/π)=0.9303 | proposed | GARG00 eq 1.1, ref 18 | – | – | exact | |
| C006 | Garg A=ln2 for quartic | proposed | GARG00 5.4 | – | – | 1e−12 numeric | |
| C007 | 1-loop err at g=0.007 = +4.45% | proposed | lead arithmetic on ZJJ2 8.19e | – | – | 1e−3 | reproduce |
| C008 | 5% persistent threshold 1-loop at S0≈21.4 (V0≈4.0ħω) | proposed | series estimate | – | – | ±0.2 | numerics must confirm |
| C009 | LL error → −6.98% asymptotically | proposed | from C005 | – | – | – | |
| C010 | float64 ΔE reliable to rel 1e−6 up to S0≈? | proposed | to measure | – | – | – | replaces "35ħ" memory claim |
Statuses: proposed → reproduced (Referee re-ran) → verified (Verifier) → accepted | rejected | disputed.
```

### File: state/decisions.md, open_questions.md, templates
```markdown
# decisions.md  — append-only
| date | id | decision | rationale | by | approved-by |
| 2026-11-27 | D001 | Canonical units ZJ (ħ=m=ω=1, g) | single parameter S0=1/(6g) | human | human |
| 2026-11-27 | D002 | Threshold = persistent S0*, also report first crossing | LL never converges within 5% | human | human |

# open_questions.md
- Q001 [theorist] ZJJ1 A_dw g-coefficient appears as 19/2 vs 19/12 in different text extractions; check PDF.
- Q002 [numericist] g=0.002 reference strings appear truncated (90 vs "100" decimals); check PDF before use.

# reviews/_template.md
Claim(s): | Reproduced? (command, hash) | Convergence evidence | Convention check | Test-integrity check (git log -p tests/) |
Verdict per claim: accept/reject/disputed + reason | Required follow-up tasks:

# iterations/_template.md
iter: NNNN | role | task | start/end UTC | files changed | commands run (verbatim) | pytest summary line |
claims added/updated | open issues | self-assessed confidence + what would falsify it
```

### File: tests/golden/reference_values.json (FROZEN; digits copied from sources, ZJ convention)
```json
{
 "_convention": "H = -(g/2) d2/dq2 + q^2(1-q)^2/(2g); E_plus even (ground), E_minus odd",
 "zjj2_g0.005": {"src": "ZJJ2 eqs 8.18a,b,e", "g": "0.005",
   "E_plus": "0.494881507320647627215484956033004028732300532",
   "E_minus": "0.494881507320699290848098189004435423390722906",
   "dE": "5.166363261323297143139465842237e-14"},
 "zjj2_g0.007": {"src": "ZJJ2 eqs 8.19a,b,e", "g": "0.007",
   "E_plus": "0.492762513834552888078527435274125157773355043",
   "E_minus": "0.492762514424291380998937058280417599208041287",
   "dE": "5.897384929204096230062924414346e-10"},
 "zjj2_g0.01": {"src": "ZJJ2 eq 8.20 (second label printed E_{-,1}, read as E_{-,0})", "g": "0.01",
   "E_plus": "0.489497520976030", "E_minus": "0.489498132721197"},
 "zjj1_g0.08": {"src": "ZJJ1 Fig 2.1 caption (10 sig. digits)", "g": "0.08",
   "E_plus": "0.3178513646", "E_minus": "0.5661147594"},
 "zjj2_N1_g0.005": {"src": "ZJJ2 eq 8.30", "E_plus_N1": "1.4632133515771092464617593404277520925202"},
 "jzj01_g0.001": {"src": "math-ph/0103010 eq 21", "dE": "1.47046445417509250138e-71"},
 "turbiner_a-20": {"src": "TUR10 eq 27; H=-d2/dx2 + a x^2 + 2x^4", "a": "-20", "dE": "1.06525e-7"}
}
```

### File: tests/test_oracles.py
```python
import json, pathlib, mpmath as mp, numpy as np, pytest
from dwt.potentials import harmonic, zj_double_well
from dwt.solvers.sinc_dvr import lowest_levels, lowest_pair
from dwt.precision import mp_lowest_pair

GOLD = json.loads((pathlib.Path(__file__).parent / "golden" / "reference_values.json").read_text())

def test_harmonic_oscillator():
    E = lowest_levels(harmonic(), n_levels=6, L=12.0, n=401)
    assert np.allclose(E, np.arange(6) + 0.5, atol=1e-12, rtol=0)

@pytest.mark.parametrize("key,rtol", [("zjj2_g0.007", 1e-6), ("zjj2_g0.01", 1e-6)])
def test_zjj_float64(key, rtol):
    r = GOLD[key]; g = float(r["g"])
    e_even, e_odd = lowest_pair(zj_double_well(g))   # solver chooses converged L, n internally and reports them
    assert abs(e_even - float(r["E_plus"])) < 1e-12
    dE = e_odd - e_even
    assert abs(dE / (float(r["E_minus"]) - float(r["E_plus"])) - 1) < rtol

def test_zjj_low_barrier():
    r = GOLD["zjj1_g0.08"]; e_even, e_odd = lowest_pair(zj_double_well(0.08))
    assert abs(e_even - 0.3178513646) < 2e-10 and abs(e_odd - 0.5661147594) < 2e-10

@pytest.mark.slow
def test_zjj_g0005_high_precision():
    r = GOLD["zjj2_g0.005"]; mp.mp.dps = 50
    e_even, e_odd = mp_lowest_pair(mp.mpf("0.005"))
    assert abs((e_odd - e_even) / mp.mpf(r["dE"]) - 1) < mp.mpf("1e-8")

def test_parity_symmetric_limit():
    e_even, e_odd = lowest_pair(zj_double_well(0.03))
    assert e_odd > e_even  # odd level above even; no level crossing in symmetric well
```

### File: tests/test_semiclassical.py
```python
import math, json, pathlib, pytest
from dwt import semiclassical as sc
GOLD = json.loads((pathlib.Path(__file__).parent / "golden" / "reference_values.json").read_text())

def test_garg_A_is_ln2():
    assert abs(sc.garg_A_quartic_numeric() - math.log(2)) < 1e-12

def test_ll_over_garg_ratio():
    g = 0.01
    assert abs(sc.delta_ll(g) / sc.delta_garg_wkb(g) - math.sqrt(math.e / math.pi)) < 1e-14

@pytest.mark.parametrize("order,expected_err,tol", [(0, 0.04450, 3e-4), (1, 0.00123, 2e-4)])
def test_loop_series_vs_oracle_g0007(order, expected_err, tol):
    dE = float(GOLD["zjj2_g0.007"]["dE"])
    err = sc.delta_instanton(g=0.007, loops=order + 1) / dE - 1
    assert abs(err - expected_err) < tol   # expected values = claim C007 (lead's arithmetic; must be reproduced)

def test_one_loop_equals_garg_closed_form():
    for g in (0.002, 0.01, 0.05):
        assert math.isclose(sc.delta_instanton(g, loops=1), sc.delta_garg_closed(g), rel_tol=1e-12)
```

### Source skeletons (signatures + required maths)
```python
# src/dwt/potentials.py
def harmonic() -> "Potential": """V(x)=x²/2, m=ħ=1."""
def zj_double_well(g: float|"mpf") -> "Potential":
    """Symmetric form V(y)=(1/(8a²))(y²−a²)², a=1/(2√g); same spectrum as ZJ x²(1−√g x)²/2. Exposes .x_min=±a, .omega=1."""
def lambda_double_well(lam, eta) -> "Potential": """λ(x²−η²)², m=1; .omega=√(8λη²), .S0=ω³/(12λ)."""
def tilted(base, F) -> "Potential": """V(x)+F·x (extension M5)."""
# src/dwt/solvers/sinc_dvr.py
def kinetic_matrix(n: int, dx: float, mass=1.0, hbar=1.0) -> "ndarray": """Colbert–Miller T_ij (docs/methods.md)."""
def lowest_levels(pot, n_levels, L, n) -> "ndarray": """Full-grid DVR on [−L,L]; eigh; ascending."""
def lowest_pair(pot, *, rtol=1e-12, return_info=False):
    """Parity-split half-line problems; auto-increase L,n until E changes < rtol·|E| on two refinements.
    Returns (E_even, E_odd) [, info{L,n,history}]."""
# src/dwt/precision.py
def mp_lowest_pair(g, *, dps=50, n=None, L=None): """mpmath DVR (mp.eigsy) per parity; same API."""
def arb_enclose_matrix_eigs(H_mp, prec_bits=256): """python-flint acb_mat eig enclosure; matrix-only certificate."""
# src/dwt/semiclassical.py
def xi(g): """e^{−1/(6g)}/√(πg)."""
def delta_instanton(g, loops=1): """2ξ(g)·Σ_{k<loops} c_k g^k, c=[1,−71/12,−6299/288,−2691107/10368]."""
def wkb_action(g, E=0.5): """∫_{−a′}^{a′}√(2(V−E))dx between inner turning points, mp.quad with endpoint splitting."""
def delta_ll(g): """(1/π)·exp(−wkb_action(g))."""
def delta_garg_wkb(g): """(1/√(eπ))·exp(−wkb_action(g))  [Garg 1.1]."""
def garg_A_quartic_numeric(): """∫_0^a[ω/√(2V)−1/(a−x)]dx → ln 2."""
def delta_garg_closed(g): """Garg 1.4: 2(a_w²/π)^{1/2}e^{A}e^{−S0}, a_w = half well separation = 1/(2√g)."""
# src/dwt/dynamics.py
def split_operator(psi0, pot, dt, n_steps, L, n): """Strang FFT propagation; returns P_R(t), norm drift."""
def transfer_time(...): """fit P_R(t)=cos²(ΔE t/2): compare with πħ/ΔE."""
```

### File: pyproject.toml
```toml
[project]
name = "dwt"
version = "0.1.0"
requires-python = ">=3.12,<3.14"
dependencies = ["numpy>=2.0", "scipy>=1.13", "mpmath>=1.3", "python-flint>=0.6", "matplotlib>=3.9", "tomli-w>=1.0"]
[dependency-groups]
dev = ["pytest>=8", "pytest-timeout>=2.3", "ruff>=0.6"]
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
[tool.hatch.build.targets.wheel]
packages = ["src/dwt", "verify"]
[tool.pytest.ini_options]
markers = ["slow: long or high-precision tests"]
timeout = 600
addopts = "-ra"
```

### Files: .gitignore / .gitattributes / CI
```text
# .gitignore
.venv/ __pycache__/ *.pyc results/raw/ state/logs/ paper/*.aux paper/*.log paper/*.pdf .pytest_cache/
# .gitattributes
* text=auto eol=lf
*.ps1 text eol=crlf
# .github/workflows/ci.yml
name: ci
on: [push, pull_request]
jobs:
  test:
    strategy: { matrix: { os: [windows-latest, ubuntu-latest] } }
    runs-on: ${{ matrix.os }}
    steps:
      - uses: actions/checkout@v4
      - uses: astral-sh/setup-uv@v5
      - run: uv sync --locked
      - run: uv run python scripts/check_protected.py
      - run: uv run pytest -m "not slow" -q
```

### File: scripts/check_protected.py
```python
"""Exit 1 if any protected file's SHA-256 differs from state/protected.sha256 (created by scripts/freeze.py)."""
import hashlib, pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
bad = []
for line in (root / "state/protected.sha256").read_text().splitlines():
    digest, rel = line.split(maxsplit=1)
    p = root / rel
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != digest:
        bad.append(rel)
print("PROTECTED OK" if not bad else f"PROTECTED VIOLATION: {bad}")
sys.exit(1 if bad else 0)
```
`scripts/freeze.py` writes the hashes for tests/golden/*, tests/test_oracles.py, docs/conventions.md, scripts/*, .github/*. Only a human runs it, after approving a decision.

### File: state/loop_config.json
```json
{"tool": "claude", "max_iterations": 40, "max_budget_usd": 25, "per_run_budget_usd": 2.5,
 "max_turns": 60, "timeout_minutes": 45, "checkpoint_every": 8, "max_consecutive_red": 3,
 "planner_every": 5, "branch": "loop/main", "verifier_worktree": "../dwt-verify"}
```

### File: scripts/loop.ps1
```powershell
param([string]$Tool, [int]$MaxIterations, [switch]$DryRun)
$ErrorActionPreference = "Stop"; Set-Location (Split-Path $PSScriptRoot -Parent)
$cfg = Get-Content state/loop_config.json -Raw | ConvertFrom-Json
if (-not $Tool) { $Tool = $cfg.tool }; if (-not $MaxIterations) { $MaxIterations = $cfg.max_iterations }
$env:OMP_NUM_THREADS = "4"; New-Item -ItemType Directory -Force state/logs | Out-Null
# keep the laptop awake while this process lives (released on exit)
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[void][W.P]::SetThreadExecutionState([uint32]"0x80000001")   # ES_CONTINUOUS|ES_SYSTEM_REQUIRED
git switch $cfg.branch 2>$null; if ($LASTEXITCODE) { git switch -c $cfg.branch }
$spent = 0.0; $red = 0
function Next-Task {
  $done = @(Select-String state/backlog.md -Pattern '^- \[x\] (T\d+)' | % { $_.Matches[0].Groups[1].Value })
  foreach ($l in Get-Content state/backlog.md) {
    if ($l -match '^- \[ \] (T\d+) \| role=(\w+) \| deps=([^|]+)\|') {
      $deps = $Matches[3].Trim(); $ok = $deps -eq '-' -or (@($deps -split ',' | ? { $done -notcontains $_.Trim() }).Count -eq 0)
      if ($ok) { return @{ id = $Matches[1]; role = $Matches[2] } } } }
  return $null }
function Invoke-Agent($role, $taskId, $iter, $workdir) {
  $prompt = "ROLE: $role`nTASK: $taskId`nITERATION: $iter`n`n" + (Get-Content AGENTS.md -Raw) + "`n`n" + (Get-Content "agents/$role.md" -Raw)
  $pf = "state/logs/iter_$iter.prompt.txt"; Set-Content $pf $prompt -Encoding utf8
  $out = "state/logs/iter_$iter.$role.json"
  if ($Tool -eq "claude") {
    $allowed = "Read,Edit,Write,Glob,Grep,Bash(uv run *),Bash(git status*),Bash(git diff*),Bash(git log*)"
    $args = @("-p","--output-format","json","--max-turns",$cfg.max_turns,"--max-budget-usd",$cfg.per_run_budget_usd,
              "--permission-mode","dontAsk","--allowedTools",$allowed)
    if ($role -eq "verifier") { $args += @("--disallowedTools","Read(./src/dwt/solvers/**),Bash(git show*)") }
    $exe = "claude"
  } else { $args = @("exec","--sandbox","workspace-write","--json","-o","state/logs/iter_$iter.last.txt","-"); $exe = "codex" }
  if ($DryRun) { Write-Host "DRYRUN $exe $($args -join ' ') < $pf"; return 0 }
  $p = Start-Process -FilePath $exe -ArgumentList $args -WorkingDirectory $workdir -NoNewWindow -PassThru `
       -RedirectStandardInput (Resolve-Path $pf) -RedirectStandardOutput $out -RedirectStandardError "$out.err"
  if (-not $p.WaitForExit($cfg.timeout_minutes * 60000)) { $p.Kill($true); Write-Warning "timeout"; return 124 }
  if ($Tool -eq "claude") { try { $script:spent += [double]((Get-Content $out -Raw | ConvertFrom-Json).total_cost_usd) } catch {} }
  return $p.ExitCode }
for ($i = 1; $i -le $MaxIterations; $i++) {
  if (Test-Path state/STOP) { Write-Host "STOP file"; break }
  if (Test-Path state/DONE) { Write-Host "DONE written by referee — human must confirm"; break }
  if ($spent -ge $cfg.max_budget_usd) { Write-Host "budget cap $spent"; break }
  if ($i -gt 1 -and (($i - 1) % $cfg.checkpoint_every -eq 0)) { "Checkpoint at iter $i" | Set-Content state/CHECKPOINT; Write-Host "Human checkpoint: review, delete state/CHECKPOINT, rerun"; exit 3 }
  $t = if (($i % $cfg.planner_every) -eq 0) { @{ id = "PLAN"; role = "planner" } } else { Next-Task }
  if (-not $t) { $t = @{ id = "PLAN"; role = "planner" } }
  $iter = "{0:D4}" -f $i; $pre = git rev-parse HEAD; $wd = (Get-Location).Path
  if ($t.role -eq "verifier") {
    if (-not (Test-Path $cfg.verifier_worktree)) { git worktree add $cfg.verifier_worktree -b verify/main; git -C $cfg.verifier_worktree sparse-checkout set --no-cone '/*' '!/src/dwt/solvers/' '!/results/processed/' }
    git -C $cfg.verifier_worktree merge --no-edit $cfg.branch | Out-Null; $wd = (Resolve-Path $cfg.verifier_worktree).Path }
  Write-Host "[$iter] $($t.role) $($t.id) (spent `$$spent)"
  $code = Invoke-Agent $t.role $t.id $iter $wd
  if ($t.role -eq "verifier") { git -C $wd add -A; git -C $wd commit -qm "iter $iter verifier $($t.id)"; git merge --no-edit verify/main | Out-Null }
  uv run python scripts/check_protected.py
  if ($LASTEXITCODE) { git reset --hard $pre; git clean -fdq -- src tests docs state/backlog.md verify; "iter $iter: protected-file violation, reverted" | Add-Content state/decisions.md; $red++; continue }
  uv run pytest -m "not slow" -q -p no:cacheprovider *> "state/logs/iter_$iter.pytest.txt"
  $green = ($LASTEXITCODE -eq 0); if ($green) { $red = 0 } else { $red++ }
  git add -A; git commit -qm ("iter $iter $($t.role) $($t.id) " + $(if ($green) {"[green]"} else {"[red]"}) + " exit=$code")
  if ($red -ge $cfg.max_consecutive_red) { Write-Host "$red consecutive red iterations — stopping"; break } }
[void][W.P]::SetThreadExecutionState([uint32]"0x80000000")
```

### File: scripts/loop.sh (WSL2/Linux; same protocol, condensed)
```bash
#!/usr/bin/env bash
set -euo pipefail; cd "$(dirname "$0")/.."
MAX=${1:-40}; TOOL=${TOOL:-claude}; export OMP_NUM_THREADS=4; mkdir -p state/logs
for i in $(seq -w 1 "$MAX"); do
  [[ -f state/STOP || -f state/DONE ]] && break
  line=$(grep -m1 -E '^- \[ \] T[0-9]+ \| role=' state/backlog.md || true)   # deps check: see loop.ps1
  id=$(sed -E 's/^- \[ \] (T[0-9]+).*/\1/' <<<"$line"); role=$(sed -E 's/.*role=([a-z]+).*/\1/' <<<"$line")
  [[ -z "$line" || $((10#$i % 5)) -eq 0 ]] && { id=PLAN; role=planner; }
  pre=$(git rev-parse HEAD); pf=state/logs/iter_$i.prompt.txt
  { printf 'ROLE: %s\nTASK: %s\nITERATION: %s\n\n' "$role" "$id" "$i"; cat AGENTS.md "agents/$role.md"; } > "$pf"
  if [[ $TOOL == claude ]]; then
    timeout 45m claude -p --output-format json --max-turns 60 --max-budget-usd 2.5 --permission-mode dontAsk \
      --allowedTools "Read,Edit,Write,Glob,Grep,Bash(uv run *),Bash(git status*),Bash(git diff*),Bash(git log*)" \
      < "$pf" > "state/logs/iter_$i.$role.json" || true
  else timeout 45m codex exec --sandbox workspace-write --json - < "$pf" > "state/logs/iter_$i.$role.jsonl" || true; fi
  if ! uv run python scripts/check_protected.py; then git reset --hard "$pre"; continue; fi
  if uv run pytest -m "not slow" -q > "state/logs/iter_$i.pytest.txt" 2>&1; then tag=green; else tag=red; fi
  git add -A && git commit -qm "iter $i $role $id [$tag]" || true
done
```

### Windows setup-and-run guide
1. **Install the tools** (PowerShell):
   - Git for Windows. Then run `git config --global core.longpaths true`.
   - uv: `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`.
   - Your agent CLI: Claude Code (native installer or npm), or Codex: `powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"`.\[21\]
   - Optional: WSL2, via `wsl --install` from an admin shell.\[22\]
2. **Create the repo:**
   - Make the tree above and paste in the files.
   - `git init; uv sync` (this creates uv.lock); `uv run pytest -m "not slow"` (expect failures until T001/T003 are done).
   - Run `uv run python scripts/freeze.py`, then `git add -A; git commit -m "M0 scaffold"`.
3. **Power and environment:**
   - The runner holds `SetThreadExecutionState` for its lifetime. Check it with `powercfg /requests`.\[23\]\[24\] Also set lid-close to "do nothing" while on AC.
   - Exclude the repo from Defender real-time scanning if pytest is slow.
4. **Dry run, then a supervised run:**
   - `pwsh scripts/loop.ps1 -DryRun -MaxIterations 3`
   - `pwsh scripts/loop.ps1 -MaxIterations 2`
   - Read state/logs, the iteration files and the `git log -p`.
5. **Unattended run:**
   - `pwsh scripts/loop.ps1`. It stops at the checkpoint every 8 iterations with exit code 3.
   - At each checkpoint: review state/claims.md and state/reviews/, delete state/CHECKPOINT, and rerun.
6. **Monitoring:**
   - `Get-Content state/logs/iter_00NN.pytest.txt -Wait`
   - `git log --oneline loop/main`
   - Claude's JSON field `total_cost_usd`
   - `git worktree list`
7. **Intervening:**
   - Create `state/STOP` to halt after the current iteration.
   - Edit state/backlog.md to steer.
   - Answer state/open_questions.md items.
   - Revert any bad iteration with `git revert <hash>`.
   - Only you run `scripts/freeze.py`.
8. **Safer mode:** run the same loop inside WSL2 with Claude Code's `/sandbox` enabled (bubblewrap), or use Codex's native Windows sandbox. Avoid `--dangerously-skip-permissions` / `--yolo` outside a container or VM.\[25\]\[26\]

**Hardware verdict.** The work is 1D, with dense matrices of N ≲ 600 in float64 (milliseconds) and mpmath matrices of N ≲ 300 (minutes). The 8-core Ultra 7 258V with 32 GB is ample. The Arc 140V iGPU and the NPU do not help:
- the NPU targets low-precision inference;
- extended-precision linear algebra runs on the CPU;
- there is no CUDA.

Julia (BigFloat + GenericLinearAlgebra, DoubleFloats, ArbNumerics) is a good optional third implementation in julia/.

## Recommendations
- **Treat the S₀ ≈ 21.4ħ / V₀ ≈ 4.0ħω figure as a hypothesis (C008).** The pass criterion is that the numerics, verified by an independent method, reproduce it within ±0.2 in S₀.
- **Report thresholds as persistent S₀\*.** Expect "never" for Landau–Lifshitz.
- **Lead the write-up with the error-scaling plot:** log|err| against log S₀, with slopes −1, −2, −3 for the 1-, 2- and 3-loop formulas. The CV-grade contribution is that plot plus the claims ledger and the certified-eigenvalue story.
- **Mind the certification boundary.** Interval methods (Arb) certify the matrix eigenvalues only.\[27\]\[28\] A fully rigorous enclosure of the true eigenvalues needs discretization bounds, e.g. Temple or Lehmann–Goerisch. Present that as an explicit stretch goal, not a default claim.
- **Start with Claude Code or Codex in single-agent mode** for M0–M1, using the same files. Turn on the full role rotation only once the oracle tests pass.

## Caveats
- **Unverified by me:**
  - the exact current flag sets (`--max-turns`, `dontAsk` semantics, Read-path deny syntax in `--disallowedTools`, `codex exec -o/--json`). Check with `claude --help` and `codex exec --help`.
  - Some details come from 2026 third-party guides, not vendor docs: the removal of `--full-auto` and the Claude Code version numbers.
  - The runner scripts are untested drafts. Dry-run them first. Start-Process may need `cmd /c` if `claude` is a .cmd shim.
- **Reference-value transcription risks:**
  - ZJJ values were read from arXiv text extraction.\[10\]
  - The g=0.002 strings appear truncated.\[10\]
  - Eq. 8.20 prints "E₋,₁" where E₋,₀ is meant.\[11\]
  - One source's A-function coefficient shows "19/2" versus "19/12".\[5\]\[10\]\[29\]\[30\]
  - Turbiner's two printed a=−20 energies do not reproduce his stated gap; use the gap.\[31\]
  - The Balsa et al. and Banerjee–Bhatnagar tables were not accessible, and no values from them are used.
- **Numbers I derived, not quoted:** the 5% threshold (21.4ħ), the +4.45%/+3.11% one-loop errors, the 6×10⁻⁹ħω splitting, the Dersy–Schwartz mapping g=ħ/4, and the excited-doublet ratio (2/g)^N/N!. All are logged as proposed claims for the agents to reproduce.
- **Asymptotic series:** the loop series is asymptotic. Coefficients grow factorially (the g⁴ coefficient ≈ 4.3×10³), so beyond 3 loops, gains are small at S₀ ≈ 20.\[5\]\[10\]\[32\]
- **Novelty:** "no existing certified accuracy map" reflects my search, not proof of absence. Do a final literature check (Am. J. Phys., Eur. J. Phys., J. Chem. Phys.) before submission.

## Sources

1. <https://arxiv.org/pdf/cond-mat/0003115>
2. [Exact solution of Schr\\"odinger equation with symmetric double-well potential versus WKB: accuracy for ground state splitting](https://arxiv.org/pdf/1801.03733)
3. [1.5: Numerically Solving the Schrödinger Equation - Chemistry LibreTexts](<https://chem.libretexts.org/Bookshelves/Physical_and_Theoretical_Chemistry_Textbook_Maps/Time_Dependent_Quantum_Mechanics_and_Spectroscopy_2014e_(Tokmakoff)/01:_Overview_of_Time-Independent_Quantum_Mechanics/1.05:_Numerically_Solving_the_Schrodinger_Equation>)
4. [Absorption.eps](https://arxiv.org/pdf/1507.03324)
5. <https://arxiv.org/html/quant-ph/0501137>
6. [Windows](https://doc.jarvisuni.com/openai/codex/app/windows)
7. [Configure the sandboxed Bash tool - Claude Code Docs](https://code.claude.com/docs/en/sandboxing)
8. [arXiv:1501.03993v5 \[hep-th\] 4 Nov 2015 Three-loop Correction to the Instanton](https://arxiv.org/pdf/1501.03993)
9. [References](https://arxiv.org/html/hep-ph/9402287)
10. <https://arxiv.org/pdf/quant-ph/0501137>
11. <https://arxiv.org/pdf/quant-ph/0501137v1>
12. [Instanton tunnelling as a verifiable benchmark for digital quantum simulation: circuit structure, classical simulability and hardware reproducibility](https://arxiv.org/pdf/2611.24624)
13. [Instanton tunnelling as a verifiable benchmark for digital quantum simulation: circuit structure, classical simulability and hardware reproducibility](https://arxiv.org/html/2611.24624v1)
14. [Tunnel splittings for one dimensional potential wells revisited](https://www.researchgate.net/publication/1784411_Tunnel_splittings_for_one_dimensional_potential_wells_revisited)
15. <https://code.claude.com/docs/en/headless>
16. [Non-interactive mode](https://developers.openai.com/codex/noninteractive)
17. [Run Codex non-interactively with codex exec](https://developertoolkit.ai/en/codex/automate/non-interactive/)
18. [Does Claude Read AGENTS.md? Claude Code Answer (2026) |…](https://www.agensi.io/learn/claude-agents-md-guide)
19. [Does Claude Code read AGENTS.md? No — it reads CLAUDE.md. The official @AGENTS.md import and symlink methods that actually work (the 'reads it as a fallback' claim is wrong), plus five operator-side patterns for keeping the two files in sync. For the #6235 cluster (5,200+ reactions). · GitHub](https://gist.github.com/yurukusa/d36197848911f025add142abefcde685)
20. [Using Git Worktrees with AI Coding Agents](https://blog.openreplay.com/git-worktrees-ai-agents/)
21. [Codex CLI on Windows: native, WSL or the desktop app - fenbs](https://fenbs.ai/blog/codex-cli-on-windows)
22. [Codex Windows Setup: Install, Sandbox and WSL (2026)](https://www.lilachbullock.com/codex-windows/)
23. [Keep Computer Awake With PowerShell: 2 Scripts](https://slack.green/en/blog/keep-computer-awake-powershell)
24. [SFTPGo Event action - Keep Windows alive](https://github.com/PipperL/SFTPGo_Prevent_Sleep)
25. [claude-code-ultimate-guide/guide/security/sandbox-native.md at main · FlorianBruniaux/claude-code-ultimate-guide · GitHub](https://github.com/FlorianBruniaux/claude-code-ultimate-guide/blob/main/guide/security/sandbox-native.md)
26. [Claude Code Dangerously-Skip-Permissions: Why It's Tempting, Why It's Dangerous](https://www.pelayoarbues.com/literature-notes/articles/claude-code-dangerously-skip-permissions-why-it's-tempting,-why-it's-dangerous)
27. [acb\_mat.h — FLINT](https://flintlib.org/doc/acb_mat/index.html)
28. [Eigenvalues in Arb](https://fredrikj.net/blog/2018/12/eigenvalues-in-arb/)
29. <https://arxiv.org/pdf/math-ph/0103010>
30. [Uniform WKB, Multi-instantons, and Resurgent Trans-Series](https://arxiv.org/pdf/1401.5202)
31. <https://arxiv.org/html/0907.4485v1>
32. <https://arxiv.org/pdf/2606.05282>
