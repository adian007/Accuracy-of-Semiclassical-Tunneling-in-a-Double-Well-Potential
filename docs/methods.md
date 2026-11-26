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
