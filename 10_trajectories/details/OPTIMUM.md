# 10. Quantum trajectories: optimum, map and cooling beyond 10 ms

<!-- begin nav -->
[← 9. Radial motion](../../09_radial_motion/README.md) · [10. Quantum trajectories](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Search around the optimum of chapter 9](#search-around-the-optimum-of-chapter-9) · [Cooling beyond 10 ms](#cooling-beyond-10-ms)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 2.498 |
| detuning of the control Δ/2π | 37.6 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +5.5 kHz, +7.8 kHz |
| control: Ω_c/2π | 7.65 MHz |
| probe: Ω_p/2π | 0.862 MHz |
| probe ratio Ω_p/Ω_c | 0.113 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.30 |
| magnetic field along the fiber axis B | +55 mG |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −956 MHz, 478 MHz, −1, held |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound, held |
| electro-optic modulator: f_EOM, index β | 7791 MHz, 0.532 |
| forward power at the atoms | 0.141 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1810 MHz, −102 MHz |
| ⟨n⟩ after 10 ms | (1.817 ± 0.033) × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 1.5 × 10⁻² |
| ⟨n⟩ after 20 ms, and its mean over 15 to 20 ms | (1.605 ± 0.029) × 10⁻², (1.613 ± 0.013) × 10⁻² |
<!-- end optimum -->

*Table 10.4. The optimum of the trajectories, and the settings of the apparatus that realize it.*

## Map

![Optimization map](../images/fig3_map.png)

*__Fig. 10.3. Optimization map.__ (a) ⟨n⟩ after 10 ms of <!--v:map_count-->4351<!--/v--> trajectories at each point of a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning. (b) The same points against the quasi-static description of chapter 9 at the same settings, with their standard errors, and the line of equal values (dashed).*

Over the <!--v:map_points-->49<!--/v--> points of the map the trajectories give between <!--v:map_low-->0.45<!--/v--> and <!--v:map_high-->0.79<!--/v--> times the quasi-static value, and <!--v:map_center-->0.58<!--/v--> times at the optimum<!--v:map_lowest-->, where both are lowest<!--/v--> (Fig. 10.3b). <!--v:discussion_optimum-->The quasi-static description misjudges ⟨n⟩, which the trajectories put at 0.45 to 0.79 times its value over the map, but, within the resolution of the search, not the settings that minimize it: every neighbor of the optimum of chapter 9 in the search raises ⟨n⟩ after 10 ms, and the trajectories of the map are lowest at the same settings (Figs. 10.3 and 10.4).<!--/v-->

## Search around the optimum of chapter 9

The search is a compass search from the optimum of chapter 9 over the detuning, the probe ratio, ε, δ_eff and the field, with the frequency shift f_A of the acousto-optic modulator and the back-reflection held. Its steps are the spacings of the map in Δ and r, over which the quasi-static ⟨n⟩ of chapter 9 rises by <!--v:qs_step_low-->7<!--/v--> to <!--v:qs_step_high-->23<!--/v--> percent around its optimum ([Fig. 9.2](../../09_radial_motion/details/OPTIMUM.md)). They are <!--v:step_eps-->20<!--/v--> kHz in ε and δ_eff, and <!--v:step_B-->0.02<!--/v--> G in the field, which moves the two-photon resonance of the second Λ system against that of the clock pair by <!--v:step_B_kHz-->28<!--/v--> kHz, <!--v:step_B_width-->0.48<!--/v--> times the width of the narrow resonance at the optimum of chapter 9. At each iteration the center and its ten neighbors, one step up and one step down in each coordinate, are each evaluated with the same <!--v:search_count-->20000<!--/v--> trajectories. The best neighbor becomes the center if it lowers ⟨n⟩ after 10 ms by more than <!--v:significance-->2.5<!--/v--> standard errors of the difference, about <!--v:resolution-->14<!--/v--> percent. Otherwise the search ends, because a smaller step would change ⟨n⟩ by less than this resolution. <!--v:search_outcome-->The search ended at its first iteration, after 11 evaluations: every neighbor of the optimum of chapter 9 raises ⟨n⟩ after 10 ms, by 0.1 to 3.0 standard errors of the difference, so that the trajectories keep the settings of chapter 9, within the resolution of the search (Fig. 10.4b).<!--/v-->

![Cooling at the optimum](../images/fig4_optimum.png)

*__Fig. 10.4. Cooling at the optimum.__ (a) ⟨n⟩ against time from the default initial temperature, at the optimum, the mean of <!--v:count-->99993<!--/v--> trajectories with its standard error (band), and its mean over the last 5 ms (dotted). At the optimum of chapter 9, the trajectories (dash-dotted, with band) and the quasi-static description of that chapter (dashed). (b) The change of ⟨n⟩ after 10 ms one step up and one step down in each coordinate of the search, from its last center, with the standard errors of the differences.*

## Cooling beyond 10 ms

The cloud is still cooling after 10 ms: after 20 ms ⟨n⟩ = <!--v:n20-->(1.605 ± 0.029) × 10⁻²<!--/v-->, and its mean over <!--v:late_from-->15<!--/v--> to <!--v:late_to-->20<!--/v--> ms differs from its value after 10 ms by <!--v:late_change-->−9.2 ± 1.8<!--/v--> percent (Fig. 10.4a). The trajectories therefore give no stationary value within 20 ms, and the chapter keeps ⟨n⟩ after 10 ms as its figure of merit. A longer cooling time lowers ⟨n⟩ further. In 20 ms a fraction <!--v:lost_20ms-->0.03<!--/v--> of the atoms of the cloud is lost, <!--v:wall_20ms-->0.01<!--/v--> on the wall of the core.
