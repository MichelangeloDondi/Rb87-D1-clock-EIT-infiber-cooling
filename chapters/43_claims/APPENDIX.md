# Appendix 43. The velocities, the uncertainties and the drifts

<!-- begin nav -->
[← 42. Noise and its mitigation](../42_noise/README.md) · [43. Estimators of the axial occupation](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [44. Tripods and double EIT →](../44_tripods/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The lowering of the lattice](#a-the-lowering-of-the-lattice) · [B. The swept pulses](#b-the-swept-pulses) · [C. The step of the lattice](#c-the-step-of-the-lattice) · [D. The uncertainties](#d-the-uncertainties) · [E. The drifts](#e-the-drifts)
<!-- end contents -->

## A. The lowering of the lattice

In the frame of the falling lattice an atom of the quasimomentum q couples the plane waves q + 2l, in units of the recoil ħk_L of a lattice photon. With the recoil energy E_r = 2.03 kHz × h its Hamiltonian is

```math
\frac{H}{E_r} = (q + 2l)^2 \delta_{ll'} - \frac{U(t)}{4 E_r} \delta_{l', l \pm 1}, \qquad U(t) = U_0 \frac{e^{-9 t/T} - e^{-9}}{1 - e^{-9}}, \qquad (\text{A}43.1)
```

up to a constant. The ramp begins at U₀, 5500 recoil energies on the axis, and ends at zero after T = 2 ms. An atom at the distance r from the axis sees the depth U(t) p(r), with p the profile of the mode.

The atom moves across the core meanwhile. With the powers P₁ and P₂ of the two beams its energy there is

```math
V(r, t) = -\frac{U_0 p(r)}{4 P} \left[P_1 + P_2 + 2 \langle\cos 2 k_\mathrm{L} z\rangle (P_1 P_2)^{1/2}\right], \qquad (P_1 P_2)^{1/2} = P \frac{U(t)}{U_0}. \qquad (\text{A}43.2)
```

The lower beam keeps P₁ = P, so that a quarter of the depth stays when P₂ has gone. The program follows 2400 atoms of a thermal cloud on these orbits. From the depth of 200 recoil energies on it solves the 29 coupled amplitudes along the orbit of each atom, for eight quasimomenta of each band. All quasimomenta are filled alike at the start, since the atoms of a deep site have no phase between the sites. The deeper lattice is adiabatic.

The motion across the core sets the best time of the ramp. Of n = 0 <!--v:leak_1-->0.06<!--/v--> percent end beyond 1.6 recoils after 1 ms, <!--v:leak_2-->0.03<!--/v--> percent after 2 ms and <!--v:leak_5-->0.03<!--/v--> percent after 5 ms. On the axis alone a longer ramp would always be the better one.

## B. The swept pulses

The two hyperfine levels of an atom with the detuning δ(t) follow the Schrödinger equation of two states with the Rabi frequency Ω_R(t). Each sweep lasts 6 ms, with a peak of 1 kHz in the first window and of 2.5 kHz in the second one. Its envelope rises and falls as a squared sine over a tenth of the time, which keeps the edge of the sweep sharp. The transfer is adiabatic, so that half of the light still moves most of the atoms.

The Raman beams scatter atoms into F = 2 in proportion to the area of the pulses, as for the train. The four sweeps scatter <!--v:scattered-->0.16<!--/v--> percent. Pulses far from every line count this background.

## C. The step of the lattice

The states of the site before and after the step differ by its displacement φ/2k_t. In the plane waves q + 2l of Eq. (A43.1) this is the phase φ(q + 2l)/2 of each amplitude. The probability from the band n to the band m is

```math
D_{nm} = \left| \sum_l c^{*}_{m,l} e^{-i \varphi (q + 2l) / 2} c_{n,l} \right|^2, \qquad (\text{A}43.3)
```

with the amplitudes c of the bands at the depth of the lattice at the place of the atom. The mean over the thermal cloud at 200 µK gives A = 1 − D₀₀ of Eq. (43.1), and its harmonic form agrees within 1 percent on the axis.

Eq. (43.2) takes the levels in the groups n = 0, n = 1 and n ≥ 2. Its M₀₁ is D₀₁, and its M₀₂ is the sum of D₀ₘ over m ≥ 2. For the last group it takes the probabilities of n = 2. The two windows do not mix the groups by more than a few percent. A single window over all speeds above 1.25 recoils would count n = 1 and the levels above it with different factors, and its result would depend on the size of the step.

In the apparatus of Fig. 43.3 the axial frequency on the axis is taken as measured and the temperature across the core as unknown between 120 and 280 µK.

## D. The uncertainties

The count per atom is S = c P(n ≥ 1) + b, with c the counted share of the excited atoms and b the background. The part a₁ of the N atoms sees the pulses and the part a₂ the pulses far from every line. The relative uncertainty is

```math
\sigma^2 = \frac{1}{(c P)^2} \left[\frac{S(1 - S)}{a_1 N} + \frac{b(1 - b)}{a_2 N}\right] + \frac{1 - S_1}{a_3 S_1 N} + \sigma_c^2 + \left(\frac{0.05 b}{c P}\right)^2. \qquad (\text{A}43.4)
```

For the train a₁ is 0.60, a₂ is 0.35 and the third term is absent. For the velocities a₁ is 0.48, a₂ is 0.35 and the part a₃ = 0.12 is counted after a step of the lattice. In both 5 percent of the atoms go to the count of all atoms. The last term lets the background change by 5 percent between the runs.

The spread σ_c of the train is that of Fig. 43.3. For the velocities it joins three errors of Fig. 43.2b as independent ones. They are 15 percent less light, 0.3 kHz in the frequency and 40 µK in the temperature. The result is <!--v:spread_design-->3<!--/v--> percent for the design to build now ([chapter 14](../14_polarization/README.md)) and <!--v:spread_after-->14<!--/v--> percent after the pulses. The mean of both measurements has the weights of their inverse variances.

## E. The drifts

A comparison has 240 runs of 1.05 s, half of them for each setting. The reading of each run has 6 percent of counting noise. The drifts add to it as a relative change, 20 percent in an hour along a line, a random walk of 20 percent rms after an hour and a wave of 20 minutes with 10 percent. The rms error comes from 4000 simulated comparisons.
