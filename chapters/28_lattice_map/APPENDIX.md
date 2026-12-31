# Appendix 28. Wavelength and power of the lattice

<!-- begin nav -->
[← 27. Dark states and standing waves](../27_dark_states/README.md) · [28. Wavelength and power of the lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [29. Magnetic noise and lattice polarization →](../29_field_noise/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The photons of the lattice as quantum jumps](#a-the-photons-of-the-lattice-as-quantum-jumps) · [B. The searches](#b-the-searches) · [C. The light held](#c-the-light-held) · [D. The searches with trajectories](#d-the-searches-with-trajectories)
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

## B. The searches

Figs. 28.1 to 28.3 follow the configurations of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) and the Raman pulses of [chapter 36](../36_raman_cooling/README.md). In every lattice each setting of the light and of the field is free, and a search lowers the fast estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate).

A first search starts from the settings of the study, with the offsets scaled by the axial frequency. The next ones start from the settings of the four nearest lattices, until none of them gains one percent. At 1064 nm neighboring lattices can still end in different families of settings. There the best of the settings of all lattices start up to five further searches each, until no lattice gains one percent.

Moving clouds of 1100 atoms give ⟨n⟩ at the settings found, with the photons of Sec. A. A few hot atoms carry much of ⟨n⟩ in the coldest clouds, which scatter by up to a quarter of their value. Each point of a curve is the mean of twelve clouds of a stretched pair or of six of a clock pair, and their spread gives its error. The Raman pulses follow the search of chapter 36, with the sidebands at the axial frequency of the lattice. Their clouds leave out the photons of the lattice, which add less than 10⁻⁴ to ⟨n⟩.

## C. The light held

For Fig. 28.2 the frequency and the Rabi frequency of every tone are stored as numbers at the optimum of the study ([`core/optima.py`](../../core/optima.py)). The lattice then changes around them. The light shifts of all the lines and the motion follow the new depth. A thermal cloud at 200/30 µK fills it.

The estimate can also change one effect of the depth alone. The lines shift as in the lattice of another depth while the axial motion stays, or the motion changes while the lines stay ([`core/lattices.py`](../../core/lattices.py)).

## D. The searches with trajectories

Figs. 28.4 to 28.6 and the clouds of [chapter 16](../16_light_powers/README.md) at other powers take the four clouds of chapters 10, 13 and 17. Their settings were searched with trajectories in eight lattices, at the shift f_A of each chapter, and lie between these in the others. These clouds therefore reach a higher ⟨n⟩ than those of Fig. 28.1.
