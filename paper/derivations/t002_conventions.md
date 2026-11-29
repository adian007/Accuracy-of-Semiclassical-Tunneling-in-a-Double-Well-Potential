# Double-well convention and prefactor checks

## Action and change of coordinates

For the quartic potential λ(x²−a²)², the curvature at a minimum gives mω² = 8λa². The barrier height is V₀ = λa⁴. Between the minima, √(2mV) = √(2mλ)(a²−x²), so its integral is (4/3)√(2mλ)a³. Substituting the curvature gives S₀ = (2/3)mωa² = 16V₀/(3ω). At unit mass this is ω³/(12λ), as in C001. [Garg, Eqs. (5.1)–(5.3)](https://arxiv.org/pdf/cond-mat/0003115)

Measure x from the barrier and define y = x√(mω/ħ). Then a²mω/ħ = 1/(4g), where g = 2λħ/(m²ω³). The relation q = 1/2 + √g y gives −(g/2)d²/dq² + q²(1−q)²/(2g) after division by ħω. This also gives S₀/ħ = 1/(6g). In the Dersy–Schwartz potential, a = m = ω = 1, so g = ħ/4 and the physical energy is ħ times the canonical energy. The ratio in their excited-state formula reduces to (2/g)ᴺ/N!. Turbiner's kinetic coefficient corresponds to m = 1/2 at ħ = 1. [Zinn–Justin and Jentschura I, Eqs. (2.10), (4.18)](https://arxiv.org/html/quant-ph/0501136) · [Dersy and Schwartz, Eq. (1.11)](https://arxiv.org/pdf/2606.05282) · [Turbiner, Eqs. (2)–(3)](https://arxiv.org/html/0907.4485v1)

## Leading prefactors

In Garg's integral for A, mω/√(2mV) = 2a/(a²−x²). Subtracting 1/(a−x) leaves 1/(a+x), with integral ln 2, as in C006. Substituting this and mωa² = 3S₀/2 in Garg's closed form gives 2ħω√(6S₀/(πħ)) exp(−S₀/ħ). Substituting g gives the C002 splitting 2ħωξ(g). For C005, the LL and corrected WKB expressions share an action, so their ratio is the ratio of prefactors, √(e/π). This compares the two WKB formulas at their common turning-point energy. [Garg, Eqs. (1.1), (1.4)–(1.6), (5.4)–(5.5), (B1)–(B2)](https://arxiv.org/pdf/cond-mat/0003115) · [Zinn–Justin and Jentschura II, Eqs. (8.1), (8.13a)](https://arxiv.org/html/quant-ph/0501137)

## Loop corrections within the one-instanton sector

Let Eₚ solve B(Eₚ,g) = 1/2. Linearize the reciprocal gamma factor in the quantization condition using 1/Γ(z) = z + O(z²). At Eₚ, the power of −2/g is fixed by B = 1/2. Thus the term multiplying 2ξ(g) in the splitting is exp(−[A(Eₚ,g)−1/(3g)]/2) divided by ∂ₑB(Eₚ,g). Solving the perturbative condition to first order gives Eₚ = 1/2 − g + O(g²), sufficient for the series through g² because the E-dependent terms in A and ∂ₑB start at order g. Expanding both factors and multiplying gives the g and g² coefficients in the C003 and C004 artifact. Converting with g = ħ/(6S₀) gives the inverse-action coefficients. [Zinn–Justin and Jentschura I, Eqs. (2.22), (2.24a–b), (2.25)](https://arxiv.org/pdf/quant-ph/0501136#page=12) · [Zinn–Justin and Jentschura II, Eq. (8.13a)](https://arxiv.org/html/quant-ph/0501137)

The two-loop diagram sum agrees exactly with the converted coefficient. The independent three-loop diagram integration agrees within the precision reported by its authors. [Wöhler and Shuryak, Eqs. (8)–(11)](https://arxiv.org/pdf/hep-ph/9402287#page=4) · [Escobar-Ruiz, Shuryak and Turbiner, Eqs. (12)–(13)](https://arxiv.org/pdf/1501.03993#page=6)
