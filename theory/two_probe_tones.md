# Theory: Cooling across the core and two probe tones

<!-- begin nav -->
[← Four paths in two Λ systems](four_paths.md) · [Theory](README.md) · [All chapters](../README.md#chapters) · [Index](../docs/INDEX.md) · [1. Three-level model →](../chapters/01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [T.29 The cooling condition across the core](#t29-the-cooling-condition-across-the-core) · [T.30 An atom that crosses the core](#t30-an-atom-that-crosses-the-core) · [T.31 Two drive tones, three probes](#t31-two-drive-tones-three-probes) · [T.32 The atom under three probe lines](#t32-the-atom-under-three-probe-lines) · [T.33 The gain of a second tone](#t33-the-gain-of-a-second-tone)
<!-- end contents -->

## T.29 The cooling condition across the core

The sections before hold the atom on the fiber axis. In the cloud the atoms spread over the core. At the distance r from the axis the lattice and the cooling light have the fraction p(r) of their intensity on the axis, the profile of the guided mode. The axial frequency follows the square root of the lattice depth, ω_z(r) ≃ ω_z(0)p(r)^{1/2}. The light shift of the narrow resonance follows Eq. (T.10) with the local intensity and the local detuning,

```math
\delta_+(r) \simeq \frac{\Omega^2p(r)}{4\Delta(r)}, \qquad \Delta(r) = \Delta(0) + \omega_S\left[1 - p(r)\right], \qquad (T.47)
```

where ω_S is the light shift of the transition by the lattice on the axis (Sect. T.19). An atom cools at its full rate where the narrow resonance meets its red sideband. With the two-photon detuning δ_eff of the probe from the light-shifted clock states, this condition is ε(r) = 0 for the offset

```math
\varepsilon(r) = \delta_+(r) - \omega_z(r) - \delta_\mathrm{eff}(r). \qquad (T.48)
```

The light shift falls faster with the distance than the axial frequency. One probe therefore meets the condition on a circle around the axis (Fig. T.13a). The atoms within the half-width γ₊(r)/2 of it cool well.

On the D1 line, at the optimum of [chapter 10](../chapters/10_trajectories/README.md), ε/2π falls from <!--v:pt_axis_d1-->+81<!--/v--> kHz on the axis to <!--v:pt_min_d1-->−96<!--/v--> kHz at <!--v:pt_rmin_d1-->16<!--/v--> µm. The circle has a radius of <!--v:pt_ring_d1-->6.7<!--/v--> µm. On the D2 line, at the design of [chapter 13](../chapters/13_second_drive/README.md), ε/2π stays between <!--v:pt_axis_d2-->+25<!--/v--> and <!--v:pt_min_d2-->−19<!--/v--> kHz up to 15 µm. The half-width on the axis is <!--v:pt_half_d2-->19<!--/v--> kHz there. One probe thus cools nearly the whole core.

![The offset of the narrow resonance across the core, the cooling of an atom on its orbit, the light of two drive tones and the estimated gain](images/fig13_probe_tones.png)

*__Fig. T.13. One and two probe tones for atoms across the core.__ (a) The offset ε(r) of the narrow resonance from the red sideband at the designs of chapters 10 (D1) and 13 (D2), with its half-width γ₊(r)/2 on either side (shaded). Circles mark where one probe cools best. (b) The distance of one atom from the axis on the D1 line, with that circle dotted. Below, its cooling rate by the probe of the design and by a component of the same power 60 kHz lower. (c) The powers of the three returned lines against the amplitude ratio ξ of the two drive tones, after Eq. (T.51), for the peak power of one tone. The gray line is the sum of all lines. (d) The lowest ⟨n⟩ with two drive tones over the lowest with one, for the three-level atom and a first line of the same power.*

## T.30 An atom that crosses the core

The radial motion takes each atom across the core and back in about <!--v:pt_period-->0.2<!--/v--> ms, while the cooling lasts a few milliseconds. What counts is the mean of the rates of Eq. (T.22) over the radial period T_r,

```math
\overline{W} = \frac{1}{T_r}\int_0^{T_r}\left[A_-(r(t)) - A_+(r(t))\right]dt. \qquad (T.49)
```

An atom whose orbit crosses the circle is cooled in two short flashes per radial period (Fig. T.13b). At 200 µK this holds for <!--v:pt_cross-->78<!--/v--> percent of the atoms on the D1 line. The others stay inside the circle (<!--v:pt_in-->9<!--/v--> percent) or outside it (<!--v:pt_out-->13<!--/v--> percent). At 400 µK these parts are <!--v:pt_in_hot-->5<!--/v--> and <!--v:pt_out_hot-->16<!--/v--> percent.

**Discussion.** An atom held off the circle would hardly cool with one probe. The radial motion brings most atoms through the circle many times. It already does most of what a second probe frequency is meant to do.

## T.31 Two drive tones, three probes

Two radio-frequency tones f₁ and f₂ = f₁ + Δf with the amplitude ratio ξ drive the acousto-optic modulator (AOM) of the back-reflection. The sound wave then has the envelope 1 + ξe^{iφ} with φ = 2πΔf t. The light passes the modulator twice. Where the modulator diffracts little light, each pass diffracts in proportion to this envelope and the returned field carries its square,

```math
\left(1 + \xi e^{i\varphi}\right)^2 = 1 + 2\xi e^{i\varphi} + \xi^2e^{2i\varphi}. \qquad (T.50)
```

These are three lines, shifted by −2f₁, −(f₁ + f₂) and −2f₂. Their powers stand as 1 : 4ξ² : ξ⁴. The middle line carries the factor 4 because either tone can act in either passage, and the two amplitudes add. Each line holds a probe and an F = 2 repumper. A probe at the offset ν from the first one cools best on the circle where ε(r) = ν.

The design diffracts η_A = 85 percent of the light at each pass, and the modulator saturates there. The amplitude of one pass is then

```math
a(\varphi) = \sin\left(\kappa_0\frac{\left|1 + \xi e^{i\varphi}\right|}{1 + \xi}\right)\frac{1 + \xi e^{i\varphi}}{\left|1 + \xi e^{i\varphi}\right|}, \qquad \sin^2\kappa_0 = \eta_\mathrm{A}, \qquad (T.51)
```

for a drive whose peak is that of one tone, and the returned field is proportional to its square. The saturation protects the strong line (Fig. T.13c). At ξ = 0.2 the first line keeps <!--v:pt_first-->0.61<!--/v--> and the second <!--v:pt_second-->0.07<!--/v--> of the power that one tone returns. All the lines together return <!--v:pt_total-->0.68<!--/v--> at ξ = 0.2 and <!--v:pt_total_one-->0.45<!--/v--> at ξ = 1. A stronger sideband of the electro-optic modulator can restore the power of the probe.

## T.32 The atom under three probe lines

A weak probe drives the atom linearly. The amplitude of |e⟩ is the sum of three terms, one for each line at its own detuning. The excitation rate contains their squares and cross terms that oscillate at Δf and 2Δf. When the beat is fast against the cooling, the cross terms average out. The rates of the lines then add,

```math
A_\mp = (2\eta)^2\sum_k P_kS(\delta_\mathrm{eff} + \nu_k \pm \omega_z), \qquad (T.52)
```

with P_k the power of the line k over that of the single probe and ν_k its offset.

The dark state of Eq. (T.6) belongs to one two-photon detuning. No superposition is dark for two lines at once. An atom in the dark state of one line scatters the other on the carrier, at the rate P_kS(ν_k). By Eq. (T.16) this rate grows as ν_k² for small offsets. Each such photon heats the atom by its recoil, and two in three take it out of the clock pair. This is the price of the second tone.

Two separations are to be avoided. Near the axial frequency the carrier of one line falls on the narrow resonance of another. This frequency falls from <!--v:pt_wz_axis-->301<!--/v--> kHz on the axis to <!--v:pt_wz_edge-->95<!--/v--> kHz at 20 µm. Near twice the radial frequency, about 6.7 kHz, the beat of the light shifts would drive the radial motion.

## T.33 The gain of a second tone

Equations (T.49) and (T.52) give an estimate of ⟨n⟩ after 10 ms for the three-level atom on the orbits of the cloud. The heating holds the blue sideband and the recoil of the carrier photons. The first line keeps the power of the single probe, so that a second tone asks for more light. For each ξ the separation and the frequency of the first line are chosen for the lowest ⟨n⟩ (Fig. T.13d).

On the D1 line the best second tone is weak. With ξ = <!--v:pt_xi_d1-->0.3<!--/v--> and lines <!--v:pt_gap_d1-->70<!--/v--> kHz lower it reduces ⟨n⟩ by <!--v:pt_gain_d1-->17<!--/v--> percent at 200/30 µK. At 400/60 µK it gains <!--v:pt_gain_d1_hot-->19<!--/v--> percent, with ξ = <!--v:pt_xi_d1_hot-->0.3<!--/v--> and lines <!--v:pt_gap_d1_hot-->100<!--/v--> kHz lower. The hotter cloud gains slightly more, since more of its atoms stay outside the circle. On the D2 line no second tone lowers ⟨n⟩.

The estimate leaves out the leaks from the clock pair, which make every scattered photon more expensive. The gain of the real atom is therefore expected to be smaller. A computation of the moving cloud with the beat is [planned](../docs/planned/38_two_aom_tones.md).

**Discussion.** The spread of ε(r) over the core against the width γ₊ decides whether a second tone can help. On the D1 line the spread is <!--v:pt_spread_d1-->3.0<!--/v--> times the width on the axis, on the D2 line <!--v:pt_spread_d2-->1.2<!--/v--> times. Where one probe covers the core, a second one only adds scattering.
