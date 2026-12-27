# Appendix 45. The strength of the pulses, the displaced sites and the counting

<!-- begin nav -->
[← 44. Tripods and double EIT](../44_tripods/README.md) · [45. Raman pulses with the light of the lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The Raman transition by the vector light shift](#a-the-raman-transition-by-the-vector-light-shift) · [B. The coupling at an antinode](#b-the-coupling-at-an-antinode) · [C. The sweep](#c-the-sweep) · [D. The displaced sites](#d-the-displaced-sites) · [E. The uncertainty of the reading](#e-the-uncertainty-of-the-reading) · [F. The modulator in a lattice beam](#f-the-modulator-in-a-lattice-beam) · [References](#references)
<!-- end contents -->

## A. The Raman transition by the vector light shift

The light shift of 5S₁/₂ far from the D lines has a scalar and a vector part [1]. For a field with the positive-frequency amplitude **E** the operator on the electron spin **S** is

```math
H = -\alpha_\mathrm{s} \left[\mathbf{E}^* \cdot \mathbf{E} + 2 i \kappa (\mathbf{E}^* \times \mathbf{E}) \cdot \mathbf{S}\right], \qquad \kappa = \frac{1/\Delta_1 - 1/\Delta_2}{1/\Delta_1 + 2/\Delta_2}. \qquad (\text{A}45.1)
```

Here Δ₁ and Δ₂ are the distances of the light from the two lines, and the terms that rotate against the light are left out. The program keeps them. The D1 and the D2 line pull the spin in opposite senses, so that κ measures the fine structure against the detuning.

Two beams along the fiber have the crossed linear polarizations **x** and **y** and the frequencies ω₁ and ω₂. Their cross product points along the fiber and oscillates at ω₁ − ω₂. The scalar part has no such term. With U_i = α_s|E_i|² the oscillating part is

```math
H(t) = 4 \kappa \sqrt{U_1 U_2} S_z \sin\left[(\omega_1 - \omega_2) t - \phi\right], \qquad (\text{A}45.2)
```

which gives Eq. (45.1). Along the field S_z joins sublevels of the same m alone. Its element ⟨2, m|2S_z|1, m⟩ is (1 − m²/4)^(1/2). It is 1 for m = 0 and √3/2 for m = ±1.

## B. The coupling at an antinode

The phase φ of Eq. (A45.2) holds (k₁ ∓ k₂)z. The lattice beam that runs with the second one gives a constant phase, and the other one gives 2k_t z. Both lattice beams have the same strength and are in phase at z = 0, where the atom sits. Their sum is Eq. (45.2).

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

Its minimum lies at tan 2k_t z = κ g_F m_F tan θ, which is Eq. (45.3) for a small κ. The depth between the maxima and the minima of the intensity falls with cos θ. The calculation keeps the depth of the sites, which takes a power larger by 1/cos θ. The light that then stays in the minima deepens the trap across the core and is left out.

The two sublevels |1,−1⟩ and |2,−2⟩ differ by 3/2 in g_F m_F. A state of one site has the overlap ⟨n′|exp(−iδz p̂/ħ)|n⟩ with those of the other one, and the first sideband has the strength δz/2z₀ of the carrier.

The microwave needs a field across the fiber for |1,−1⟩ → |2,−2⟩. The transition moves by 2.1 kHz/mG, against 1.4 kHz/mG for |1,−1⟩ → |2,−1⟩.

For the EIT cooling the slope of each ground sublevel at the maximum of the intensity is added to the Hamiltonian of the model. The settings of the light stay those for parallel polarizations.

## E. The uncertainty of the reading

The runs on the red sidebands count the share s = cP₁ + b of the atoms, those on the blue ones about c(1 − P₁) + b and those far from every line b. Here P₁ is the share of the excited atoms, c the share that one sweep moves and b the atoms that are in F = 2 without a pulse. The clean-up leaves 5 × 10⁻⁴ of them there. The red sidebands get 60 percent of the atoms, the runs far from every line 35 percent and the blue sidebands 5 percent.

The curve of Fig. 45.3b adds four errors as squares. These are the counting noise of the three kinds of runs, a change of b by 5 percent, the offset of the frequency by 20 kHz and 2 percent for the orbits of the atoms. For the microwave c is <!--v:mw_one-->27<!--/v--> percent.

## F. The modulator in a lattice beam

The beam from below carries the light of the lattice with one linear polarization and the modulated light, with the relative amplitude a, with the other one. The beam from above has the first polarization alone. The product of the two polarization components is

```math
E_x^* E_y = 2 a \cos(k_\mathrm{t} z) e^{i (k_\mathrm{t} z + \varphi)} e^{i \beta \sin \omega t}, \qquad (\text{A}45.5)
```

and its imaginary part gives the vector light shift. The part that oscillates at the frequency ω of the modulator is

```math
4 a J_1(\beta) \cos(k_\mathrm{t} z) \cos(k_\mathrm{t} z + \varphi) \sin \omega t = 2 a J_1(\beta) \left[\cos \varphi + \cos(2 k_\mathrm{t} z + \varphi)\right] \sin \omega t. \qquad (\text{A}45.6)
```

A second beam whose frequency differs from that of the lattice has one resonant line, and it leaves half of the amplitude, aJ₁(β)(1 + exp(2ik_t z)). Both hold for the same modulated power. At an antinode Eq. (A45.6) is −2aJ₁(β) sin(2k_t z) for φ = 90°, an odd function without a carrier.

## References

1. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
