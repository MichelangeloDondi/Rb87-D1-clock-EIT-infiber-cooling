# Appendix 28. Wavelength and power of the lattice

<!-- begin nav -->
[← 27. Dark states and standing waves](../27_dark_states/README.md) · [28. Wavelength and power of the lattice](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [29. Magnetic noise and lattice polarization →](../29_field_noise/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The photons of the lattice as quantum jumps](#a-the-photons-of-the-lattice-as-quantum-jumps) · [B. The map](#b-the-map)
<!-- end contents -->

## A. The photons of the lattice as quantum jumps

An atom at an antinode turns photons of the lattice into photons of another direction or polarization at the rate γ of [Appendix 22](../22_trapping_wavelength/APPENDIX.md#b-the-photons-scattered-from-the-lattice). In the field cos(k_t z) its rate is γ⟨cos²(k_t z)⟩. The trajectories draw these photons as random events beside those of the cooling light. A photon that leaves at the cosine u to the fiber takes the axial state ψ to

```math
\cos(k_\mathrm{t} z)~e^{-iuk_\mathrm{t} z}~\psi. \qquad (A1)
```

The first part of the amplitude keeps the internal state and radiates as a dipole along the polarization **x** of the lattice. The second part is the sum of two dipoles,

```math
i a_\mathrm{v}~\mathbf{e}'^{*} \cdot (\mathbf{x} \times \boldsymbol{\sigma}) = i a_\mathrm{v} \left( e'^{*}_z \sigma_y - e'^{*}_y \sigma_z \right), \qquad (A2)
```

one along the fiber (z) and one across it. The Pauli matrix σ_z of the electron keeps m_F and can change F, and σ_y changes m_F by one. From |1,−1⟩ the matrix σ_z leads to |2,−1⟩ with the share 3/4.

At the center of a site the light has its maximum, so that the absorbed photon gives no momentum. The emitted one does. For a dipole across the fiber the mean of u² is 2/5, and a photon adds on average

```math
\frac{2}{5}~\eta_\mathrm{t}^2 = \frac{2}{5}~\frac{\hbar k_\mathrm{t}^2}{2 m \omega_z} \qquad (A3)
```

quanta to an atom in the axial ground level, <!--v:quanta_study-->0.0027<!--/v--> in the lattice of the study. The radial motion gains three fifths of the recoil energy, <!--v:radial_uK-->0.058<!--/v--> µK.

## B. The map

The map takes <!--v:wavelengths-->6<!--/v--> wavelengths and <!--v:powers-->6<!--/v--> powers and leaves out lattices with a depth below <!--v:least_depth-->120<!--/v--> µK or above <!--v:most_depth-->2.3<!--/v--> mK. At eight of the lattices, three at each of 1064 and 900 nm and two at 830 nm, the settings of every cloud are searched. A search starts from the settings of the cloud in its chapter, with the offsets multiplied by the ratio of the axial frequencies and the detuning by its square root. The stretched pair of the D2 line keeps its detuning in lattices below 0.52 mK and above 2 mK. Below 0.52 mK it starts from the settings that [chapter 17](../17_stretched_pair/README.md) found at 1064 nm and 0.25 W per beam. Each round follows the same atoms at every neighbor of the best point and at a joint step. A search has up to three rounds, or two when it holds every coherence. It goes on, up to five rounds, while the last one lowers ⟨n⟩ by more than a fifth. The design to build now has a single round at 1064 nm and 2 W, where ⟨n⟩ stays above 0.1.

The settings of the other lattices lie between those of the eight. They are linear in the logarithm of the depth at each wavelength, and then in the inverse of the wavelength. Each cloud is followed with these settings and with those of the nearest of the eight. At 1064 nm it is also followed with those that chapters 16 and 17 searched at the same power. The coldest one enters the map.

The searches take the model with the coherence of the pair alone. Two cases hold every coherence. These are the stretched pair of the D2 line, and its clock pair in lattices deeper than <!--v:full_mK-->0.8<!--/v--> mK. Every cloud of the map holds them too. Searches and clouds take half as many radii and twice the time step of the other chapters ([Validation](VALIDATION.md#the-map)). Where two tones that the model holds incoherent come within 5 MHz of a two-photon resonance the shift f_A of the acousto-optic modulator moves in steps of 10 MHz.
