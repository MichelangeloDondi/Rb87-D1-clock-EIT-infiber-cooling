# 0. EIT cooling theory: the D1 line of ⁸⁷Rb

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.15 Hyperfine structure and Zeeman sublevels](#015-hyperfine-structure-and-zeeman-sublevels) · [0.16 The clock pair and the clock field](#016-the-clock-pair-and-the-clock-field) · [0.17 Light along the fiber and its selection rules](#017-light-along-the-fiber-and-its-selection-rules) · [0.18 Leaks out of the clock pair and repumpers](#018-leaks-out-of-the-clock-pair-and-repumpers) · [0.19 The light shifts of the lattice](#019-the-light-shifts-of-the-lattice) · [References](#references)
<!-- end contents -->

## 0.15 Hyperfine structure and Zeeman sublevels

The D1 line joins 5S₁/₂ and 5P₁/₂, both with the electronic angular momentum J = 1/2, and ⁸⁷Rb has the nuclear spin I = 3/2. In each level the hyperfine interaction couples J and I into the total angular momentum F = I ± 1/2, F = 1 and 2, each with 2F + 1 sublevels |F, m_F⟩, which a magnetic field B along the quantization axis splits. In the basis |m_J⟩|m_I⟩ the Hamiltonian of each level is

```math
H_L = \frac{\hbar\omega_\mathrm{hfs}}{2}\mathbf{I}\cdot\mathbf{J} + \mu_B B\left(g_J J_z + g_I I_z\right), \qquad (0.30)
```

with I and J in units of ħ, ω_hfs the hyperfine splitting of the level, ω_hfs/2π = <!--v:hfs_ground-->6.835<!--/v--> GHz in 5S₁/₂ and ω′_hfs/2π = <!--v:hfs-->816.66<!--/v--> MHz in 5P₁/₂ (ħω_hfs/2 is the hyperfine constant of a level with J = 1/2 and I = 3/2), μ_B the Bohr magneton, and g_J and g_I the electronic and nuclear g-factors [1]. A field along z conserves m_F = m_J + m_I, so that Eq. (0.30) splits into blocks of at most two states, and its eigenvalues are the formula of Breit and Rabi [2, 1] ([Appendix D](APPENDIX.md#d-the-breitrabi-formula-and-the-clock-field)),

```math
E(F = I \pm \tfrac{1}{2}, m_F) = -\frac{\hbar\omega_\mathrm{hfs}}{2(2I + 1)} + g_I\mu_B m_F B \pm \frac{\hbar\omega_\mathrm{hfs}}{2}\sqrt{1 + \frac{4m_F x}{2I + 1} + x^2}, \qquad x = \frac{(g_J - g_I)\mu_B B}{\hbar\omega_\mathrm{hfs}}. \qquad (0.31)
```

The shared code diagonalizes the same Hamiltonian with the Stark term of the lattice light ([`core/structure.py`](../../core/structure.py)), and its energies agree with Eq. (0.31) without the lattice light to <!--v:br_dev-->2 × 10⁻⁶<!--/v--> Hz up to <!--v:B_max-->40<!--/v--> G ([validation](VALIDATION.md#the-sublevels-in-the-field)). For x ≪ 1, which holds up to tens of gauss in both levels, each sublevel moves linearly with the field,

```math
E(F, m_F) \simeq E_F + g_F\mu_B m_F B, \qquad g_{F = I \pm 1/2} = g_I \pm \frac{g_J - g_I}{2I + 1}, \qquad (0.32)
```

with g_F = <!--v:gF2-->+0.4998<!--/v--> for F = 2 and <!--v:gF1-->−0.5018<!--/v--> for F = 1 in 5S₁/₂, and <!--v:gF2e-->+0.1658<!--/v--> and <!--v:gF1e-->−0.1677<!--/v--> in 5P₁/₂. The ground sublevels move by about <!--v:zeeman_ground-->0.70<!--/v--> MHz/G per unit of m_F and those of 5P₁/₂ by about <!--v:zeeman_excited-->0.23<!--/v--> MHz/G, the two hyperfine levels of each in opposite directions (Fig. 0.9a, b).

![The sublevels of the D1 line in a magnetic field](../images/fig9_zeeman.png)

*__Fig. 0.9. The sublevels of the D1 line in a magnetic field.__ From the diagonalization of Eq. (0.30), without the lattice light. (a, b) The Zeeman shifts of the sublevels of 5S₁/₂ and 5P₁/₂ against the field along the fiber, F = 2 solid and F = 1 dashed, with the clock pair and the second pair (Sect. 0.20) and their excited sublevels in color, from 0 to <!--v:B_max-->40<!--/v--> G. (c) The change of the frequency of the clock pair against the field, from the diagonalization at the depth of the lattice and from its expansion to second order, Eq. (0.33), with the clock field B₀ (dotted). (d) The sensitivity to the field of the two-photon frequency of the clock pair and of the second pair, Eq. (0.36), in Hz per mG.*

**Discussion.** The sublevels of F = 1 and F = 2 move in opposite directions because the electron spin points the other way relative to F in the two levels: g_F ≃ ±1/2. Every transition of the D1 line therefore moves with the field by an amount set by m_F and m_F′, and the selection rules of Sect. 0.17 decide which transitions each tone drives.

## 0.16 The clock pair and the clock field

The two sublevels |1,−1⟩ and |2,+1⟩ have g_F m_F ≃ +1/2 both, and move together to first order in B (Fig. 0.9a): their frequency difference, the frequency of the Raman transition that the probe and the control drive, depends on the field only through the small difference of their g-factors, 2g_I, and through the curvature of Eq. (0.31). Expanded to second order,

```math
\omega_\mathrm{clock}(B) \simeq \omega_\mathrm{hfs} + \frac{2g_I\mu_B B}{\hbar} + \frac{3}{8}\frac{(g_J - g_I)^2\mu_B^2B^2}{\hbar^2\omega_\mathrm{hfs}}, \qquad (0.33)
```

a linear term of <!--v:clock_linear-->−2.79<!--/v--> kHz/G and a quadratic one of <!--v:clock_quad-->431<!--/v--> Hz/G². The frequency is stationary at the clock field

```math
B_0 = -\frac{8}{3}\frac{g_I\hbar\omega_\mathrm{hfs}}{(g_J - g_I)^2\mu_B}, \qquad (0.34)
```

which gives B₀ = <!--v:clock_estimate-->3.229<!--/v--> G. The diagonalization at the depth of the lattice, which keeps every order in B, gives <!--v:clock_field-->3.229<!--/v--> G (Fig. 0.9c). There a field noise moves the two-photon resonance of the clock pair only at second order, which is why chapter 5 holds the field at B₀. At <!--v:hf_B_short-->30<!--/v--> G the clock pair moves by <!--v:clock_slope30-->23<!--/v--> Hz/mG, and near zero field by <!--v:clock_slope0-->2.8<!--/v--> Hz/mG (Fig. 0.9d).

**Discussion.** The clock pair gives the Λ system a two-photon resonance almost insensitive to the field at every field of this study, so that the narrow resonance stays where the control places it. Chapters 6 and 7 find that the best field is not B₀: the clock pair is insensitive enough everywhere, and the field is better used on the other sublevels ([Sect. 0.21](TWO_FIELD_OPTIMA.md#021-the-optimum-near-zero-field)).

## 0.17 Light along the fiber and its selection rules

Inside a hollow-core fiber, light travels only along the fiber axis z, and the guided LP01 mode is close to a plane wave: its 1/e² radius w = <!--v:mode_um-->19<!--/v--> µm spans many wavelengths, so its polarization is transverse to z. The longitudinal field component is of order 1/(kw) ≈ <!--v:longitudinal-->7 × 10⁻³<!--/v--> of the transverse one and vanishes on the axis by symmetry. The magnetic field that sets the quantization axis is applied along the same axis, with coils coaxial with the fiber. A polarization transverse to the quantization axis has only σ⁺ and σ⁻ components, so every beam drives transitions with Δm_F = ±1 and none with Δm_F = 0 (π), and a circularly polarized beam drives σ⁺ or σ⁻ alone.

The probe is σ⁺ and drives |1, m⟩ → |F′, m + 1⟩, and the control is σ⁻ and drives |2, m⟩ → |F′, m − 1⟩. They meet at |2′,0⟩ from |1,−1⟩ and |2,+1⟩, the clock Λ system, with the line strengths <!--v:dip_probe-->1/12<!--/v--> on the probe leg and <!--v:dip_control-->1/4<!--/v--> on the control leg, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|². Each tone drives every other transition its polarization allows, to both excited hyperfine levels, each at its own detuning, which Fig. 3.1 and Table 3.2 of [chapter 3](../../03_d1_manifold/details/MODEL.md) list.

A field component B_t transverse to the fiber tilts the quantization axis by the angle θ_B = arctan(B_t/B) away from the beams. Along the field, each beam then acquires a π component of relative amplitude sin θ_B/√2 and a component of the opposite circular polarization of relative amplitude sin²(θ_B/2), which open transitions out of the dark state. Chapter 6 models a transverse field and computes the effect of field noise.

**Discussion.** The field along the fiber selects the clock Λ system: with pure σ⁺ and σ⁻ light, the probe and the control reach |2′,0⟩ only from |1,−1⟩ and |2,+1⟩. The same selection rules make them drive a second Λ system, one unit of m_F higher (Sect. 0.20).

## 0.18 Leaks out of the clock pair and repumpers

The excited state |2′,0⟩ decays to every ground sublevel it is coupled to by a dipole: to |1,−1⟩ with the branching ratio <!--v:br_1m1-->1/12<!--/v-->, to |2,+1⟩ with <!--v:br_2p1-->1/4<!--/v-->, and outside the clock pair to |1,0⟩ with <!--v:br_10-->1/3<!--/v-->, to |1,+1⟩ with <!--v:br_1p1-->1/12<!--/v--> and to |2,−1⟩ with <!--v:br_2m1-->1/4<!--/v-->. Two thirds of its decays leave the clock pair. The off-resonant excitation of the clock states by the other transitions of the tones adds further leaks, to every ground sublevel.

The tones themselves bring most of these atoms back. The control drives |2,−1⟩, |2,0⟩ and |2,+2⟩ to F′ = 2 at nearly its detuning Δ, and the probe drives |1,+1⟩ and |1,0⟩. No σ⁻ transition leaves |2,−2⟩: the F = 2 repumper, σ⁺ and tuned near the transitions from F = 2 to F′ = 1, empties it. The atoms that fall into |1,0⟩ meet the second Λ system of the probe and the control, |1,0⟩–|2′,+1⟩–|2,+2⟩, which can cool them where they are ([Sect. 0.20](TWO_FIELD_OPTIMA.md#020-the-second-λ-system)). Chapters 3 and 4 add the repumping tones and every eliminated coupling, and [DESIGN.md](../../DESIGN.md#sign-of-the-acousto-optic-frequency-shift) states which tone empties which sublevel at the optima.

**Discussion.** Every leak costs heating: each photon scattered outside the dark state kicks the atom, and an atom outside the clock pair is not cooled until it returns. A good configuration either returns the leaked atoms quickly or cools them where they land. The two optima of the field found in chapters 6 and 7 are these two strategies (Sects. 0.21 and 0.22).

## 0.19 The light shifts of the lattice

The <!--v:trap_nm-->1064<!--/v--> nm lattice light shifts the levels of the D1 line by their scalar polarizabilities, the ground level down by the depth U of the lattice and the excited level up [3, 4]:

```math
\Delta E(5S_{1/2}) = -U, \qquad \Delta E(5P_{1/2}) = +\frac{\left|\alpha(5P_{1/2})\right|}{\alpha(5S_{1/2})}U, \qquad (0.35)
```

with α the scalar polarizabilities at the wavelength of the lattice. At the antinode on the axis U/h = <!--v:U_ground-->11.19<!--/v--> MHz and the excited level moves up by <!--v:U_excited-->20.10<!--/v--> MHz, so that the D1 transition moves up by <!--v:U_D1-->31.29<!--/v--> MHz, equally for every pair of sublevels. Both levels have J = 1/2, so the electronic part of the polarizability has no tensor term, and the vector term vanishes for the linear polarization of the lattice. The ground hyperfine interval changes by <!--v:U_hfs-->−0.67<!--/v--> kHz through the small dependence of the polarizability on F, and a circular component A of the lattice polarization would split the ground sublevels as a field of A × <!--v:circ-->0.169<!--/v--> G along the fiber would ([chapter 5, Appendix A](../../05_stark_zeeman/details/APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)).

**Discussion.** The lattice light moves every transition of the D1 line by the same amount, which the detuning Δ, referred to the shifted transition, absorbs, and it leaves the two-photon resonances almost unchanged. The shared code diagonalizes the hyperfine, Zeeman and Stark terms together for every computation and every figure from chapter 5 on.

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
2. G. Breit and I. I. Rabi, Phys. Rev. **38**, 2082 (1931).
3. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
4. F. Le Kien, P. Schneeweiss, and A. Rauschenbeutel, Eur. Phys. J. D **67**, 92 (2013).
