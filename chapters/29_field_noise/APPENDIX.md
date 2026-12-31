# Appendix 29. A field that changes during the cooling

<!-- begin nav -->
[← 28. Wavelength and power of the lattice](../28_lattice_map/README.md) · [29. Magnetic noise and lattice polarization](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [30. Raman thermometry in impure light →](../30_thermometry_claims/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The two pairs in a field](#a-the-two-pairs-in-a-field) · [B. The noise in the trajectories](#b-the-noise-in-the-trajectories) · [C. The vector light shift of the lattice](#c-the-vector-light-shift-of-the-lattice)
<!-- end contents -->

## A. The two pairs in a field

The energy of a ground sublevel changes with the field as E(F, m) ≈ ±g_J μ_B m B/4 at first order, with the plus sign for F = 2. The nuclear moment adds less than one part in a thousand. The interval of a pair |1, m₁⟩ and |2, m₂⟩ therefore moves by

```math
\frac{\mathrm{d}\nu}{\mathrm{d}B} = \frac{g_J \mu_B}{4h}(m_1 + m_2). \qquad (A29.1)
```

For the clock pair m₁ + m₂ = 0 and only the quadratic term is left. For the stretched pair m₁ + m₂ = 2, which gives <!--v:slope_d2_stretched-->1.38<!--/v--> MHz/G at the field of the D2 cloud and <!--v:slope_d1_stretched-->1.36<!--/v--> MHz/G at that of the D1 cloud, with the quadratic term.

## B. The noise in the trajectories

The tones keep the frequencies of the calibrated field B₀, and the field of a run is B₀ + b(t). The amplitude of each ground sublevel acquires in every time step the phase

```math
\phi = -2\pi \frac{\mathrm{d}E}{\mathrm{d}B} \int b \mathrm{d}t, \qquad b(t) = b_0 + b_1\cos(2\pi f t + \varphi) + b_w(t). \qquad (A29.2)
```

The offset b₀ and the phase φ of the power line belong to the run, and each trajectory stands for a run of its own ([`core/field_noise.py`](../../core/field_noise.py)). The noise b_w has the one-sided spectral density S_B, so that its integral over a step dt is normal with the variance S_B dt/2. Steps of 2 µs hold the noise up to 250 kHz. The excited sublevels keep their energies, which milligauss move by much less than the natural width. A field across B₀ turns the axis by its ratio to B₀, 0.3 mrad for 10 mG at 29 G, and is left out.

A flat noise dephases the two sublevels of the pair at the rate

```math
\gamma = \pi^2 \left(\frac{\mathrm{d}\nu}{\mathrm{d}B}\right)^2 S_B. \qquad (A29.3)
```

At 20 µG/Hz^1/2 it is <!--v:dephasing_20-->7,500<!--/v--> s⁻¹ for the stretched pair, and it grows with the square of the spectral density. A dephased atom leaves the dark state with the share 2(Ω_pΩ_c/Ω²)² of its state, which the light then scatters.

## C. The vector light shift of the lattice

Light with the Stokes parameter S₃ shifts the sublevels m_J = ±1/2 of 5S₁/₂ in opposite directions. The shift equals that of the field

```math
B_v = \frac{S_3}{S_0} \frac{2 U}{g_J \mu_B} \frac{\alpha_v}{\alpha_s} \qquad (A29.4)
```

along the beam, with α_v/α_s the ratio of the vector to the scalar polarizability from the D1 and D2 lines ([`core/structure.py`](../../core/structure.py), `circular_field_G`). On the axis B_v is <!--v:circular_mG-->1.7<!--/v--> mG for each percent of S₃/S₀. It follows the depth U, which changes for an atom along its orbit.

Two lattice beams with different polarizations also give a circular part that changes along the fiber. For two linear polarizations at the angle θ its gradient at the center of a site moves the two sublevels of the stretched pair apart by less than 1 nm up to θ = 10°. This is small against the 14 nm of the axial ground state.
