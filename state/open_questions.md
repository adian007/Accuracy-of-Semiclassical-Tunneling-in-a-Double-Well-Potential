# open_questions.md
- Q001 [theorist] ZJJ1 A_dw g-coefficient appears as 19/2 vs 19/12 in different text extractions. The arXiv v2 PDF, Eq. (2.24b), prints 19/12. This also reproduces the splitting coefficients in ZJJ2 Eq. (8.13a) via `experiments/theory_conventions.py`.
- Q002 [numericist] g=0.002 reference strings appear truncated (90 vs "100" decimals); check PDF before use.
- Q003 [referee] At g=0.08, a blind harmonic-oscillator Galerkin calculation confirmed C013. It agrees with the sinc-DVR energies within the frozen oracle tolerance, while both energies differ from the ZJJ1 Figure 2.1 caption beyond that tolerance. See `results/verification/Q003.json` and `results/verification/Q003_comparison.json`. Referee review of the caption's numerical precision is pending.
