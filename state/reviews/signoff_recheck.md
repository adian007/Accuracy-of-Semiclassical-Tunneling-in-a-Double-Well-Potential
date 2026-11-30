# Sign-off recheck

**Disposition, 2026-11-30.** M0 through M6 pass. The hosted Windows and Ubuntu jobs passed for the exact pushed revision, which contains the audited research and manuscript provenance commits. Final project sign-off is granted.

The [GitHub Actions push run](https://github.com/adian007/Accuracy-of-Semiclassical-Tunneling-in-a-Double-Well-Potential/actions/runs/46432333165) tested `8fc64127c21f47030db893ecb58bde72622e2992`. The [Windows job](https://github.com/adian007/Accuracy-of-Semiclassical-Tunneling-in-a-Double-Well-Potential/actions/runs/46432333165/job/141895079920) and the [Ubuntu job](https://github.com/adian007/Accuracy-of-Semiclassical-Tunneling-in-a-Double-Well-Potential/actions/runs/46432333165/job/141895080344) each completed successfully, including locked dependency sync, protection verification, and fast pytest. The accepted harmonic benchmark C011 supplies the remaining M0 evidence. Local locked sync, the fast suite, and the protection check also passed. The sections below retain the earlier review history.

## Final runner and hosted CI recheck

Following owner authorization, the scoped runner created the D003 and research commits. The [handoff](m6_runner_handoff.md) records their revisions and the replay evidence. The following paragraphs describe the prior, pre-authorization recheck.

The [scoped runner handoff](m6_runner_handoff.md) now includes an exact commit allowlist and explains how to carry the pre-existing D003 baseline separately. The index remains empty. The manuscript claim and artifact audit passed again, and commit lineage remains pending.

Inspected both protected loop runners and the backlog. The backlog has no eligible task. Both runners fall back to planning and stage the entire working tree before committing. The PowerShell dry run suppresses the agent launch and would still reach branch and staging operations. This checkout contains an untracked original report excluded from staging by the project instructions. The runners have no commit-only, explicit-path mode. The protection-failure paths also reset working files. The runner was left unstarted in this checkout and its protected source was preserved.

The only repository commit is the scaffold and no remote is configured. Neither runner publishes a revision. There is no hosted Windows or Ubuntu run for the producing revision to verify. Local workflow checks remain green and provide separate local evidence.

Rechecked the current manuscript's accepted claim IDs and confirmed that their commands and artifacts exist. Each producing-commit field remains pending. The prior rebuild and page comparison still support the manuscript itself. M0 and M6 both remain open. The fast tests passed and the protection manifest matched. No commits, publishing actions, or completion marker were created.

## M5 criterion change and final recheck

The project owner authorized the corrected tilted-doublet model with higher states in place of the two-level restriction. The symmetric timing tolerance and the absolute probability tolerance are unchanged, as are the scan cases, forces, initial state, observation windows, and observables. D010 supersedes the M5 scope ruling in D009. Recomputed both timing errors and both tilt probability errors from the saved peaks and checked the producing source hashes and reference replay. C022 and C025 pass. The original tilt and diagnostic artifacts match their recorded hashes, and the four two-level misses remain in the retained results.

| Milestone | Recheck |
|---|---|
| M0 | Locked sync and tests passed locally on Windows and Ubuntu WSL. Hosted results for the required runner matrix are unavailable. This checkout has no remote. |
| M1 | Pass under D014. The full sampled parity scan and independent grid, box, and applicable precision refinements meet the criterion. |
| M2 | Pass. The frozen fixed-index formula and published excited-gap benchmark are independently verified under C026 and C027. |
| M3 | Pass under D013. The plot and sampled brackets are supported in both units. Landau–Lifshitz WKB has no global persistent threshold. The other approximations eventually stay below the cutoff, with their global cutoff locations unresolved. |
| M4 | Pass under D014. The blind HO comparison covers every coordinate, meets both numerical tolerances and preserves the threshold classifications. The relevant claims are accepted following independent verification. |
| M5 | Pass. C022 supports symmetric timing and C025 supports both corrected tilt observables. |
| M6 | Pass. The manuscript rebuild and accepted-claim audit pass, and the ledger links each cited claim to the verified producing replay revision. |

The recheck found no basis to write `state/DONE`. The fast suite passed and the protected-file manifest matched.

## M1 and M4 final audit

For M1, audited all 197 archived scan rows under C010 and C015. The exact rational coordinates include both endpoints, the entire coarse grid, and the threshold refinements. Positive cross-parity gaps use float64 through the sampled cap, and Flint supplies every point above it. The grid refinement holds the box fixed. The box refinement holds the spacing fixed. The Flint precision refinement holds both fixed. The stored relative refinement and roundoff indicators meet the reference tolerance. These indicators document empirical numerical convergence.

For M4, matched the archived scan, blind HO, and coordinate manifest to their recorded hashes and joined all comparisons by exact action. Recomputed the gap differences at both milestone tolerances. All rows, including every designated witness, pass. The largest relative difference is the C021 result. The blind basis histories vary size, frequency, and precision and account for omitted-band residuals. Independent gaps preserve all sampled cutoff classifications. The M1–M3 evidence is accepted in the ledger. The remaining proposed dynamics diagnostic is outside that set.

The archived scan fingerprints precede the later tilted-potential and excited-doublet additions to shared modules. The archived inputs and results were preserved. A fresh DVR scan from the current sources reproduced every recorded gap and threshold bracket exactly. A fresh blind solve in a directory containing only the verifier modules and coordinate manifest reproduced every numerical HO record. The fresh comparison again passed every gap and preserved every cutoff classification.

The compiled manuscript matches its audited rendering. Its numerical claims have accepted ledger entries and existing command and artifact references. Their producing commit fields still await the repository runner. Windows and Ubuntu WSL both passed the workflow commands on the current checkout. These local runs establish command compatibility. The workspace has only the scaffold commit and no configured remote, so hosted status for a producing revision remains unavailable. M0 and M6 are the remaining completion gates.

## M2 excited-doublet follow-up

The implementation uses the frozen leading ratio with the leading ground gap. Dividing the two DS26 prefactors at fixed coupling and applying the frozen conversion gives the ratio in C026. The first excited coefficient also follows directly from ZJJ II. Indexing, the ground limit, and the conversion were tested without modifying existing tolerances. [DS26, Eq. 1.11](https://arxiv.org/html/2606.05282) · [ZJJ II, Eq. 8.28](https://arxiv.org/html/quant-ph/0501137#Ch8.S8)

The C027 experiment obtains the excited gap by subtracting the two excited parity energies at high precision. It varies grid spacing, box width, and working precision independently. The frozen even level and the published odd level are compared directly at the existing numerical reference tolerance. The leading formula's finite-coupling error is recorded separately and decreases at the lower sampled coupling. No golden values or protected paths changed. [ZJJ II, Eqs. 8.30–8.32](https://arxiv.org/html/quant-ph/0501137#Ch8.S8)

### Referee verification

- **C026 accepted.** For fixed coupling, the ratio of the DS26 leading shifts at level `N` and the ground doublet is a power of the inverse DS26 Planck constant divided by `N!`. The frozen coupling conversion yields the factor in C026. Doubling the opposite-parity shifts supplies the gap normalization from ZJJ. Direct evaluation of the unconverted expression followed by the unit conversion reproduced the implementation for the ground and multiple excited indices. [DS26, Eq. 1.11](https://arxiv.org/html/2606.05282) · [ZJJ II, Eqs. 8.13a and 8.28](https://arxiv.org/html/quant-ph/0501137#Ch8.S8)
- **C027 accepted.** Replayed the producing calculation through `run_cases` with the stored config and frozen data. Every case record reproduced exactly and the source digests matched. Independently formed the harmonic-oscillator Galerkin parity blocks, selected the second Ritz level in each sector, and refined it with high-precision shifted inverse iteration. Varied basis size and oscillator frequency and checked full residuals, including basis couplings beyond the truncation. The independent gaps agree with refined DVR throughout the sampled couplings. Both independent excited parity levels and their gap agree with the published benchmark at the existing reference tolerance. The leading formula's signed discrepancy reproduces C027. [ZJJ II, Eqs. 8.30–8.32](https://arxiv.org/html/quant-ph/0501137#Ch8.S8)

The focused and fast suites passed. The existing tolerances and oracles remain intact and the protected-file manifest matched. Locked local sync, the stored scan and independent splitting results, the corrected tilt evidence, and accepted manuscript claim statuses were rechecked. No hosted runner evidence was available for this checkout, the broader M3 scope and producing-commit qualifications remain open, and `state/DONE` is absent.

## M3 threshold scope follow-up

The persistent brackets in C008 and C016–C020 classify the **sampled suffix** of the original scan. They establish where the last sampled failure is followed by sampled passes. A global threshold additionally requires a bound for every larger action, including gaps between samples and the entire unsampled tail.

For C028, take the small-coupling limit with the ground-doublet conventions fixed. The leading odd–even difference is twice the common one-instanton factor. Each finite loop truncation multiplies this factor by a polynomial whose constant term is unity, so its ratio to the true gap tends to unity. Garg's fixed-energy WKB and closed-form expressions have the same leading normalization. Their signed relative errors therefore tend to zero as well. A limit of zero guarantees a finite action beyond which the absolute error stays below the cutoff. It gives neither a location for the final crossing nor a proof of monotonicity at intermediate actions. For Landau–Lifshitz WKB, the accepted C009 limit lies below the negative cutoff. The definition of a limit then puts the entire sufficiently large tail outside the band, which rules out any global persistent threshold. [Garg, WKB reduction and quartic example](https://arxiv.org/html/cond-mat/0003115#S3) · [ZJJ II, leading instanton normalization](https://arxiv.org/html/quant-ph/0501137#Ch8.S4)

| Approximation | Sampled record | Global conclusion |
|---|---|---|
| Landau–Lifshitz WKB | C016 sampled suffix, followed by a later observed exit in C029 | No persistent threshold |
| Garg fixed-energy WKB | C017 sampled suffix | Eventual agreement. The global threshold location is unresolved. |
| Garg closed form and one-loop instanton | C018 and C008 sampled suffixes | Eventual agreement. The global threshold location is unresolved. |
| Two- and three-loop instanton | C019 and C020 sampled suffixes | Eventual agreement. The global threshold locations are unresolved. |

C029 brackets one observed Landau–Lifshitz exit between `75.5224609375` and `75.5234375` in action units and between `14.16046142578125` and `14.16064453125` in barrier-height units. The HO reference histories vary basis size, frequency, and precision, and record a residual relative to the gap. The endpoint classifications include the empirical refinement indicator. The exit is corroboration of the analytic tail conclusion, which does not depend on finding any particular sampled crossing.

The global cutoff locations of the formulas with zero limiting error remain open. An explicit tail bound combined with coverage up to that tail, or a monotonicity result covering the relevant region, would be needed to certify their global brackets. The scan artifacts and paper retain their sampled scope.

### Referee verification of the threshold scope

For C028, the quartic fixed-energy barrier action can be checked directly. Write \(a=(2\sqrt g)^{-1}\), \(\epsilon=16g\), and \(I(\epsilon)=\int_0^{\sqrt{1-\sqrt\epsilon}}\sqrt{(1-t^2)^2-\epsilon}\,dt\), so the action is \(a^2 I(\epsilon)\). Differentiating and substituting \(u=1-t^2\) gives

\[
I'(\epsilon)=-\frac14\int_{\sqrt\epsilon}^1
\frac{du}{\sqrt{1-u}\sqrt{u^2-\epsilon}}.
\]

The term with \((1-u)^{-1/2}\) replaced by unity is an inverse hyperbolic cosine. The remaining integral tends to \(2\log 2\), obtained by rationalizing its numerator. Its limit is justified by splitting off the neighborhood of the lower endpoint, where the subtracted numerator is \(O(u)\). Integrating back from the zero-energy action gives \(a^2 I(\epsilon)=S_0-\log(4a)-1/2+o(1)\). Consequently Garg WKB has the same leading gap as the true parity difference in ZJJ. The Landau–Lifshitz leading ratio is the common-action prefactor ratio in C005. The finite loop truncations and Garg closed form have the same leading normalization as the exact gap. This verifies the limiting-error conclusions in C028 independently of the sampled fit. [Garg, quartic WKB formulas](https://arxiv.org/html/cond-mat/0003115#S3) · [ZJJ II, Eqs. 8.1 and 8.13a](https://arxiv.org/html/quant-ph/0501137#Ch8.S4)

Under the original M3 criterion, D012 left the milestone open for global cutoff locations. A zero limiting error establishes eventual agreement and leaves the first action of sustained agreement undetermined. D013 later authorized the sampled and asymptotic scope for milestone acceptance. The definition of a global persistent threshold remains the one in the frozen conventions.

For C029, the producing HO tail calculation replayed exactly and its source digests matched. The independent check used the high-precision parity sinc-DVR solver at both bracket endpoints and separately integrated the quartic WKB action in the rescaled coordinate. Grid, box and working-precision refinements passed the numerical reference tolerance. The refined gaps agree with the HO results, and their refinement intervals place the left endpoint inside the band and the right endpoint outside it. The bracket establishes an observed exit and does not locate a global last crossing.

The sign-off recheck confirmed the converged original scan, independent splitting tolerances, corrected tilt results, and the accepted claims cited by the built manuscript. The fast suite passed and the protection manifest matched. The checkout has no hosted CI evidence or producing commits. `state/DONE` remains absent.

### Owner-authorized M3 sign-off recheck

Rechecked the plot, the action and barrier-height threshold records, the accepted ledger statuses, and the stored tail classifications. The original scan and tail artifacts were used as recorded. D013 accepts that evidence for M3 and retains C028's distinction between the absence of a global LL threshold and the unresolved cutoff locations of formulas that eventually pass. The numerical independent splitting and corrected tilt checks still pass. The existing PDF is present and its cited claims remain accepted. No new hosted CI evidence or producing commits are available. The project-wide completion condition remains unmet.

## Referee decision on C025

Replayed the producing experiment through `experiments/run_tilt_corrected.py`'s `run_cases` function using the saved configuration and original case list. Every numerical case record reproduced exactly. Checked the original tilt and diagnostic hashes and the hashes of the corrected model's producing sources. The case keys, forces, probability tolerance, and Strang reference peaks match the original scan.

For an independent comparison, used the full Hamiltonian eigendecomposition and explicit position-space half-space integration from `verify/tilt_diagnostics.py`. Recomputed the peaks at the same forces on the original grid and on a wider box with finer spacing, using the original observation window. At both resolutions every corrected projected peak and half-space peak agrees within the unchanged absolute tolerance. This check uses the full spectrum and no corrected-basis truncation. The original two-state control still has the four misses of C023. The referee accepted C025 within the sampled scope under D009, before the owner authorized D010.

The fast suite passed and the protected manifest matched. The audit found the previously approved D003 and D007 test changes. This review made no changes to tests or numerical definitions.

## Corrected M5 model

Ran `uv run python experiments/run_tilt_corrected.py`. The corrected model projects the tilted Hamiltonian onto the low **untilted** energy modes, diagonalizes the resulting small matrix, and evolves its tilted modes. The original localized initial and target states are retained. The half-space probability uses the matrix elements of the spatial projector and includes interference between the modes. No transfer amplitudes are fitted. The comparison uses a fresh finest-resolution Strang run for every original force and the original observation windows and tolerance.

| Untilted basis size | Cases passing both observables | Maximum localized-projection error | Maximum half-space error |
|---:|---:|---:|---:|
| 2 | 17 of 21 | 0.00371645 | 0.00419535 |
| 4 | 21 of 21 | 0.00008240 | 0.00010690 |
| 8 | 21 of 21 | 0.00001728 | 0.00001822 |
| 12 | 21 of 21 | 0.00001728 | 0.00001825 |
| 16 | 21 of 21 | 0.00001728 | 0.00001825 |

The C025 artifact records all basis refinements. Fresh Strang peaks match the saved T010 peaks exactly. The corrected predictions pass at the unchanged absolute probability tolerance of `1e-3`. The original bare two-level test, reference artifacts, and tilt diagnostic artifact are preserved. The model and reference share the final Fourier grid. Strang's original spatial refinements provide the grid and box checks.

## M5 tilt investigation

Ran `uv run python -m verify.tilt_diagnostics`. This assembles the full Fourier-grid Hamiltonian and evolves its eigencomponents directly. It uses the same final grid, initial state, force, observation window and probability tolerance as T010. The separate T010 grid and box refinements remain the spatial convergence evidence.

All classifications agree with C023. To separate mechanisms, the diagnostic also evolves only the two lowest tilted eigenstates, retaining the original preparation and measurement overlaps. The differences below are in probability units and are recorded under C024.

| Bias over gap at the missed coupling | Tilted pair minus original model, localized projection | Full spectrum minus tilted pair, localized projection | Tilted pair minus original model, half-space | Full spectrum minus tilted pair, half-space |
|---:|---:|---:|---:|---:|
| −2 | −0.003649 | −0.000079 | −0.003139 | −0.000053 |
| −1 | −0.001468 | −0.000103 | −0.000950 | −0.000028 |
| +1 | −0.001468 | −0.000103 | +0.001147 | +0.001716 |
| +2 | −0.003649 | −0.000079 | +0.001202 | +0.002981 |

Changes in the tilted doublet dominate the localized-projection discrepancy. Higher-state terms contribute substantially to the positive-bias half-space discrepancy. The tilted-pair diagnostic uses eigenvectors from the full tilted Hamiltonian. The original projected-bias formula retains its four misses at the adopted tolerance.

## CI evidence

The checked-in workflow invokes locked sync, the protected-file check and fast pytest. Replayed those commands on the current Windows checkout and in the existing Ubuntu WSL distribution using an isolated virtual environment and its installed Python interpreter. The two operating systems both passed. This verifies local workflow command compatibility. The checkout has no configured remote and the workflow is triggered by pushes and pull requests. There is no hosted run for the producing revision to inspect.

## C009 provenance

Ran `uv run python experiments/asymptotic_wkb.py`. The artifact `results/processed/asymptotic_wkb.json` records the exact limiting expression, its decimal, a small-coupling numerical check and hashes of the producing source files. Garg's WKB reduction supplies the leading quartic normalization, and the leading parity difference in ZJJ supplies the same normalization for the true splitting. The common WKB action cancels in the Landau–Lifshitz to Garg ratio. The limiting relative error therefore follows from the prefactor ratio minus unity. The numerical sequence checks the approach to this limit. [Garg, WKB reduction](https://arxiv.org/html/cond-mat/0003115#S3) · [ZJJ II, one-instanton coefficients](https://arxiv.org/html/quant-ph/0501137#Ch8.S4)

The ledger links the command and artifact, and records the independently substantiated claim as accepted. The producing commit field awaits the runner. The scaffold revision recorded in the artifact identifies the base checkout.

## Previous manuscript replay

The previous referee review rebuilt the manuscript in a scratch directory. Both rendered pages matched the audited PDF. The current recheck confirmed that its cited claims remain accepted and made no manuscript changes. The broader scope qualifications appear in [the final referee review](final_signoff.md).
