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
