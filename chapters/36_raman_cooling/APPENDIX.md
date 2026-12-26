# Appendix 36. The model of the Raman cooling

<!-- begin nav -->
[← 35. Raman thermometry by repeated pulses](../35_repeated_pulses/README.md) · [36. Raman sideband cooling of the same cloud](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [37. The best scheme for each condition →](../37_best_scheme/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. A pulse in a site](#a-a-pulse-in-a-site) · [B. The pumping light](#b-the-pumping-light) · [C. The search](#c-the-search) · [D. What the model leaves out](#d-what-the-model-leaves-out) · [E. The motion in three dimensions](#e-the-motion-in-three-dimensions)
<!-- end contents -->

## A. A pulse in a site

In the frame of a pulse the state of an atom at the distance r from the axis holds the axial levels of |1,−1⟩ and of |2,−1⟩. It evolves with

```math
\frac{H}{\hbar} = \sum_n \omega_n(r) |n\rangle\langle n| + \delta(t) |b\rangle\langle b| + \frac{\Omega(t) p(r)}{2}\left(|b\rangle\langle a| e^{i k_R z} + \mathrm{h.c.}\right), \qquad (A36.1)
```

with a and b the two sublevels, k_R the sum of the wave numbers of the two beams and δ the detuning below the carrier. The levels ω_n and the matrix elements of the recoil are those of the anharmonic site at r. The Rabi frequency Ω(t) has the Blackman shape, whose spectrum has no strong side lobes that would drive the carrier. The atom moves across the core in steps of 2 µs, and the shape of the pulse follows in steps of 0.5 µs. Held over 2 µs the pulse would have a spectrum that repeats every 500 kHz. Its copy then lies on the blue sidebands and heats.

## B. The pumping light

Each tone of the pumping light takes a ground sublevel g to g′ at the rate of Eq. (13.2), with the amplitudes through all the excited sublevels added and with the broadening by the power of the tone. Each photon gives the recoil of its absorption along the fiber and of its emission in a random direction. The pumping keeps no coherence between ground sublevels. The recoil across the fiber is left out, since about ten photons add less than 1 percent to the radial energy.

The tones on F = 1 → F′ = 1 and on F = 2 → F′ = 1 share their excited sublevels. At their two-photon resonance they would form a dark state of |1,0⟩ and |2,−2⟩, which the pumping empties slowly. The field moves this resonance by 4.5 MHz, and an offset of one of the tones by some megahertz moves it further. The model adds the rates of the tones.

With both kinds of light on, each step of 2 µs applies Eq. (A36.1) and then the decay of the amplitudes at half the pumping rates, with the quantum jumps. The amplitude of |2,−1⟩ thus decays while the pulse drives it.

## C. The search

Every scheme is searched from 200/30 µK, and its settings serve the other two temperatures. The search takes the detuning or the two ends of the sweep, the length and the power of the pulse, the pumping time and the two powers of the pumping light. A first search uses an estimate that needs a few seconds per point. It takes the row p of the populations of the eight sublevels and their axial levels through the cycles as a Markov chain,

```math
\mathbf{p}_{k+1} = \mathbf{p}_k \sum_j w_j U_j e^{G_j t_\mathrm{p}}, \qquad (A36.2)
```

with U_j the transfers of the pulse at the distance r_j, G_j the rates of the pumping light there and t_p the pumping time. The weight w_j is the share of its period that the atom spends at r_j. Two rounds in the whole model follow, with <!--v:count_search-->550<!--/v--> atoms per point and the same random numbers at every point. The estimate does not hold for light that stays on. This scheme is optimized in the whole model alone, in up to six rounds with half as many atoms. A sweep may end no closer than 40 kHz to the carrier, and <!--v:at_bound-->neither<!--/v--> of the two searches with sweeps ends there.

*__Table 36.1. The settings of every scheme.__ The times are those of the whole model, in steps of 2 µs. The two tones on F = 2 have the Rabi frequency given and 0.7 times it, for a dipole factor of one. The third tone drives F = 1 → F′ = 1.*

<!-- begin settings -->
| Scheme | Detuning (kHz) | Pulse (µs) | Ω_R/2π (kHz) | Pumping (µs) | F = 2 tones (MHz) | F = 1 tone (MHz) |
|---|---|---|---|---|---|---|
| one frequency, D2 pump | 233 | 18 | 192 | 4 | 21.7 | 1.7 |
| one frequency, D1 pump | 226 | 18 | 208 | 8 | 11.7 | 2.8 |
| swept, D2 pump | 352 to 87 | 32 | 218 | 4 | 32.2 | 2.1 |
| swept, D1 pump | 336 to 108 | 30 | 212 | 10 | 13.5 | 3.4 |
| continuous, D2 pump | 242 | – | 68 | – | 2.4 | 0.9 |
<!-- end settings -->

## D. What the model leaves out

The Raman beams also scatter photons. In the 10 ms of the pulses of one frequency they scatter <!--v:raman_photons-->7<!--/v--> from every hundred atoms, against <!--v:photons_one_frequency_default-->11<!--/v--> pumping photons from each. The clouds of Figs. 36.3 and 36.6 leave these photons out. Those of Fig. 36.5 hold them, with the recoil of each photon and with the atoms that change their hyperfine level. They raise the estimate of the pulses on |1,−1⟩ by a tenth.

At the peak of a pulse from 200/30 µK they shift the transition by <!--v:beam_shift-->−5.4<!--/v--> kHz, far less than the width of its spectrum. The phase noise of the beams and the noise of the lattice enter in [chapter 37](../37_best_scheme/README.md#errors-of-every-kind). Collisions are not included. The field is that of the clock pair, 3.23 G, in which |1,−1⟩ → |2,−1⟩ moves by 1.4 kHz/mG.

## E. The motion in three dimensions

The site and the light are symmetric about the axis of the fiber. The angular momentum L about it is a quantum number between two photons, and an atom has the state

```math
\psi = \frac{e^{i L \varphi}}{\sqrt{r}} \sum_{g,n} u_{gn}(r) |g\rangle |n; r\rangle, \qquad (A36.3)
```

with the ground sublevels g and the axial levels n of the site at the distance r. The functions u follow the radial Schrödinger equation

```math
\frac{H_L}{\hbar} = -\frac{\hbar}{2m}\left(\frac{d^2}{dr^2} - \frac{L^2 - 1/4}{r^2}\right) + \frac{V_0(r)}{\hbar}, \qquad (A36.4)
```

with V₀ the energy of one axial level, the one nearest to ⟨n⟩ at the last photon. The pulses couple g and n at every r, and the other levels keep their distance from V₀. An atom of 200 µK has a radial wavelength of <!--v:wave_nm-->30<!--/v--> nm, far below the scale on which the light changes, and holds hundreds of radial quanta. `core/quantum_3d.py` expands u in the stationary states of Eq. (A36.4) and splits each step of 2 µs between them and the pulse. After a photon it keeps one part of the state, 0.6 MHz wide in energy and drawn with its probability. Parts further apart no longer interfere in ⟨n⟩, since the light changes slowly with r.

A photon that leaves at the angle θ from the fiber changes L by m with the operator J_m(kr sin θ), a Bessel function. The rate of the emission does not depend on the azimuth, so that these jumps give the same mean values as photons of definite directions. Each atom starts in a stationary state with the energy and the angular momentum of an atom of the classical cloud. An angular momentum of zero is taken as one, since the atoms have hundreds.

The axial levels follow the change of the site along the way of the atom. The probability of a change of level by this motion is at most <!--v:nonadiabatic-->6 × 10⁻⁶<!--/v--> and is left out.
