# Appendix 5. Shifted sublevels

<!-- begin nav -->
[← 4. Single-laser tone generation](../04_eom_aom/README.md) · [5. Zeeman and Stark shifts](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [6. Second dark resonance →](../06_second_dark_state/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Hyperfine, Zeeman and Stark terms](#a-hyperfine-zeeman-and-stark-terms) · [B. Clock field](#b-clock-field) · [C. Settings](#c-settings) · [References](#references)
<!-- end contents -->

## A. Hyperfine, Zeeman and Stark terms

In the basis |m_J⟩|m_I⟩ of each fine-structure level, the Hamiltonian has three terms. The first is A I·J, the hyperfine term. The second is the Zeeman term μ_B(g_J J_z + g_I I_z)B with the field along the fiber axis, in the convention and with the constants of [2]. The third is the Stark term of the lattice light ([`core/structure.py`](../core/structure.py)). The light field E = (ℰ/2)u e^{−iωt} + c.c. has the unit polarization vector u. The Stark term of a hyperfine level F then has a scalar, a vector and a tensor part [1]:

```math
V = -\frac{|\mathcal{E}|^2}{4}\left[\alpha_s - i\alpha_v\frac{(\mathbf{u}^*\times\mathbf{u})\cdot\mathbf{F}}{2F} + \alpha_t\frac{3\left[(\mathbf{u}^*\cdot\mathbf{F})(\mathbf{u}\cdot\mathbf{F}) + (\mathbf{u}\cdot\mathbf{F})(\mathbf{u}^*\cdot\mathbf{F})\right] - 2\mathbf{F}^2}{2F(2F - 1)}\right], \qquad (A1)
```

with α_s, α_v and α_t the scalar, vector and tensor polarizabilities of the level at the frequency of the light. The model treats the three parts as Table A5.1 lists, at the depth U of the lattice at the antinode on the axis.

| part of the light shift | 5S₁/₂ | 5P₁/₂ |
|---|---|---|
| scalar | −U = <!--v:U_ground-->−11.19<!--/v--> MHz | +\|α(5P₁/₂)/α(5S₁/₂)\|U = <!--v:U_excited-->+20.10<!--/v--> MHz |
| scalar, dependence on F | −Uε_F, from the D1 and D2 lines: the hyperfine interval changes by <!--v:U_hfs-->−0.67<!--/v--> kHz | omitted |
| tensor | zero in the electronic part, since J = 1/2. The part that the hyperfine interaction admits for F ≥ 1 is neglected | the same |
| vector | zero for the linear polarization assumed | the same |

*Table A5.1. The light shift of the lattice at the antinode on the axis, and how the model treats each part.*

The D1 transition therefore moves up by <!--v:U_D1-->31.29<!--/v--> MHz at the antinode. An error of 1 percent in α(5P₁/₂) would move it by <!--v:U_err-->0.20<!--/v--> MHz, small against the detuning Δ. A circular component of the lattice light at the atoms would add a vector shift. Light with a degree of circular polarization A splits the sublevels of 5S₁/₂ as a magnetic field of A × <!--v:circ-->0.169<!--/v--> G along the fiber would. That field acts on the electron spin and follows from the D1 and D2 lines with the counter-rotating terms (`circular_field_G`). For A = 1 percent the equivalent field is <!--v:circ_pc-->1.7<!--/v--> mG. The polarization of the lattice light therefore enters the field budget of chapters 6 and 7.

The field splits the sublevels of each hyperfine level by about 0.7 MHz/G in the ground state and 0.23 MHz/G in F′ = 2. With the tensor part of the Stark shift neglected, the hyperfine, Zeeman and Stark terms commute with the total projection m_F. The Hamiltonian is therefore diagonalized in each subspace of fixed m_F. Each eigenstate keeps the name |F, m_F⟩ of the field-free state with which it overlaps most. The dipole matrix elements A_q[e, g] of Eq. (A1) of chapter 3 are computed between these eigenstates.

## B. Clock field

The two clock states |1,−1⟩ and |2,+1⟩ shift with the field by nearly the same amount. The frequency of the clock transition depends on B through the second-order Zeeman shift and the small difference of the nuclear contributions. The field B₀ at which this frequency is stationary,

```math
\frac{d\nu}{dB} = 0, \qquad (B1)
```

is found numerically from the diagonalization at the lattice depth of the study ([`core/structure.py`](../core/structure.py), `clock_field`) and is quoted in the chapter. At this field, field noise shifts the clock transition only to second order. The two-photon resonance of the cooling therefore stays stable against field fluctuations.

## C. Settings

The settings are those of chapter 4. The detuning Δ is referred to the shifted transition |2,+1⟩ → |2′,0⟩. The two-photon detuning δ_eff is that between the clock states shifted by the field, the lattice and the eliminated couplings. The searches begin as follows:

| initial temperature | the search begins at | steps |
|---|---|---|
| 200/30 µK | the optimum of chapter 4 | — |
| 100/15 and 400/60 µK | the optimum for 200/30 µK | four times smaller |

Every search uses the pattern search (Appendix D of chapter 4) with the doubling steps from its first iteration.

## References

1. F. Le Kien, P. Schneeweiss, and A. Rauschenbeutel, Eur. Phys. J. D **67**, 92 (2013).
2. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
