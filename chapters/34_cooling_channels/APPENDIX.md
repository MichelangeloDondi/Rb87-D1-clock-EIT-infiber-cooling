# Appendix 34. The frame and the settings

<!-- begin nav -->
[← 33. Light from acousto-optic modulators alone](../33_aom_light/README.md) · [34. Two and three cooling channels](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [35. Raman thermometry by repeated pulses →](../35_repeated_pulses/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. A frame for a third coherent tone](#a-a-frame-for-a-third-coherent-tone) · [B. The settings](#b-the-settings)
<!-- end contents -->

## A. A frame for a third coherent tone

The control, the probe and one further tone drive the atom coherently. The master equation has constant coefficients if every ground sublevel m turns by a phase that is linear in m. Let the further tone of frequency f′ and polarization q′ drive the ground level on which the probe or the control has the frequency f and the polarization q. The sublevels then have to turn by

```math
a = \frac{f' - f}{q' - q} \qquad (\text{A}34.1)
```

for each unit of m. Any frequency of one further tone fits this condition. A second one is static at the single frequency that gives the same a. For two further controls the search therefore varies the frequency of one of them.

`core/test_free.py` compares the static generator with the master equation in which the further tone turns in time. The populations agree within 10⁻¹⁰ for a second control and for a second probe.

## B. The settings

*__Table 34.1. The settings of the clouds with a second probe,__ in pure light and a steady field, from 200/30 µK.*

<!-- begin settings -->
| Setting | D1, cooled in \|1,−1⟩ | D1, cooled in \|1,+1⟩ | D2, cooled in \|1,−1⟩ | D2, cooled in \|1,+1⟩ |
|---|---|---|---|---|
| magnetic field B | 38.5 G | −50.0 G | 14.8 G | −30.6 G |
| detuning of the pair Δ/2π | 103 MHz | 65 MHz | 36 MHz | 50 MHz |
| probe ratio Ω_p/Ω_c | 0.060 | 0.087 | 0.011 | 0.064 |
| offset of the narrow resonance ε/2π | −10 kHz | +52 kHz | +267 kHz | +54 kHz |
| two-photon detuning δ_eff/2π | −25 kHz | −43 kHz | −11 kHz | +37 kHz |
| detuning of the pump | −6 MHz | −6 MHz | −6 MHz | −56 MHz |
| its reduced Rabi frequency | 1.2 MHz | 1.3 MHz | 0.5 MHz | 0.2 MHz |
| detuning of the repumper | +30 MHz | −7 MHz | −27 MHz | −14 MHz |
| its reduced Rabi frequency  | 0.8 MHz | 0.9 MHz | 4.1 MHz | 2.8 MHz |
| ratio of the second probe | 0.065 | 0.059 | 0.060 | 0.006 |
| two-photon detuning of the second pair | −75 kHz | −28 kHz | +36 kHz | −33 kHz |
<!-- end settings -->
