# 1. Three-level model: optimum, tolerances and initial temperatures

<!-- begin nav -->
[← 0. EIT cooling theory](../../00_theory/README.md) · [1. Three-level model](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [2. Lattice-site motion →](../../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Optimum](#optimum) · [Map](#map) · [Two-photon detuning and tolerances](#two-photon-detuning-and-tolerances) · [Initial temperature](#initial-temperature) · [Discussion](#discussion)
<!-- end contents -->

## Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|g₁⟩, the ground state of the probe, \|g₂⟩ and \|e⟩ empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.615 |
| detuning of the control Δ/2π | 244.1 MHz |
| two-photon detuning δ/2π | +30.8 kHz |
| control: Ω_c/2π, power | 18.02 MHz, 0.68 µW |
| probe: Ω_p/2π, power | 0.245 MHz, 0.37 nW |
| probe ratio Ω_p/Ω_c | 0.0136 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.10 |
| ⟨n⟩ after 10 ms | 1.0 × 10⁻⁴ |
| stationary ⟨n⟩ | 8.4 × 10⁻⁵ |
<!-- end optimum -->

*Table 1.3. The optimum of the three-level model for the initial temperature of 200/30 µK (radial/axial). The powers are those of a guided LP01 beam that produces the stated Rabi frequency on the fiber axis ([Appendix B](APPENDIX.md#b-rabi-frequencies-and-powers)). The probe ratio Ω_p/Ω_c and Ω²/[4ω_z(Δ + ω_z)] are defined in [section 0.7](../../00_theory/details/RATES.md#011-cooling-condition-and-cooling-limit).*

The settings are optimized with the master equation. At every point (Δ, r) of Fig. 1.3, at δ = 0, the common power is optimized through Ω²/[4ω_z(Δ + ω_z)], and the best point is then refined in all four settings simultaneously. The closed forms place the narrow resonance where the master equation places it: at δ = 0 the best value of Ω²/[4ω_z(Δ + ω_z)] is <!--v:p0-->1.0003<!--/v-->. At the lattice Lamb–Dicke parameter, however, they overestimate the cooling rate and underestimate the stationary occupation ([closed-form validity](BENCHMARK.md#closed-form-validity)).

## Map

![Optimization maps](../images/fig3_map.png)

*__Fig. 1.3. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio, each at its best common power and at δ = 0. White lines are contours. The optimum after 10 ms (star) lies at finite settings, whereas the stationary ⟨n⟩ decreases monotonically toward a weak probe and a large detuning.*

The stationary ⟨n⟩ has no minimum at finite settings (Fig. 1.3b): it falls as the probe weakens and Δ grows, yet it exceeds (Γ/4Δ)² by a factor that grows with Δ, from <!--v:excess_low-->1.19<!--/v--> at Δ/2π = 25 MHz to <!--v:excess_high-->3.37<!--/v--> at 1.6 GHz for r = 0.003 (Fig. 1.2c). At the same time the cooling slows, because the narrow width decreases as Δ⁻¹, Eq. (0.28), and a weak probe drives the red sideband slowly. The optimum after 10 ms therefore lies where the cooling is just complete within that time (Fig. 1.4a), and its stationary ⟨n⟩, <!--v:nss-->8.4 × 10⁻⁵<!--/v-->, stays above the limit (Γ/4Δ)² = <!--v:floor-->3.47 × 10⁻⁵<!--/v-->.

## Two-photon detuning and tolerances

A nonzero two-photon detuning lowers ⟨n⟩ after 10 ms by <!--v:gain-->8<!--/v--> percent, to <!--v:n10-->1.0 × 10⁻⁴<!--/v-->: Ω² lies <!--v:excess-->10<!--/v--> percent above the cooling condition, Eq. (0.26), while the narrow resonance, at δ₊/2π = <!--v:shift-->332.08<!--/v--> kHz and with δ/2π = <!--v:delta-->+30.77<!--/v--> kHz, remains on the red sideband of the carrier, δ₊ − δ = ω_z. The heating, which samples the spectrum at δ − ω_z, then lies closer to its zero at the two-photon resonance: at these powers the blue-sideband excitation is <!--v:heat_ratio-->0.89<!--/v--> of its value at δ = 0, while the carrier, now δ away from the zero, is excited at only <!--v:carrier-->1 × 10⁻⁶<!--/v--> S₀. Its width, γ₊/2π = <!--v:width-->7.80<!--/v--> kHz, sets the tolerances (Fig. 1.4b, c): a common change of both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by a factor of <!--v:power_rise-->13<!--/v-->, and a change of δ by 2.4 kHz raises it by <!--v:delta_rise-->41<!--/v--> percent.

![Cooling at the optimum and its tolerances](../images/fig4_optimum.png)

*__Fig. 1.4. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, at the best settings with δ = 0 (Δ/2π = <!--v:Delta0-->226.3<!--/v--> MHz, Ω_p/Ω_c = <!--v:ratio0-->0.0150<!--/v-->, ⟨n⟩ = <!--v:n10_0-->1.1 × 10⁻⁴<!--/v--> after 10 ms), and from the closed-form rate equation at those settings, which relaxes at W = <!--v:W_closed-->3.2 × 10³<!--/v--> s⁻¹ toward <!--v:nss_closed-->4.0 × 10⁻⁵<!--/v-->, whereas the master equation reaches <!--v:nss0-->9.2 × 10⁻⁵<!--/v--> in the stationary state. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of both powers and against δ, around the optimum.*

## Initial temperature

The optimum depends on the initial axial distribution: a hotter cloud has more motional quanta to remove in the same time, and a colder one leaves more of the 10 ms to approach the stationary state. Fig. 1.7 compares the optima for the initial temperatures of 100/15, 200/30 and 400/60 µK (radial/axial) of [Table 1.2](MODEL.md#parameters), whose radial part acts only from chapter 8, each found by the same map and refinement, and Fig. 1.5 shows the cooling from each at its own optimum.

<!-- begin starts_text -->
![The optimum against the initial temperature](../images/fig7_starts.png)

*__Fig. 1.7. The optimum against the initial temperature.__ The optimum of each initial temperature, radial/axial, found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d to i) The detuning Δ/2π of the control, its Rabi frequency Ω_c/2π, the probe ratio Ω_p/Ω_c, the width γ₊/2π of the narrow dressed state, the two-photon detuning δ/2π and the light-shift ratio Ω²/[4ω_z(Δ + ω_z)], with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z.*
<!-- end starts_text -->

From 100/15 µK (⟨n⟩ = <!--v:nstart_colder-->0.617<!--/v-->) the optimum reaches <!--v:n10_colder-->4.3 × 10⁻⁵<!--/v--> after 10 ms, and from 400/60 µK (⟨n⟩ = <!--v:nstart_hotter-->3.670<!--/v-->) it reaches <!--v:n10_hotter-->2.4 × 10⁻⁴<!--/v-->. At the settings optimized for 200/30 µK, the same two clouds would reach <!--v:at_default_colder-->8.43 × 10⁻⁵<!--/v--> and <!--v:at_default_hotter-->1.93 × 10⁻³<!--/v-->. The optimum follows the initial temperature. For 400/60 µK it moves to Δ/2π = <!--v:Delta_hotter-->155.6<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_hotter-->0.0212<!--/v-->, which widen the narrow resonance and raise the cooling rate at the cost of a higher stationary occupation. Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_hotter-->8<!--/v--> compared with the settings for 200/30 µK (Fig. 1.7b). For 100/15 µK it moves to Δ/2π = <!--v:Delta_colder-->401.4<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_colder-->0.0095<!--/v-->, which lower the stationary occupation. From 400/60 µK the result depends on the levels near the depth: removing four of the <!--v:N_kept-->37<!--/v--> levels lowers ⟨n⟩ after 10 ms by <!--v:hot_trunc-->9<!--/v--> percent ([validation](VALIDATION.md#axial-motion-truncation)). The harmonic model does not describe these levels, and chapter 2 replaces them with the bound states of the site.

![Cooling dynamics from each initial temperature](../images/fig5_dynamics.png)

*__Fig. 1.5. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at 0, 0.3, 1, 3 and 10 ms: the low levels empty within a few milliseconds, while the levels above n ≈ 5, for which the Lamb–Dicke expansion fails, cool slowly and leave a long tail. The small rise at the highest kept level, at populations below 10⁻⁷, results from truncating the motion at that level, and the [validation](VALIDATION.md) bounds its weight.*

## Discussion

The optimum is narrow in the powers ([tolerances](#two-photon-detuning-and-tolerances)), because the narrow resonance must stay on the red sideband within its width. For the same reason it holds only near the fiber axis: off the axis, the light shift of the narrow state follows the intensity of the 795 nm light, while the trap frequency follows the square root of the lattice intensity. The resonance then moves off the red sideband by more than half its width beyond a distance r = <!--v:r_tol-->2.3<!--/v--> µm from the axis. A cloud at 200 µK has a radial spread of <!--v:sigma_r-->6.6<!--/v--> µm, and only <!--v:inside-->6<!--/v--> percent of its atoms lie within that distance. Chapters 8 to 10 address the radial distribution of the atoms.

The model is a closed Λ system with a harmonic axial motion. Chapter 2 replaces the harmonic oscillator with the bound states of the lattice site, and chapter 3 replaces the Λ system with the sixteen sublevels of the D1 line and two repumping tones. Chapter 4 derives the four tones from one laser through a fiber electro-optic modulator (EOM) and a double-passed acousto-optic modulator (AOM), which tie their frequencies and powers together.
