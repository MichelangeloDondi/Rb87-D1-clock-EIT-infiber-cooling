# Appendix 3. D1-manifold model

<!-- begin nav -->
[← 2. Lattice-site motion](../02_lattice_motion/README.md) · [3. D1 manifold](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [4. Single-laser tone generation →](../04_eom_aom/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Sublevels and couplings](#a-sublevels-and-couplings) · [B. Coherent block](#b-coherent-block) · [C. Adiabatic elimination of off-resonant couplings](#c-adiabatic-elimination-of-off-resonant-couplings) · [D. Block-diagonal density matrix](#d-block-diagonal-density-matrix) · [E. Optimum search](#e-optimum-search) · [F. Atomic data](#f-atomic-data) · [References](#references)
<!-- end contents -->

## A. Sublevels and couplings

The ground level 5S₁/₂ has the eight sublevels |F, m_F⟩ with F = 1, 2. The excited level 5P₁/₂ has the eight sublevels |F′, m_F′⟩ with F′ = 1, 2. Their energies E_g and E_e and the dipole matrix elements

```math
A_q[e, g] = \frac{\langle e|d_q|g\rangle}{\langle J\|er\|J'\rangle} \qquad (A1)
```

follow from the diagonalization of the hyperfine, Zeeman and Stark terms in the basis |m_J⟩|m_I⟩ ([`core/structure.py`](../../core/structure.py)). In this chapter the field and the lattice light are absent, so the sublevels of each hyperfine level are degenerate. The decay rate from e to g is Γ Σ_q |A_q[e, g]|². These rates sum to Γ over g.

A tone has the frequency f, measured from the D1 line between the hyperfine centers of gravity. Its polarization is q (+1 for σ⁺, −1 for σ⁻). Its direction is ζ = ±1 along the axis. Its reduced Rabi frequency is Ω₀ = ⟨J‖er‖J′⟩E₀/ħ. The tone drives every transition g → e with A_q[e, g] ≠ 0. The Rabi frequency and the detuning of each transition (both angular frequencies) are

```math
\Omega_{ge} = \Omega_0 A_q[e, g], \qquad D_{ge} = 2\pi f - \frac{E_e - E_g}{\hbar}, \qquad (A2)
```

The tone imparts the recoil exp[isη(a + a†)] on absorption.

For instance, the control drives |2,+1⟩ → |1′,0⟩ 817 MHz further from resonance than |2,+1⟩ → |2′,0⟩. The control also drives the transitions from the F = 1 ground sublevels 5.9 to 6.8 GHz below resonance. On the transitions to F′ = 1 neither repumper excites a clock state. A σ⁻ tone cannot drive |1,−1⟩ to m′ = −2 within F′ = 1. A σ⁺ tone cannot drive |2,+1⟩ to m′ = +2 within F′ = 1. Both repumpers drive the clock states through F′ = 2, about 817 MHz further from resonance ([Table 3.1](README.md#optimum)).

## B. Coherent block

The probe on |1,−1⟩ → |2′,0⟩ and the control on |2,+1⟩ → |2′,0⟩ form the Λ system of the theory and of chapters 1 and 2. These two couplings enter the Hamiltonian in the frame rotating with the two tones, exactly as in Eq. (T.17). They carry the recoil of the absorbed photon. The three states form the coherent block. Its density matrix is evolved by the master equation, including all motional coherences.

## C. Adiabatic elimination of off-resonant couplings

Every other coupling of a tone to a transition is detuned from resonance or drives a sublevel that is only transiently populated. Each is eliminated adiabatically as a driven two-level transition from g to e in the steady state [1]. It shifts the energy of g by

```math
\delta E_g = \frac{\hbar\Omega_{ge}^2 D_{ge}}{\Gamma^2 + 2\Omega_{ge}^2 + 4D_{ge}^2} \qquad (A3)
```

and excites it at the rate

```math
\kappa_{ge} = \frac{\Gamma\Omega_{ge}^2}{\Gamma^2 + 2\Omega_{ge}^2 + 4D_{ge}^2}, \qquad (A4)
```

after which e decays to each ground sublevel g′ through a photon of polarization q′. The branching ratio is |A_{q′}[e, g′]|². The emitted photon imparts the recoil exp[−iηu(a + a†)]. The projection u of its direction on the axis is distributed as 3(1 + u²)/8 for σ photons and 3(1 − u²)/4 for π photons. Each eliminated process is a jump of the master equation from g to g′ with the rate κ_ge|A_{q′}[e, g′]|² and the recoil exp[i(ζ − u)η(a + a†)]. The shifts of |1,−1⟩ and |2,+1⟩ enter the Hamiltonian of the coherent block, and the rates enter its decay operator.

The eliminated couplings also shift the excited sublevel |2′,0⟩ of the coherent block. The tones that couple it to the other ground sublevels shift it, each by −ħΩ_ge²/4D_ge for a large detuning. At the optimum the largest of these shifts comes from the <!--v:e_dominant-->control<!--/v-->. Their sum is h × <!--v:e_shift-->+1.4<!--/v--> kHz. This sum changes Δ by the opposite amount. Through dδ₊/dΔ = [Δ/(Δ² + Ω²)^{1/2} − 1]/2 it moves the narrow resonance by <!--v:e_narrow-->5.6<!--/v--> Hz, far below its width γ₊/2π = <!--v:width-->22.63<!--/v--> kHz. The model neglects this shift.

The shifts of Eq. (A3) move the two clock states by different amounts and change the two-photon detuning between them to

```math
\delta_\mathrm{eff} = \delta + \frac{\delta E_{|1,-1\rangle} - \delta E_{|2,+1\rangle}}{\hbar}, \qquad (A5)
```

The narrow resonance lies on the red sideband of the carrier when

```math
\delta_+ - \delta_\mathrm{eff} = \omega_z. \qquad (A6)
```

The settings are therefore expressed through δ_eff and not through δ.

## D. Block-diagonal density matrix

Two tones couple two ground sublevels through a common excited sublevel. The frequency difference of the tones must depart from the sublevel splitting by much more than the Raman coupling of the pair and the optical pumping rates of both sublevels. Otherwise the tones form a two-photon resonance between the sublevels. Every pair of tones other than the probe–control pair is held away from such a resonance. The processes these tones drive therefore add incoherently. The probe–control pair forms the coherent block. Under this condition no term of the master equation creates coherences between the coherent block and any other ground sublevel or between two other ground sublevels. The Hamiltonian is block diagonal. Every jump carries the population of one sublevel into one sublevel. A spontaneous photon of given polarization can also leave a coherence between two ground sublevels of different hyperfine levels. That coherence rotates at the hyperfine frequency of 6.8 GHz and is dropped (the secular approximation). The density matrix stays block diagonal. One block holds the three states of the Λ system. Each of the six other ground sublevels has its own block. Each block carries its full motional density matrix. [`core/lindblad.py`](../../core/lindblad.py) evolves only these blocks (`BlockLindblad`), at a cost close to that of chapter 1.

[`core/d1.py`](../../core/d1.py) checks the condition at every evaluation. The check refuses settings at which any pair of tones other than the probe–control pair comes within 5 MHz of a two-photon resonance. The validation reports the smallest such detuning at the optimum. Without this check the two repumpers tuned to their transitions to F′ = 1 form such a resonance between F = 1 and F = 2. Atoms would then be pumped into a dark superposition that the incoherent treatment cannot describe.

At zero field the probe and the control also form a second Λ system, |1,0⟩ → |2′,1⟩ ← |2,+2⟩. Both Λ systems interfere through |1′,0⟩ and |1′,1⟩. The probe and the control are two-photon resonant on these paths as well, at the same δ. This chapter treats them incoherently by construction. Later chapters add them (Table A3.2).

| chapter | adds |
|---|---|
| 5 | the detuning of the second Λ system with the magnetic field |
| 6 | the dark resonance of the second Λ system |
| 7 | the interference through F′ = 1 |

*Table A3.2. The chapters that add the paths treated incoherently here.*

The [validation](VALIDATION.md) quantifies the interference through |1′,0⟩ at the optimum.

## E. Optimum search

The search over the eight settings uses the coordinates log₁₀Δ and log₁₀(Ω_p/Ω_c) together with ε and δ_eff. It also uses the detuning and log₁₀ of the Rabi frequency of each repumper. Here ε is the offset of the narrow resonance from the red sideband,

```math
\delta_+ = \omega_z + \delta_\mathrm{eff} + \varepsilon. \qquad (A7)
```

At each iteration the parallel pattern search of [`core/manifold.py`](../../core/manifold.py) evaluates ⟨n⟩ after 10 ms at the sixteen points x ± h_i e_i. The search moves to the best of them if it lowers log⟨n⟩ by more than 10⁻⁴. Otherwise it halves every step h_i. It ends when each step is below its tolerance. The search for the initial temperature of 200/30 µK begins at the optimum of chapter 2. The repumpers start at their first settings. The F = 1 repumper is 10 MHz below its transition to F′ = 1. The F = 2 repumper is 10 MHz above its transition to F′ = 1. Both are at Ω₀/2π = 1 MHz. The searches for the initial temperatures of 100/15 and 400/60 µK begin at the optimum for 200/30 µK, with steps four times smaller. The repumper detunings end on the grid of their first steps, at 0 and 10 MHz. The reason is that no step of either repumper down to the tolerance of 1 MHz lowers log⟨n⟩ by more than 10⁻⁴.

## F. Atomic data

Every atomic quantity of the model comes from the literature, from this chapter on and in the three-level model of chapters 1 and 2. The table names the value the model uses where the sources disagree beyond their uncertainties, as for A(5P₁/₂).

<!-- begin atomic_data -->
| quantity | value | source |
|---|---|---|
| mass of ⁸⁷Rb | 86.909 180 520(15) u | [Steck], Table 2 |
| nuclear spin I | 3/2 | [Steck], Table 2 |
| nuclear g-factor g_I | −0.000 995 141 4(10) | [Steck], Table 6 |
| D1 line, 5S₁/₂ → 5P₁/₂: frequency of the hyperfine centers of gravity | 377.107 463 380(11) THz | [Steck], Table 4, and [Barwood] |
| D1 line: vacuum wavelength | 794.978 851 156(23) nm | [Steck], Table 4 |
| natural linewidth Γ/2π of 5P₁/₂ | 5.7500(56) MHz | [Steck], Table 4 |
| reduced dipole matrix element ⟨J = 1/2‖er‖J′ = 1/2⟩ | 2.5377(12) × 10⁻²⁹ C m, used as 2.537 × 10⁻²⁹ C m | [Steck], Table 7 |
| ground hyperfine splitting, 2A(5S₁/₂) | 6.834 682 610 904 290(90) GHz | [Steck], Table 5, and [Bize] |
| hyperfine constant A(5P₁/₂) | 408.330(56) MHz, against 407.25(63) MHz in [Steck], Table 5, and 406.147(15) MHz in [Banerjee] | [Maric] |
| electronic g-factors g_J(5S₁/₂) and g_J(5P₁/₂) | 2.002 331 070(26) and 0.666 | [Steck], Table 6 |
| D2 line, for the light shifts of the lattice: frequency, Γ/2π, reduced dipole | 384.230 484 468 5(62) THz, 6.0666 MHz, 3.584 × 10⁻²⁹ C m | [Steck] |
| scalar polarizability α(5S₁/₂) at 1064 nm | 687.3 a.u. | [Chen] |
| scalar polarizability α(5P₁/₂) at 1064 nm | −1235 a.u., a sum over states with the reduced matrix elements of [Arora] | [Arora] |

*Table A3.1. The atomic data of the study, with the value each source gives. Where the model uses a different value, the table gives it too ([`core/constants.py`](../../core/constants.py)).*

Sources of Table A3.1:

- [Steck] D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
- [Barwood] G. P. Barwood, P. Gill, and W. R. C. Rowley, Appl. Phys. B **53**, 142 (1991).
- [Bize] S. Bize, Y. Sortais, M. S. Santos, C. Mandache, A. Clairon, and C. Salomon, Europhys. Lett. **45**, 558 (1999).
- [Maric] M. Maric, J. J. McFerran, and A. N. Luiten, Phys. Rev. A **77**, 032502 (2008).
- [Banerjee] A. Banerjee, D. Das, and V. Natarajan, Europhys. Lett. **65**, 172 (2004).
- [Chen] Y.-J. Chen, L. F. Gonçalves, and G. Raithel, Phys. Rev. A **92**, 060501(R) (2015).
- [Arora] B. Arora and B. K. Sahoo, Phys. Rev. A **86**, 033416 (2012); **99**, 049901(E) (2019).
<!-- end atomic_data -->

## References

1. C. Cohen-Tannoudji, J. Dupont-Roc, and G. Grynberg, *Atom–Photon Interactions* (Wiley, New York, 1992).
