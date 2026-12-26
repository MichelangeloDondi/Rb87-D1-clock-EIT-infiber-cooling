# Appendix 34. The frame and the settings

<!-- begin nav -->
[← 33. Light from acousto-optic modulators alone](../33_aom_light/README.md) · [34. Two and three cooling channels](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [35. Raman thermometry by repeated pulses →](../35_repeated_pulses/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. A frame for a third coherent tone](#a-a-frame-for-a-third-coherent-tone) · [B. The narrow resonance across the core](#b-the-narrow-resonance-across-the-core) · [C. The settings](#c-the-settings)
<!-- end contents -->

## A. A frame for a third coherent tone

The control, the probe and one further tone drive the atom coherently. The master equation has constant coefficients if every ground sublevel m turns by a phase that is linear in m. Let the further tone of frequency f′ and polarization q′ drive the ground level on which the probe or the control has the frequency f and the polarization q. The sublevels then have to turn by

```math
a = \frac{f' - f}{q' - q} \qquad (\text{A}34.1)
```

for each unit of m. Any frequency of one further tone fits this condition. A second one is static at the single frequency that gives the same a. For two further controls the search therefore varies the frequency of one of them.

`core/test_free.py` compares the static generator with the master equation in which the further tone turns in time. The populations agree within 10⁻¹⁰ for a second control and for a second probe.

## B. The narrow resonance across the core

At the distance r from the axis every beam has the share p(r) of its intensity on the axis, and the lattice has the depth pU. Three things then change for the clock pair.

The control shifts |2,+1⟩ through |2′,0⟩ by δ_c on the axis, close to Ω²/4Δ. The intensity falls with p. The lattice shifts the line by δ_L on the axis and by pδ_L at r, so that the detuning grows to Δ + δ_L(1 − p). Both together give the first term of Eq. (34.1).

The other couplings shift |1,−1⟩ and |2,+1⟩ as well. S is the shift of |1,−1⟩ less that of |2,+1⟩ by them on the axis, and the tones are set for it there. At r these shifts have fallen to pS. The difference S(1 − p) moves the narrow resonance up against tones that keep their frequency.

The tones stand δ_eff from the two-photon resonance of the shifted pair on the axis, which gives the last term. For p → 1 the formula returns δ_c − δ_eff. For small 1 − p its slope in p is δ_c(1 + δ_L/Δ) − S, against ω_z/2 of the red sideband.

The shifts of the other couplings also change a little with the detuning, which the formula leaves out. From the axis to 14 µm it lies within <!--v:rule_gap_d2-->7<!--/v--> kHz of the maximum of the computed spectrum of a weak probe on the D2 line, and within <!--v:rule_gap_d1-->1<!--/v--> kHz on the D1 line.

In the light of the D2 line δ_c/2π is <!--v:own_d2-->330<!--/v--> kHz, S/2π <!--v:others_d2-->184<!--/v--> kHz and δ_L/Δ <!--v:moved_d2-->0.47<!--/v-->. The D1 line has <!--v:own_d1-->369<!--/v--> kHz, <!--v:others_d1-->−35<!--/v--> kHz and <!--v:moved_d1-->0.51<!--/v-->.

## C. The settings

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
