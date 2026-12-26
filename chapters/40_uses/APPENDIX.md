# Appendix 40. The models of the uses

<!-- begin nav -->
[← 39. A lattice of circular light](../39_circular_lattice/README.md) · [40. Uses of the cooled cloud](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [41. The sequences of the experiment →](../41_sequences/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The axial velocities after the release](#a-the-axial-velocities-after-the-release) · [B. The pulse and the guide](#b-the-pulse-and-the-guide) · [C. The counting error](#c-the-counting-error) · [D. The Rydberg excitation](#d-the-rydberg-excitation) · [References](#references)
<!-- end contents -->

## A. The axial velocities after the release

When the lattice goes out at once, an atom in the level n of a site with the frequency ω_z has the velocity distribution of that level,

```math
f_n(v) = \frac{H_n(v/v_0)^2 e^{-(v/v_0)^2}}{2^n n! \sqrt{\pi} v_0}, \qquad v_0 = \sqrt{\frac{\hbar\omega_z}{m}}. \qquad (\text{A}40.1)
```

The cloud adds the levels with their populations and the sites with their frequencies across the core. For the cloud as loaded the populations are thermal at 30 µK in each site. For the cooled cloud they are the ground level of the final cloud of [chapter 13](../13_second_drive/README.md) and a geometric tail with its mean ⟨n⟩.

When the lattice is lowered slowly, the level n turns into the band n of a weak lattice. Its atoms end with the velocities of the Brillouin zone n + 1, between n and n + 1 recoils v_L = h/mλ of a lattice photon. For a thermal distribution with the Boltzmann factor b = ⟨n⟩/(1 + ⟨n⟩) the axial temperature is then

```math
k_\mathrm{B} T = \frac{m v_L^2}{3} \frac{1 + 4b + b^2}{(1 - b)^2}. \qquad (\text{A}40.2)
```

The same relation gave ⟨n⟩ = 0.07 ± 0.04 from a measured 100 ± 20 nK in a free-space lattice [1]. The zones do not depend on the depth of the site, so that they are the same at every distance from the axis.

The lowering is slow enough if the depth changes little within an axial period and, at the end, within the inverse of the band gap of a few kilohertz. A few milliseconds are enough. Gravity would pull the atoms through the bands of a weak lattice at rest. In the frame of a lattice that falls with them it vanishes.

## B. The pulse and the guide

A pulse of two photons from opposite ends with the duration τ and the Rabi frequency π/τ moves an atom of the velocity v with the probability

```math
P(v) = \frac{\Omega^2}{\Omega^2 + \delta^2} \sin^2\frac{\sqrt{\Omega^2 + \delta^2} \tau}{2}, \qquad \delta = \frac{4\pi v}{\lambda}. \qquad (\text{A}40.3)
```

Its mean over the velocities is Fig. 40.2b, for atoms on the axis. In the guided mode the Rabi frequency follows the profile p(r). The best power then moves <!--v:across-->76<!--/v--> percent of atoms at rest along the fiber on orbits at 200 µK.

With one lattice beam off and the other one held, the depth across the core falls to a quarter. The orbits of 2000 atoms in a potential that falls smoothly within 1 to 10 ms leave <!--v:stay_quarter-->54<!--/v--> percent of them in the core. Those have <!--v:radial_quarter-->0.3<!--/v--> of the kinetic energy that they had before.

## C. The counting error

A count of N atoms finds the share P = ⟨n⟩/(1 + ⟨n⟩) above the ground level with the error [P(1 − P)/N]^{1/2}. A change of ⟨n⟩ by δ therefore needs

```math
N = \frac{P (1 - P) (1 + \langle n\rangle)^4}{\delta^2} \qquad (\text{A}40.4)
```

atoms for one standard deviation. A rate of heating follows from two readings, with and without the wait. Intensity noise heats by Eq. (1) of [Applications](../../docs/APPLICATIONS.md#motional-states-and-sensors-of-noise). A lattice that shakes with the spectral density S_x(ω) heats by πmω_z³S_x(ω_z)/2ħ quanta per second [2].

## D. The Rydberg excitation

The two photons leave the phase (k₂ − k₁)z in the coherence of an atom, with 480 and 780 nm from opposite ends. The coherence squared is |⟨exp[i(k₂ − k₁)vt]⟩|² over the velocities. The blockade radius is (C₆/hγ)^{1/6} for the linewidth γ. C₆ follows from second-order perturbation theory with the levels nP₁/₂ and nP₃/₂, whose energies come from the measured quantum defects [3] (`core/rydberg.py`).

## References

1. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
2. M. E. Gehm, K. M. O'Hara, T. A. Savard, and J. E. Thomas, Phys. Rev. A **58**, 3914 (1998).
3. W. Li, I. Mourachko, M. W. Noel, and T. F. Gallagher, Phys. Rev. A **67**, 052502 (2003).
