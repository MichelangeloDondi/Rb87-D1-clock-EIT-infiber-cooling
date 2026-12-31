# Appendix 34. The frame and the settings

<!-- begin nav -->
[← 33. Light from acousto-optic modulators alone](../33_aom_light/README.md) · [34. Two and three cooling channels](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [35. Raman thermometry by repeated pulses →](../35_repeated_pulses/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. A frame for a third coherent tone](#a-a-frame-for-a-third-coherent-tone) · [B. The narrow resonance across the core](#b-the-narrow-resonance-across-the-core) · [C. The shifting tone](#c-the-shifting-tone) · [D. Cooling light wider than the lattice](#d-cooling-light-wider-than-the-lattice) · [E. The settings](#e-the-settings)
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

The tones lie δ_eff from the two-photon resonance of the shifted pair on the axis, which gives the last term. For p → 1 the formula returns δ_c − δ_eff. For small 1 − p its slope in p is δ_c(1 + δ_L/Δ) − S, against ω_z/2 of the red sideband.

The lattice also moves the detunings of the other couplings, and it mixes the excited sublevels. Their light shifts then no longer fall in proportion to p. For every light the shifts of the pair are therefore computed a second time, from the sublevels at the edge of the cloud, where p = p_e. S_e is the S with which Eq. (34.1) gives the resonance of these shifts there,

```math
x(p_e) = \frac{\delta_c p_e}{1 + (\delta_L / \Delta) (1 - p_e)} + S_e (1 - p_e) - \delta_\mathrm{eff}, \qquad (\text{A}34.2)
```

and it takes the place of S in the comparison with Eq. (34.2). In the lights of ⁸⁷Rb in the lattice of the study S_e lies below S by at most <!--v:less_87-->0.09<!--/v--> ω_z. In ⁸⁵Rb the next hyperfine level lies closer, and S_e is <!--v:less_85-->0.15<!--/v--> ω_z below S for the stretched pair in linear lattice light.

From the axis to 14 µm Eq. (34.1) lies within <!--v:rule_gap_d2-->8<!--/v--> kHz of the maximum of the computed spectrum of a weak probe on the D2 line, and within <!--v:rule_gap_d1-->1<!--/v--> kHz on the D1 line.

In the light of the D2 line δ_c/2π is <!--v:own_d2-->330<!--/v--> kHz, S/2π <!--v:others_d2-->184<!--/v--> kHz and δ_L/Δ <!--v:moved_d2-->0.47<!--/v-->. The D1 line has <!--v:own_d1-->369<!--/v--> kHz, <!--v:others_d1-->−35<!--/v--> kHz and <!--v:moved_d1-->0.51<!--/v-->.

## C. The shifting tone

A tone couples a ground sublevel g to the excited sublevels e with the Rabi frequencies Ω_eg at the detunings D_eg. Far from every transition it moves g by

```math
\delta_g = \sum_e \frac{\Omega_{eg}^2 D_{eg}}{\Gamma^2 + 2 \Omega_{eg}^2 + 4 D_{eg}^2} \simeq \sum_e \frac{\Omega_{eg}^2}{4 D_{eg}} \qquad (\text{A}34.3)
```

Below the lines the shift is negative. The transitions of F = 1 lie 6.8 GHz above those of F = 2. The detuning of the tone from them is <!--v:tone_ratio-->12.7<!--/v--> times larger, and its shift of |1,−1⟩ is smaller by about this factor. The difference of the two shifts adds <!--v:tone_more_S-->235<!--/v--> kHz to S on the axis. At r it falls as p(r), like the other parts of S.

The tone also scatters photons, at the rate Γδ_g/D for each sublevel. An atom in |1,−1⟩ scatters <!--v:tone_photons-->1.2<!--/v--> of them in 10 ms and one in |2,+1⟩ about <!--v:tone_rate-->16<!--/v--> per millisecond. The dark state holds less than one percent of |2,+1⟩. Closer to the lines the tone needs less power and scatters more. The estimate therefore has a flat minimum. With every other setting searched at each detuning it stays within a tenth of its lowest value between <!--v:place_lo-->0.3<!--/v--> and <!--v:place_hi-->1.6<!--/v--> GHz below the lines, so that the laboratory can take the modulator that it has.

The rates and the light shifts of the tone enter the model like those of the pump and the repumper. Its beat notes with the other tones lie more than <!--v:tone_beat-->0.6<!--/v--> GHz from the Raman transitions within F = 2 and between the two ground levels. The tone has to come without a partner at the frequency of the probe. Together with a partner on two-photon resonance it would share the dark state, which such a pair does not shift.

## D. Cooling light wider than the lattice

In free space the beams of the cooling light can be much wider than those of the lattice. Their intensity is then the same at every distance from the axis, and only the lattice changes along an orbit. The shifts of the other couplings stay as on the axis. The narrow resonance lies at

```math
x(r) = \frac{\delta_c}{1 + (\delta_L / \Delta) (1 - p)} - \delta_\mathrm{eff} \qquad (\text{A}34.4)
```

and meets the red sideband on the axis and where p = p_e for

```math
\Delta = \delta_L \left( 1 + \sqrt{p_e} \right) \left( \sqrt{p_e} + d \right), \qquad d = \frac{\delta_\mathrm{eff}}{\omega_z}. \qquad (\text{A}34.5)
```

With d = 0 this detuning is the light shift of the line by the lattice for the cloud of the study, and twice this shift for a cloud close to the axis. A pair without any further shift then cools across the whole lattice.

![The estimate of the clock pair of both lines against the detuning of the control, and the narrow resonance of the D1 line across the core, in guided light and in light wider than the lattice](images/figA1_wide.png)

*__Fig. A34.1. Cooling light wider than the lattice.__ (a) The estimate of the clock pair against the detuning of the control, in the light of the guided mode (dashed) and in light of uniform intensity (solid). Every other setting is searched at each point. The band reaches from the detuning of Eq. (A34.5) for this cloud to twice the light shift of the line, both with d = 0. (b) The narrow resonance on the D1 line at the best detuning in both lights, from Eqs. (34.1) and (A34.4) (lines) and from the computed spectrum (symbols), with the red sideband (gray).*

The lattice of the study shifts the D1 line by <!--v:wide_d1_uniform_line-->31<!--/v--> MHz. In wide light the estimate is lowest at <!--v:wide_d1_uniform_MHz-->45<!--/v--> MHz, and moving clouds reach <!--v:wide_d1_uniform-->0.0033<!--/v-->. In guided light they reach <!--v:wide_d1_guided-->0.015<!--/v-->. Equation (A34.4) gives the resonance within <!--v:wide_d1_uniform_gap-->1<!--/v--> kHz of the computed spectrum (Fig. A34.1b).

The decrease has two parts. The lowest estimate falls from <!--v:guided_low-->0.011<!--/v--> in guided light to <!--v:still_n-->0.0055<!--/v--> in wide light when the lattice leaves the D1 line unshifted. The light shift of the control then stays constant along an orbit. With the shift of the line, which moves the narrow resonance along with the sideband, it falls to <!--v:wide_low-->0.0023<!--/v-->. On the D2 line the two values are <!--v:wide_d2_uniform-->0.0095<!--/v--> and <!--v:wide_d2_guided-->0.011<!--/v-->, since the level F′ = 3 already makes the resonance follow in guided light.

## E. The settings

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

*__Table 34.2. The settings of the clock pair of the D1 line without and with the shifting tone.__ One atom in a site from 200/30 µK, in pure light and a steady field.*

<!-- begin tone -->
| Setting | without the tone | with the tone |
|---|---|---|
| magnetic field B | 21.8 G | 34.5 G |
| detuning of the pair Δ/2π | 60 MHz | 78 MHz |
| probe ratio Ω_p/Ω_c | 0.138 | 0.070 |
| offset of the narrow resonance ε/2π | +59 kHz | +70 kHz |
| two-photon detuning δ_eff/2π | −22 kHz | +49 kHz |
| detuning of the pump | −6 MHz | −4 MHz |
| its reduced Rabi frequency | 2.5 MHz | 2.0 MHz |
| detuning of the repumper | +13 MHz | +28 MHz |
| its reduced Rabi frequency  | 1.0 MHz | 2.4 MHz |
| detuning of the shifting tone | none | −0.58 GHz |
| its reduced Rabi frequency   | none | 41 MHz |
<!-- end tone -->
