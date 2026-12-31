# Appendix 23. The atomic density

<!-- begin nav -->
[← 22. The trapping wavelength](../22_trapping_wavelength/README.md) · [23. The atomic density](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [24. Tolerances and tuning →](../24_tolerances/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The cross section](#a-the-cross-section) · [B. The collisions in the trajectories](#b-the-collisions-in-the-trajectories) · [C. The probe through the cloud](#c-the-probe-through-the-cloud) · [D. The scattered photons](#d-the-scattered-photons) · [E. The radial temperature](#e-the-radial-temperature) · [References](#references)
<!-- end contents -->

## A. The cross section

Two identical bosons scatter in even partial waves alone. Below 1 mK the s and the d wave contribute, with the amplitude and the cross section

```math
f(\chi) = \sum_{l=0,2} (2l+1) \frac{e^{2i\eta_l} - 1}{ik} P_l(\cos\chi), \qquad \sigma = \frac{8\pi}{k^2} \sum_{l=0,2} (2l+1) \sin^2\eta_l. \qquad (A1)
```

Here k is the wave number of the relative motion and χ the angle of the scattering. The phase shifts η_l follow from the radial Schrödinger equation in the potential

```math
V(R) = -\frac{C_6}{R^6} \left[1 - \left(\frac{R_0}{R}\right)^6\right], \qquad (A2)
```

with C₆ = 4707 atomic units [1]. The radius R₀ of the repulsive core sets the scattering length to 98.96 Bohr radii, that of two spin-polarized atoms [1]. Several values of R₀ do so, and they give the same phase shifts below 1 mK. The d wave has a shape resonance near <!--v:resonance-->290<!--/v--> µK. There the cross section is <!--v:peak-->4.1<!--/v--> times 8πa², as the experiment of [1] found.

## B. The collisions in the trajectories

In a time step dt an atom at the distance r from the axis meets a partner, whose velocity is drawn from the thermal distribution across the core. They collide with the probability

```math
P = \sigma(E) g \frac{N_\mathrm{p} \rho(r)}{2\pi^{1/2} z_0(r)} dt, \qquad E = \frac{m g^2}{4}, \qquad (A3)
```

with ρ(r) the density of a partner across the core. The factor $`1/(2\pi^{1/2} z_0)`$ is the axial density of two atoms in the axial ground level. The direction of the relative velocity after the collision is drawn from |f(χ)|². Its component along the fiber gives the axial state a momentum kick, as a photon does. The other two change the radial orbit.

## C. The probe through the cloud

Let x count the atoms from the side where the probe enters, and let f(x, t) be the power of the probe behind x atoms over that in front of the cloud. The probe is weak. The cooling and the scattering are taken as proportional to its power, which gives an upper bound of the delay ([validation](VALIDATION.md#the-probe)). An atom behind x others is then after the time t in the state that an atom at full power reaches after the effective time τ(x, t), with ∂τ/∂t = f.

This atom scatters f dG(τ)/dτ photons per unit time, at most all of them from the probe. The probe loses

```math
\frac{\partial f}{\partial x} = -\frac{f}{\Phi} \frac{dG(\tau)}{d\tau} = -\frac{1}{\Phi} \frac{\partial G(\tau)}{\partial t}. \qquad (A4)
```

The integral over the time turns this into ∂τ/∂x = −G(τ)/Φ, whose solution is Eq. (23.4). The power behind x atoms is f = G(τ)/G(t). At early times G grows in proportion to the time, and the power falls exponentially with x as in Beer's law. Later G changes little, and the time lost is xG/Φ.

## D. The scattered photons

A photon that an atom emits in a random direction crosses a mean column of other atoms

```math
\bar c = \frac{N}{(2\pi)^{1/2} \sigma_z} \frac{\pi^{1/2}}{8 \sigma_r}, \qquad (A5)
```

at the middle of a cloud of the rms radius σ_r. The largest cross section of an atom is that of a resonant photon, (3λ²/2π)a² with a² the squared dipole factor of the probe transition. The photons of the cooling lie at the narrow resonance at best, whose absorption reaches the same height. For 10⁴ atoms at 100 µK the product is <!--v:second_d2_tone-->0.4<!--/v--> percent for the design of [chapter 13](../13_second_drive/README.md) and <!--v:second_d2_stretched-->2.1<!--/v--> percent for the stretched pair on the same line.

## E. The radial temperature

An atom has the energy 2k_B T_r in its motion across the core. A collision takes from it the axial energy ε_c that it gives to the atom on average. Each photon that the atom scatters adds two thirds of the recoil energy E_rec across the core, or <!--v:recoil-->0.12<!--/v--> µK. With γ_s photons per unit time

```math
2 k_\mathrm{B} \frac{dT_r}{dt} = -\Gamma_\mathrm{c}(T_r) \varepsilon_\mathrm{c}(T_r) + \frac{2}{3} \gamma_\mathrm{s} E_\mathrm{rec}. \qquad (A6)
```

A cold atom of the stretched pair on the D2 line scatters <!--v:cold_rate-->2.1<!--/v--> photons per ms, and each collision takes about <!--v:per_collision-->3<!--/v--> more. The light must keep the axial motion cold meanwhile. The equation holds down to k_B T_r ≃ ħω_z, or <!--v:floor-->14<!--/v--> µK, where a collision can no longer excite the axial motion.

## References

1. N. R. Thomas, N. Kjærgaard, P. S. Julienne, and A. C. Wilson, Phys. Rev. Lett. **93**, 173201 (2004).
