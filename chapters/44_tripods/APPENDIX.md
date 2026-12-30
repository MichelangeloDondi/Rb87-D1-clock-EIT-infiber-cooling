# Appendix 44. The resonances of a tripod

<!-- begin nav -->
[← 43. Estimators of the axial occupation](../43_claims/README.md) · [44. Tripods and double EIT](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [45. Raman pulses with the light of the lattice →](../45_lattice_light/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The excitation by a weak probe](#a-the-excitation-by-a-weak-probe) · [B. The two narrow resonances](#b-the-two-narrow-resonances) · [C. The dark point on the blue sideband](#c-the-dark-point-on-the-blue-sideband) · [D. The second control in ⁸⁷Rb](#d-the-second-control-in-⁸⁷rb) · [E. The branches across the core](#e-the-branches-across-the-core)
<!-- end contents -->

## A. The excitation by a weak probe

The probe couples |1⟩ to |e⟩ with the Rabi frequency Ω₁, and the controls couple |2⟩ and |3⟩ to |e⟩ with Ω₂ and Ω₃. The first control stands Δ above its transition. The probe stands x above the two-photon resonance of |1⟩ with |2⟩, and the second control places the resonance with |3⟩ at x = s. For a weak probe the amplitude of |1⟩ stays one, and the stationary amplitudes of the others obey

```math
\left( \Delta + x + \frac{i\Gamma}{2} \right) c_e = \frac{\Omega_1}{2} + \frac{\Omega_2}{2} c_2 + \frac{\Omega_3}{2} c_3, \qquad x c_2 = \frac{\Omega_2}{2} c_e, \qquad (x - s) c_3 = \frac{\Omega_3}{2} c_e. \qquad (\text{A}44.1)
```

The solution is c_e = Ω₁/2D with

```math
D(x) = \Delta + x + \frac{i\Gamma}{2} - \frac{\Omega_2^2}{4x} - \frac{\Omega_3^2}{4(x - s)}. \qquad (\text{A}44.2)
```

With the light shifts δ₂ = Ω₂²/4Δ and δ₃ = Ω₃²/4Δ this is Eq. (44.1).

## B. The two narrow resonances

For |x| far below Δ the real part of D vanishes where δ₂/x + δ₃/(x − s) = 1. This is a quadratic equation in x, whose solutions are Eq. (44.2). Near one of them the real part of D grows with the slope

```math
\frac{d \mathrm{Re} D}{dx} \simeq \Delta \left[ \frac{\delta_2}{x^2} + \frac{\delta_3}{(x - s)^2} \right], \qquad (\text{A}44.3)
```

while the imaginary part stays Γ/2. Each resonance is therefore a Lorentzian of the full width

```math
\gamma_\pm = \frac{\Gamma}{\Delta} \left[ \frac{\delta_2}{x_\pm^2} + \frac{\delta_3}{(x_\pm - s)^2} \right]^{-1}. \qquad (\text{A}44.4)
```

With one control x₊ = δ₂ and γ₊ = Γδ₂/Δ, the narrow resonance of the Λ system.

## C. The dark point on the blue sideband

The red sideband needs x₊ = ω_z and the blue one s = −ω_z. The condition of Section B at x = ω_z then reads δ₂/ω_z + δ₃/2ω_z = 1, so that

```math
\delta_3 = 2 (\omega_z - \delta_2). \qquad (\text{A}44.5)
```

The figures use the share g of the light shift with δ₂ = (1 − g)ω_z and δ₃ = 2gω_z. The other resonance lies at x₋ = −δ₂, between the blue sideband and the carrier. For a small g it comes close to the blue sideband, which explains the rise of the solid blue line in Fig. 44.2b at 3 percent.

## D. The second control in ⁸⁷Rb

Light along the fiber offers two further ground sublevels that share |2′,0⟩ with the clock pair. σ⁺ light joins |2,−1⟩ to it, and σ⁻ light |1,+1⟩. The figures show the first one. The wide searches of the moving cloud turn the second one off on both lines.

The excited sublevel decays to both. A tripod therefore needs no repumper for its third sublevel, which joins the dark state.

## E. The branches across the core

In ⁸⁷Rb every tone also couples the three ground sublevels to other excited ones. A coupling with the Rabi frequency Ω and the detuning D adds the complex shift

```math
\lambda = \frac{\Omega^2}{4 (D + i\Gamma/2)} \qquad (\text{A}44.6)
```

to its sublevel, whose imaginary part is minus half the loss. The sum over the other couplings gives λ₁, λ₂ and λ₃. For a photon at the frequency ν above that of the probe the amplitude of Eq. (A44.2) becomes

```math
D(\nu) = \Delta_1 + \nu + \lambda_1 + \frac{i\Gamma}{2} - \sum_{j = 2, 3} \frac{\Omega_j^2}{4 (\Delta_1 - \Delta_j + \nu + \lambda_1 - \lambda_j)}, \qquad (\text{A}44.7)
```

with Δ₁, Δ₂ and Δ₃ the detunings of the probe and of the two controls from their transitions to |e⟩. An atom on the red sideband absorbs at ν = ω_z. At each distance from the axis the light has the profile of the mode, and the lattice shifts the line. The dashed lines in Fig. 44.4 are the maxima of 1/|D|².

The repumper on F = 2 drives |2,−1⟩ close to a resonance. The second dark point is therefore broad, and the two branches keep their distance.
