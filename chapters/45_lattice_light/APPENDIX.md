# Appendix 45. The strength of the pulses, the displaced sites and the counting

<!-- begin nav -->
[← 44. Tripods and double EIT](../44_tripods/README.md) · [45. Raman pulses with the light of the lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [46. Cesium in the same lattice →](../46_cesium/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The Raman transition by the vector light shift](#a-the-raman-transition-by-the-vector-light-shift) · [B. The coupling at an antinode](#b-the-coupling-at-an-antinode) · [C. The sweep](#c-the-sweep) · [D. The displaced sites](#d-the-displaced-sites) · [E. The uncertainty of the reading](#e-the-uncertainty-of-the-reading) · [F. The modulator in a lattice beam](#f-the-modulator-in-a-lattice-beam) · [G. A field across the fiber](#g-a-field-across-the-fiber) · [H. The moving pattern](#h-the-moving-pattern) · [References](#references)
<!-- end contents -->

## A. The Raman transition by the vector light shift

The light shift of 5S₁/₂ far from the D lines has a scalar and a vector part [1]. For a field with the positive-frequency amplitude **E** the operator on the electron spin **S** is

```math
H = -\alpha_\mathrm{s} \left[\mathbf{E}^* \cdot \mathbf{E} + 2 i \kappa (\mathbf{E}^* \times \mathbf{E}) \cdot \mathbf{S}\right], \qquad \kappa = \frac{1/\Delta_1 - 1/\Delta_2}{1/\Delta_1 + 2/\Delta_2}. \qquad (\text{A}45.1)
```

Here Δ₁ and Δ₂ are the distances of the light from the two lines, and the terms that rotate against the light are left out. The program keeps them. The contributions of the D1 and the D2 line to it have opposite signs, so that κ measures the fine structure against the detuning.

Two beams along the fiber have the crossed linear polarizations **x** and **y** and the frequencies ω₁ and ω₂. Their cross product points along the fiber and oscillates at ω₁ − ω₂. The scalar part has no such term. With U_i = α_s|E_i|² the oscillating part is

```math
H(t) = 4 \kappa \sqrt{U_1 U_2} S_z \sin\left[(\omega_1 - \omega_2) t - \phi\right], \qquad (\text{A}45.2)
```

which gives Eq. (45.1). Along the field S_z joins sublevels of the same m alone. Its element ⟨2, m|2S_z|1, m⟩ is (1 − m²/4)^(1/2). It is 1 for m = 0 and √3/2 for m = ±1.

## B. The coupling at an antinode

The phase φ of Eq. (A45.2) holds (k₁ ∓ k₂)z. The lattice beam that runs with the second one gives a constant phase, and the other one gives 2k_t z. Both lattice beams have the same strength and are in phase at z = 0, at the atom. Their sum is Eq. (45.2).

In the harmonic site the operator e^{2ik_t z} has the elements of [Appendix 15](../15_raman_thermometry/APPENDIX.md) with the Lamb–Dicke parameter 2k_t z₀ = <!--v:side-->0.16<!--/v-->. At the distance r from the axis the light has the profile p(r) of the mode, and z₀ grows as p^(−1/4). The carrier then has the strength p and the first sideband p^(3/4), in units of their values on the axis.

A modulator leaves a carrier in the second beam besides the line at 6.8 GHz. At the frequency of the lattice this carrier would turn the polarization of the lattice light from place to place, as in Section D. A shift of the second beam by some tens of megahertz averages this out. The scalar light shift of the second beam moves both hyperfine levels alike within 10⁻⁴.

## C. The sweep

A sweep has the constant strength Ω_R but for its edges. Each edge takes a tenth of the time and has the shape of one half of a Blackman pulse. The frequency falls linearly from 345 to 145 kHz below the carrier.

An atom that stays at one place would cross its sideband once. For a rate α of the sweep it changes its level with the probability of Landau and Zener,

```math
P = 1 - \exp\left(-\frac{\pi \Omega_\mathrm{s}^2}{2 \alpha}\right), \qquad (\text{A}45.3)
```

with Ω_s the strength of the sideband. The atoms move across the core with 3 kHz, and their axial frequency crosses that of the light many times during 2 ms. At high power the passages back and forth leave about half of the atoms in each level, which is the limit in Fig. 45.2a.

The program follows <!--v:counted-->880<!--/v--> trajectories of the cloud with the Schrödinger equation of the axial motion and of the two hyperfine levels. It takes the light at 128 distances from the axis, and at 256 for the atoms of n = 0 ([validation](VALIDATION.md#b-the-atoms-of-n--0)).

## D. The displaced sites

Two lattice beams with linear polarizations at the angle θ have the intensity 1 + cos θ cos 2k_t z and the circular part sin θ sin 2k_t z, in units of their sum. The light shift of |F, m⟩ is

```math
U_{F,m}(z) = -\frac{U_0}{2} \left[1 + \cos \theta \cos 2 k_\mathrm{t} z + \kappa g_F m_F \sin \theta \sin 2 k_\mathrm{t} z\right]. \qquad (\text{A}45.4)
```

Its minimum lies at tan 2k_t z = κ g_F m_F tan θ, which is Eq. (45.4) for a small κ. The depth between the maxima and the minima of the intensity falls with cos θ. The calculation keeps the depth of the sites, which takes a power larger by 1/cos θ. The light that then stays in the minima deepens the trap across the core and is left out.

The two sublevels |1,−1⟩ and |2,−2⟩ differ by 3/2 in g_F m_F. A state of one site has the overlap ⟨n′|exp(−iδz p̂/ħ)|n⟩ with those of the other one, and the first sideband has the strength δz/2z₀ of the carrier.

The microwave needs a field across the fiber for |1,−1⟩ → |2,−2⟩. The transition moves by 2.1 kHz/mG, against 1.4 kHz/mG for |1,−1⟩ → |2,−1⟩.

For the EIT cooling the slope of each ground sublevel at the maximum of the intensity is added to the Hamiltonian of the model. The settings of the light stay those for parallel polarizations.

## E. The uncertainty of the reading

The runs on the red sidebands count the share s = cP₁ + b of the atoms, those on the blue ones about c(1 − P₁) + b and those far from every line b. Here P₁ is the share of the excited atoms, c the share that one sweep moves and b the atoms that are in F = 2 without a pulse. The collection leaves 5 × 10⁻⁴ of them there. The red sidebands take 60 percent of the atoms, the runs far from every line 35 percent and the blue sidebands 5 percent.

The curve of Fig. 45.3b adds four errors as squares. These are the counting noise of the three kinds of runs, a change of b by 5 percent, the offset of the frequency by 20 kHz and 2 percent for the orbits of the atoms. For the microwave c is <!--v:mw_one-->27<!--/v--> percent.

## F. The modulator in a lattice beam

The beam from below passes the modulator and then the wave plate. Its field has a part along the polarization of the beam from above, with the amplitude of that beam, and the crossed part iξ. The product of the two polarization components of the lattice light is

```math
E_x^* E_y = i \xi \left[1 + e^{i (2 k_\mathrm{t} z + \beta \sin \omega_\mathrm{m} t)}\right], \qquad (\text{A}45.5)
```

and twice its imaginary part gives Eq. (45.5). The term 1 comes from the modulated beam alone. Its phases cancel, so that the lines of one beam drive no transition. A quarter-wave plate at the angle χ to the linear polarization behind the modulator gives ξ = tan χ, <!--v:arm_plate-->19<!--/v-->° for the ratio of the chapter. The mean of the intensity over a period of the drive is 2 + ξ² + 2J₀(β) cos(2k_t z) in units of the other beam. The interference and with it the squared axial frequency therefore fall by J₀(β).

For a crossed part of the amplitude a and the phase φ against the part along the other beam, the part that oscillates at the frequency of the modulator is

```math
4 a J_1(\beta) \cos(2 k_\mathrm{t} z + \varphi) \sin \omega_\mathrm{m} t \qquad (\text{A}45.6)
```

in units of the vector light shift κU₁ by one circular beam, with z from the maximum of the intensity. The ellipse has a = ξ and φ = 90° and gives −4ξJ₁(β) sin(2k_t z), an odd function without a carrier. Two linear polarizations at an angle have φ = 0, and an even function drives the carrier alone. A line of a second beam with the relative amplitude a′ gives 2a′[1 + exp(2ik_t z)] in the same units, so that the sidebands are equal for a′ = 2ξJ₁(β).

## G. A field across the fiber

The oscillating part of Eq. (A45.2) and the circular part of the lattice light both act along the fiber. In a field along the fiber they are diagonal in m. In a field across it the operator 2S_z becomes 2S_x in the basis of the field and changes m by one. Its elements from |1,−1⟩ are

```math
\langle 2,-2|2S_x|1,-1\rangle = \frac{\sqrt{3}}{2}, \qquad \langle 2,0|2S_x|1,-1\rangle = \langle 1,0|2S_x|1,-1\rangle = \frac{1}{2\sqrt{2}}, \qquad (\text{A}45.7)
```

apart from signs. The first one equals that of |1,−1⟩ → |2,−1⟩ in the field along the fiber. The last one is smaller by √6 and drives |1,−1⟩ → |1,0⟩.

The circular part C acts on every ground sublevel as the magnetic field B_C = κCUp/μ_B along the fiber, which is 0.17 G for C = 1 on the axis. It adds to a field B₀ across the fiber as a vector, and the field at the atom grows by

```math
\delta B = \frac{B_C^2}{2 B_0}. \qquad (\text{A}45.8)
```

For C = 0.8 and B₀ = 3 G this is 3 mG, or <!--v:vec_across-->6<!--/v--> kHz on |1,−1⟩ → |2,−2⟩, which moves by 2.1 kHz/mG.

The field turns by 90° after the cooling. The atoms stay in their sublevel when this takes much longer than a Larmor period of 0.5 µs.

## H. The moving pattern

The part of the second beam with the polarization of the lattice has the light shift U_w. With that of the lattice beam from above, U₁, it gives the potential

```math
V(z, t) = -2 \sqrt{U_1 U_\mathrm{w}} \cos\left(2 k_\mathrm{t} z - \Omega t\right), \qquad (\text{A}45.9)
```

with Ω the difference of the two frequencies. It pulls the atom with the force F₀ sin Ωt, where F₀ = 4k_t(U₁U_w)^(1/2). For Ω far above the axial frequency the atom follows with the small velocity F₀/mΩ. When the pattern appears at once, an oscillation of this velocity remains. The mean over its phases is

```math
\langle n \rangle = \left(\frac{F_0}{2 m \Omega \omega_z z_0}\right)^2, \qquad (\text{A}45.10)
```

which falls as Ω⁻². At 110 MHz it is <!--v:beat_formula-->4 × 10⁻⁷<!--/v-->. A pattern that grows slowly leaves less.

## References

1. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
