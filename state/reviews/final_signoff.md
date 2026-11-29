# Final referee review

**Disposition.** The manuscript passes its build and numerical traceability audit. Project sign-off is withheld and `state/DONE` is absent. The required CI evidence is unavailable, and the tilt comparison fails the adopted probability criterion at part of the sampled range.

## Remaining claims

The theory and harmonic-oracle artifacts were reproduced in T009. This review added direct mathematical, primary-source, or independent numerical checks. Numerical source artifacts and their producing commands are in the claims ledger.

| Claim | Disposition | Independent check |
|---|---|---|
| C001 | Accepted | Integrating the zero-energy momentum across the quartic barrier and substituting the curvature at either minimum recovers both action identities. [Garg, quartic example](https://arxiv.org/html/cond-mat/0003115#S5) |
| C002 | Accepted | The leading parity shifts in ZJJ have opposite sign. Their difference and the canonical conversion agree with Garg's quartic prefactor. [ZJJ II, Eqs. 8.1 and 8.13a](https://arxiv.org/html/quant-ph/0501137#Ch8.S4) · [Garg, quartic example](https://arxiv.org/html/cond-mat/0003115#S5) |
| C003 | Accepted | Converted the linear coefficient of ZJJ II Eq. 8.13a to inverse action using exact rational arithmetic. [ZJJ II, Eq. 8.13a](https://arxiv.org/html/quant-ph/0501137#Ch8.S4) |
| C004 | Accepted | Converted the quadratic coefficient by the same substitution, and checked the independent diagram calculation cited in the ledger. [ZJJ II, Eq. 8.13a](https://arxiv.org/html/quant-ph/0501137#Ch8.S4) · [Escobar-Ruiz, Shuryak and Turbiner](https://arxiv.org/abs/1501.03993) |
| C005 | Accepted | Dividing the two fixed-energy expressions cancels their common barrier action. The resulting ratio and decimal agree with the exact-prefactor artifact. [Garg, WKB prefactor discussion](https://arxiv.org/html/cond-mat/0003115#A2) |
| C006 | Accepted | The quartic integrand reduces to the reciprocal of the sum of the half-separation and integration coordinate. Its integral agrees with the analytic quartic result and saved quadrature. [Garg, quartic example](https://arxiv.org/html/cond-mat/0003115#S5) |
| C007 | Accepted | Evaluated the leading prefactor independently against the saved blind HO gap at the frozen coupling. The relative error agrees with the ledger within its stated tolerance. [ZJJ II, Eq. 8.19e](https://arxiv.org/html/quant-ph/0501137#Ch8.S5) |
| C009 | Reproduced | Garg derives the leading equivalence of his fixed-energy WKB and instanton expressions. ZJJ supplies the same leading normalization for the true gap. Multiplication by the C005 ratio gives the stated Landau–Lifshitz error limit. The decimal is present in the C005 artifact. C009 still needs a direct artifact and producing-commit entry before manuscript use. [Garg, WKB reduction](https://arxiv.org/html/cond-mat/0003115#S3) · [ZJJ II, Eqs. 8.1 and 8.13a](https://arxiv.org/html/quant-ph/0501137#Ch8.S4) |
| C011 | Accepted | Compared the full-grid numerical levels directly with the exact unit-frequency harmonic ladder. Each level meets the absolute tolerance. |
| C022 | Accepted | Replayed the symmetric Strang runs. A separate calculation propagated the initial state by diagonalizing the Fourier-grid Hamiltonian and evolving its full spectrum. Its first transfer peaks also meet the timing target. |
| C023 | Accepted as a bounded finding | Replayed the full tilt scan. Full-spectrum propagation on the final grid reproduces every agreement and mismatch classification. The four failures remain after removing the Strang time discretization. |

The independent dynamics check assembled the centered potential and Fourier kinetic matrix directly, used dense diagonalization for both the zero-tilt initialization and tilted evolution, and located each maximum within the same observation window. It checked both localized projection and half-space probability against the saved scan. The spatial discretization was shared with the final scan, whose separate grid and box refinements remain the spatial convergence evidence. Unrestricted agreement with the two-level model is unsupported.

## Manuscript and test integrity

Rebuilt `paper/main.tex` with Tectonic in a scratch directory. Poppler renderings of both pages match the existing PDF byte for byte. Checked that numerical source lines carry accepted claim IDs, all cited artifacts exist, and the printed action and barrier brackets contain the recorded witnesses. The plot is the recorded script output and the text preserves the sampled scope of the threshold claims. The draft note still omits the dynamics and tilt findings. Incorporation of the newly accepted statements is manuscript work for a later revision.

The test history and working diff show the pre-existing D003 oracle replacement with its original parity assertions and tolerance. The convergence additions were approved under D007. The fast and full local test suites passed and the current protection manifest matched. The repository has no configured remote and contains no successful Windows and Ubuntu CI run evidence for this state. Neither the manuscript audit nor the local tests establish hosted CI status.

## Milestone disposition

| Milestone | Referee finding |
|---|---|
| M0 | Local locked sync and the harmonic benchmark passed. Windows and Ubuntu CI evidence is missing. |
| M1 | Sampled splitting, refinement histories and the mixed-precision policy meet the recorded scan criterion. |
| M2 | The ground-doublet comparisons and oracle tests pass. The excited-doublet expression listed in the frozen formula section has no implementation or test evidence. |
| M3 | The error plot and both threshold brackets in both units are supported on the sampled range. Global persistence outside that range has no scan evidence. The LL asymptotic limit also precludes a global persistent LL threshold. |
| M4 | Independent gap comparisons satisfy both action-dependent tolerances. The global asymptotic claim still needs a complete ledger provenance entry. |
| M5 | Symmetric timing passes. The two-level probability test fails at the four cases recorded under C023. This is a model limitation confirmed by independent propagation. |
| M6 | The present draft builds and its numbers trace to accepted claims and existing artifacts. Producing commits are pending and final project sign-off is withheld. |

The milestone checklist has not been certified complete. No protected files, manuscript content, or milestone definitions were edited during this review.
