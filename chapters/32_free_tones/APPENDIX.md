# Appendix 32. The estimate and the settings

<!-- begin nav -->
[← 31. ⁸⁵Rb in the same lattice](../31_rubidium85/README.md) · [32. Light with free tones](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [33. Light from acousto-optic modulators alone →](../33_aom_light/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The estimate](#a-the-estimate) · [B. The search](#b-the-search) · [C. The settings](#c-the-settings) · [References](#references)
<!-- end contents -->

## A. The estimate

The trajectories of [chapter 10](../10_trajectories/README.md) take about a minute for one setting. The searches of this chapter need thousands of settings. They use a chain of the axial levels n = 0 to 23, whose rates follow from the master equation of an atom at rest (`core/level_rates.py`).

The atom is at the distance r from the axis. Let 𝓛 be the generator of its internal state, with every tone and every sublevel, and ρ its stationary state. The recoil of the light couples the axial levels i and f. To second order in this coupling the coherence between them is

```math
\sigma_{fi} = -\left(\mathcal{L}_{fi} - i\omega_{fi}\right)^{-1} \mathcal{V}_{fi} \rho, \qquad (\text{A}32.1)
```

where 𝓛_fi generates the internal state between the two levels, ω_fi is their distance and 𝓥_fi ρ collects the terms that change the level. These are the couplings −iV_fi ρ of the coherent tones and the photons that carry the recoil. The rate from i to f follows from the trace

```math
R_{fi} = 2 \mathrm{Re} \mathrm{Tr}\left(\mathcal{V}_{fi}^\dagger \sigma_{fi}\right) + \sum_k \left|\langle f|e^{i\kappa_k z}|i\rangle\right|^2 \mathrm{Tr}\left(J_k \rho J_k^\dagger\right), \qquad (\text{A}32.2)
```

with the jumps J_k of the photons and their recoils κ_k. The matrix elements are those of the lattice site. The coupling is weak in the frame in which the control gives no recoil. There its light shift is the same for every axial level, and the probe carries the recoil of both beams.

A cooling photon leaves most atoms outside the dark state. The estimate therefore follows two chains, one for the atoms in the dark state and one for the others. Let P(t) be the population outside the dark state and P̄ its stationary value. An atom that starts outside, as the stationary state holds it, returns within

```math
\tau = \frac{1}{1 - \bar{P}} \int_0^\infty \left(P(t) - \bar{P}\right) \mathrm{d}t. \qquad (\text{A}32.3)
```

The integral of P(t) − P̄ after a cooling photon is bτ, with b the probability that this photon leaves the atom outside. The photons of the return change n on the way, and some atoms go back up before they scatter. Where the light holds less than 60 percent of the atoms in the dark state the return takes 10 ms.

An atom outside the dark state changes its level by the recoils of its photons, as often up as down. A further pair of sublevels adds steps down where its red sideband lies near the probe, and then cools this atom ([chapter 14](../14_polarization/APPENDIX.md#f-the-direction-of-the-ellipses)). The estimate takes the rate R₁₀ of the atoms outside for their steps down. For their steps up it takes R₀₁, limited to R₁₀, which agrees better with the clouds of chapter 14 than R₀₁ itself.

The estimate serves the searches. With a weak pump it can lie far below the clouds. A value of ⟨n⟩ on the pages therefore comes from clouds, unless it is named an estimate.

An atom of the cloud visits many distances within one step of its cooling, and it crosses the core much faster than it returns to the dark state. Its rates and its share outside are the averages over its orbit,

```math
\bar{R} = \frac{1}{T}\int_0^T R\left(r(t)\right) \mathrm{d}t, \qquad (\text{A}32.4)
```

for the orbits of [chapter 9](../09_radial_motion/README.md) with their thermal weights. The estimate leaves out the losses and the correlation of a photon with the place on the orbit.

## B. The search

Each search begins from one or two sets of settings, the best ones of coarser searches. Every round draws at least 24 settings from a normal distribution and moves its mean and its shape toward the better half [1]. It ends when 20 rounds lower ⟨n⟩ by less than half a percent, and after 80 rounds at most. For another purity, field or start the search begins from the settings of pure light. Light of 10 dB can hold it in a valley above the lowest one. A second search therefore follows in impure light, from the lowest of the settings of every condition, and for the stretched pair also from two settings close to 50 G. A field that scatters enters as the mean over the five nodes of Gauss and Hermite, and impure light as the mean over the phases 0 and 180° of the opposite component.

## C. The settings

*__Table 32.1. The settings of the free tones of ⁸⁷Rb__ in pure light and a steady field, from 200/30 µK. The reduced Rabi frequency is that of a transition whose dipole factor is one.*

<!-- begin settings_87 -->
| Setting | D2, clock pair | D2, stretched pair | D1, clock pair | D1, stretched pair |
|---|---|---|---|---|
| excited level of the pair | F′ = 2 | F′ = 2 | F′ = 2 | F′ = 2 |
| magnetic field B | 23.3 G | −31.3 G | 21.8 G | 50.0 G |
| detuning of the pair Δ/2π | 64 MHz | 50 MHz | 60 MHz | 76 MHz |
| probe ratio Ω_p/Ω_c | 0.081 | 0.058 | 0.138 | 0.125 |
| offset of the narrow resonance ε/2π | +12 kHz | +44 kHz | +59 kHz | +44 kHz |
| two-photon detuning δ_eff/2π | −3 kHz | +26 kHz | −22 kHz | −21 kHz |
| detuning of the pump | −6 MHz | −58 MHz | −6 MHz | −10 MHz |
| its reduced Rabi frequency | 0.6 MHz | 0.2 MHz | 2.5 MHz | 1.4 MHz |
| detuning of the repumper | −47 MHz | −18 MHz | +13 MHz | −9 MHz |
| its reduced Rabi frequency  | 17.7 MHz | 4.5 MHz | 1.0 MHz | 0.9 MHz |
<!-- end settings_87 -->

## References

1. N. Hansen and A. Ostermeier, Evol. Comput. **9**, 159 (2001).
