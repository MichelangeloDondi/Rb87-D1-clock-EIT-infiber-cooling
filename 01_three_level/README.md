# 1. Three-level model

<!-- begin nav -->
[← 0. EIT cooling theory](../00_theory/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [2. Lattice-site motion →](../02_lattice_motion/README.md)
<!-- end nav -->

This chapter applies the theory of [chapter 0](../00_theory/README.md) to the Λ system of the clock states |1,−1⟩ and |2,+1⟩ of ⁸⁷Rb and |2′,0⟩ of the D1 line. The axial motion of the atom is a harmonic oscillator in a site of the lattice. The master equation with the exact recoil operator replaces the closed forms. The closed forms overestimate the cooling rate and underestimate the stationary ⟨n⟩ at the lattice Lamb–Dicke parameter η = <!--v:eta-->0.110<!--/v-->. The four settings are the detuning of the control, the two-photon detuning and the two powers. They are optimized for ⟨n⟩ after 10 ms. The optimum lies where the cooling is just complete within that time (Table 1.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.615 to 1.0 × 10⁻⁴ in 10 ms. After 10 ms more than 99.9 percent of the atoms are in the axial ground level.
<!-- end result -->

<!-- begin summary -->
| | chapter 1 |
|---|---|
| ⟨n⟩ after 10 ms, model of chapter 1 | 1.0 × 10⁻⁴ |
| detuning of the control Δ/2π | 244.1 MHz |
| two-photon detuning of the tones δ/2π | +30.8 kHz |
| control: Ω_c/2π, power | 18.02 MHz, 0.68 µW |
| probe: Ω_p/2π, power | 0.245 MHz, 0.37 nW |
<!-- end summary -->

*Table 1.1. The optimum of chapter 1 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩. The powers are those of a guided LP01 beam with the stated Rabi frequency on the fiber axis.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Closed forms against the master equation](#closed-forms-against-the-master-equation) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile](#fano-profile) · [The optimum against the initial temperature](#the-optimum-against-the-initial-temperature)
<!-- end contents -->

## Model and parameters

### Model

The clock states |g₁⟩ = |F = 1, m_F = −1⟩ and |g₂⟩ = |F = 2, m_F = +1⟩ of 5S₁/₂ together with |e⟩ = |F′ = 2, m_F′ = 0⟩ of 5P₁/₂ form the Λ system (Fig. 1.1). The control drives |g₂⟩ → |e⟩ with σ⁻ polarization and propagates along +z. The probe drives |g₁⟩ → |e⟩ with σ⁺ polarization and propagates along −z. The model is that of Eqs. (0.17) and (0.18) of [chapter 0](../00_theory/README.md#07-the-trapped-atom-and-its-motional-sidebands) with four specifications for this atom and this lattice ([Appendix](APPENDIX.md)):

* The levels carry no Zeeman or Stark shifts, which enter in chapter 5. The lattice enters here only through the axial oscillator.
* The state |e⟩ decays into |g₁⟩ and |g₂⟩ in the ratio b₁ : b₂ = 1 : 3 of the squared dipole matrix elements of the two legs. The emitted photon follows the σ dipole pattern about the fiber axis, 𝒩(u) = 3(1 + u²)/8 (Appendix A).
* The axial motion is the harmonic oscillator of frequency ω_z, set by the curvature at the bottom of the site. It retains the N = <!--v:N_kept-->37<!--/v--> levels below the lattice depth, and a recoil into higher levels counts as loss. The recoil operator is not expanded in η (Appendix C). In the site itself the level spacing decreases by about one lattice-photon recoil energy per quantum, E_r/h = <!--v:recoil-->2.03<!--/v--> kHz. Chapter 2 includes this decrease.
* Every atom is initially in |g₁⟩ = |F = 1, m_F = −1⟩. This state is that of a complete optical pumping, which the model assumes. The distribution over the axial levels is thermal at the axial temperature (Table 1.2).

### Level scheme

![The three levels of the model at the optimum](images/fig1_scheme.png)

*__Fig. 1.1. The three levels of the model at the optimum.__ The optimum of [Table 1.3](#optimum) on a common frequency axis. (a) The control (a2) is detuned by Δ/2π = <!--v:Delta-->244.1<!--/v--> MHz above the excited sublevel at which the two excitation paths interfere (vermilion), and the probe (b2) by D/2π = Δ/2π + δ/2π. The shaded ground sublevels form the dark state. Each tone has its own color, the same in every chapter. The breaks of the frequency axis are visual cuts labeled with the intervals they remove. The table lists for each transition its dipole factor, its Rabi frequency and its saturation parameter s. It also lists the detuning of each transition with its Stark and Zeeman shifts, both zero in this chapter. Arrow widths are proportional to the Rabi frequencies, so the probe arrow is <!--v:probe_width-->1.4<!--/v--> percent as wide as the control arrow. (b to d) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. Without field and trap light in this chapter the sublevels lie on these levels. The enlargement shows the virtual levels of the tones with the arrows that reach them. These arrows are drawn with the slope they have in (a) and are therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table. A label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the axial levels n of each clock state.<!--/v-->*

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| trap wavelength | 1064 nm | the lattice depth, the axial frequency and the Lamb–Dicke parameter |
| trap beams | two counter-propagating beams of 500 mW each, with the same linear polarization | a standing wave with an antinode intensity of four times the peak intensity of one beam |
| trap mode | LP01, 1/e² intensity radius 19 µm | the intensity on the fiber axis |
| lattice depth U/h on the axis | 11.19 MHz (536.9 µK) | derived |
| axial trap frequency ω_z/2π | 301.24 kHz | derived from the curvature of the site at its bottom |
| Lamb–Dicke parameter η of one 795 nm photon | 0.110 | derived |
| axial motion | harmonic oscillator of frequency ω_z, the curvature of the site | 37 levels below the depth kept, and a recoil above them is loss |
| magnetic field | none | no Zeeman shifts. The polarizations are labeled about the fiber axis z. The field enters in chapter 5 |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩, probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system, whose detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| initial internal state and initial temperature, radial/axial | all atoms in \|1,−1⟩, every other sublevel empty. 100/15 µK (⟨n⟩ = 0.617), 200/30 µK (⟨n⟩ = 1.615) and 400/60 µK (⟨n⟩ = 3.670) | the internal state is that of a complete optical pumping, which the model assumes. The axial temperature sets the thermal distribution over the harmonic levels, and the radial temperature acts from chapter 8 |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| position of the atoms | on the fiber axis, at the bottom of a lattice site | all atoms share the same dynamics |
<!-- end parameters -->

*Table 1.2. The parameters of the apparatus and of the study.*

## Closed forms against the master equation

### Closed-form validity

The closed forms of chapter 0 hold to second order in η and for a weak excitation of the narrow resonance, [Eq. (0.29)](../00_theory/README.md#011-cooling-condition-and-cooling-limit). Fig. 1.2 compares them with the master equation at the lattice Lamb–Dicke parameter η = <!--v:eta-->0.110<!--/v--> and at a tenth of it.

![Closed forms against the master equation](images/fig2_benchmark.png)

*__Fig. 1.2. Closed forms against the master equation.__ The closed forms agree with the master equation only when both η and the probe are small. Closed forms (dashed) and master equation at η = <!--v:eta-->0.110<!--/v--> (circles) and at η/10 (triangles). All curves are at the cooling condition of Eq. (0.26) and at δ = 0. (a) Stationary ⟨n⟩ and (b) relaxation rate W at η/10 against r at Δ/2π = <!--v:bench_Delta-->200<!--/v--> MHz. W is the slowest decay rate of the populations. (c) Stationary ⟨n⟩ against Δ at r = <!--v:weak_ratio-->0.003<!--/v-->.*

With η reduced tenfold the master equation reproduces the closed forms. The stationary ⟨n⟩ agrees within <!--v:bench_nss-->2.1<!--/v--> percent for Ω_p/Ω_c ≤ 0.017 at Δ/2π = 200 MHz and for Δ/2π from 25 MHz to 1.6 GHz at r = 0.003. The rate W agrees with Eq. (0.22) within <!--v:bench_W-->0.6<!--/v--> percent up to r = 0.03. The next decay rates lie at 2W and 3W, as the rate equation (0.17) predicts. At larger r the rate falls below Eq. (0.22), to <!--v:W_sat-->0.57<!--/v--> of it at r = 0.3. Here ⟨n⟩A₋ approaches b₁γ₊ and the probe saturates the narrow resonance, Eq. (0.29).

At η = <!--v:eta-->0.110<!--/v--> the stationary ⟨n⟩ exceeds the closed form by <!--v:excess_real-->21<!--/v--> percent already at Ω_p/Ω_c = <!--v:r_min-->0.003<!--/v-->. This excess is a correction of higher order in η and grows approximately as r². The relaxation is no longer a single exponential. Beyond the Lamb–Dicke regime the sideband coupling of a level grows more slowly than n. The higher levels cool more slowly than Eq. (0.22) predicts. The slowest decay rate of the master equation falls as levels are added. At r = <!--v:slow_ratio-->0.0169<!--/v--> it is <!--v:slow_first-->1854<!--/v--> s⁻¹ with N = <!--v:slow_N_first-->12<!--/v--> levels and <!--v:slow_last-->1064<!--/v--> s⁻¹ with N = <!--v:slow_N_last-->26<!--/v-->. Eq. (0.22) gives <!--v:slow_closed-->3618<!--/v--> s⁻¹ ([validation](VALIDATION.md#slowest-relaxation-rate)). At this η the closed forms are compared with the master equation through ⟨n⟩(t) itself ([Fig. 1.4a](#two-photon-detuning-and-tolerances)).

## Optimum, tolerances and initial temperatures

### Optimum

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

*Table 1.3. The optimum of the three-level model for the initial temperature of 200/30 µK (radial/axial). The powers are those of a guided LP01 beam that produces the stated Rabi frequency on the fiber axis ([Appendix B](APPENDIX.md#b-rabi-frequencies-and-powers)). The probe ratio Ω_p/Ω_c and Ω²/[4ω_z(Δ + ω_z)] are defined in [section 0.7](../00_theory/README.md#011-cooling-condition-and-cooling-limit).*

The settings are optimized with the master equation. The common power is optimized through Ω²/[4ω_z(Δ + ω_z)] at every point (Δ, r) of Fig. 1.3 and at δ = 0. The best point is then refined in all four settings simultaneously. The closed forms place the narrow resonance where the master equation places it: at δ = 0 the best value of Ω²/[4ω_z(Δ + ω_z)] is <!--v:p0-->1.0003<!--/v-->. However, at the lattice Lamb–Dicke parameter they overestimate the cooling rate and underestimate the stationary occupation ([closed-form validity](#closed-form-validity)).

### Map

![Optimization maps](images/fig3_map.png)

*__Fig. 1.3. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio, each at its best common power and at δ = 0. White lines are contours. The optimum after 10 ms (star) lies at finite settings, whereas the stationary ⟨n⟩ decreases monotonically toward a weak probe and a large detuning.*

The stationary ⟨n⟩ has no minimum at finite settings (Fig. 1.3b). It falls as the probe weakens and Δ grows. Yet it exceeds (Γ/4Δ)² by a factor that grows with Δ. The factor is <!--v:excess_low-->1.19<!--/v--> at Δ/2π = 25 MHz and <!--v:excess_high-->3.37<!--/v--> at 1.6 GHz for r = 0.003 (Fig. 1.2c). At the same time the cooling slows for two reasons. The narrow width decreases as Δ⁻¹, Eq. (0.28). A weak probe drives the red sideband slowly. The optimum after 10 ms therefore lies where the cooling is just complete within that time (Fig. 1.4a). Its stationary ⟨n⟩ is <!--v:nss-->8.4 × 10⁻⁵<!--/v--> and stays above the limit (Γ/4Δ)² = <!--v:floor-->3.47 × 10⁻⁵<!--/v-->.

### Two-photon detuning and tolerances

A nonzero two-photon detuning lowers ⟨n⟩ after 10 ms by <!--v:gain-->8<!--/v--> percent to <!--v:n10-->1.0 × 10⁻⁴<!--/v-->. Here Ω² lies <!--v:excess-->10<!--/v--> percent above the cooling condition, Eq. (0.26). The narrow resonance remains on the red sideband of the carrier, δ₊ − δ = ω_z. Its shift is δ₊/2π = <!--v:shift-->332.08<!--/v--> kHz at δ/2π = <!--v:delta-->+30.77<!--/v--> kHz. The heating samples the spectrum at δ − ω_z and then lies closer to its zero at the two-photon resonance. At these powers the blue-sideband excitation is <!--v:heat_ratio-->0.89<!--/v--> of its value at δ = 0. The carrier is excited at only <!--v:carrier-->1 × 10⁻⁶<!--/v--> S₀, now δ away from the zero. The width γ₊/2π = <!--v:width-->7.80<!--/v--> kHz of the narrow resonance sets the tolerances (Fig. 1.4b, c). A common change of both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by a factor of <!--v:power_rise-->13<!--/v-->. A change of δ by 2.4 kHz raises ⟨n⟩ by <!--v:delta_rise-->41<!--/v--> percent.

![Cooling at the optimum and its tolerances](images/fig4_optimum.png)

*__Fig. 1.4. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum, at the best settings with δ = 0 and from the closed-form rate equation at those settings. The best settings with δ = 0 are Δ/2π = <!--v:Delta0-->226.3<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio0-->0.0150<!--/v-->, and give ⟨n⟩ = <!--v:n10_0-->1.1 × 10⁻⁴<!--/v--> after 10 ms. The closed-form rate equation relaxes at W = <!--v:W_closed-->3.2 × 10³<!--/v--> s⁻¹ toward <!--v:nss_closed-->4.0 × 10⁻⁵<!--/v-->. The master equation reaches <!--v:nss0-->9.2 × 10⁻⁵<!--/v--> in the stationary state. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of both powers and against δ around the optimum.*

### Cooling dynamics from 100/15, 200/30 and 400/60 µK

![Cooling dynamics from each initial temperature](images/fig5_dynamics.png)

*__Fig. 1.5. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum at 0 and 0.3 ms and at 1, 3 and 10 ms. The low levels empty within a few milliseconds. The levels above n ≈ 5 cool slowly and leave a long tail, because the Lamb–Dicke expansion fails for them. The small rise at the highest kept level results from truncating the motion at that level. The rise occurs at populations below 10⁻⁷. The [validation](VALIDATION.md) bounds its weight.*

### Discussion

The optimum is narrow in the powers ([tolerances](#two-photon-detuning-and-tolerances)), because the narrow resonance must stay on the red sideband within its width. For the same reason the optimum holds only near the fiber axis. Off the axis the light shift of the narrow state follows the intensity of the 795 nm light. The trap frequency follows the square root of the lattice intensity. The resonance then moves off the red sideband by more than half its width beyond a distance r = <!--v:r_tol-->2.3<!--/v--> µm from the axis. A cloud at 200 µK has a radial spread of <!--v:sigma_r-->6.6<!--/v--> µm, and only <!--v:inside-->6<!--/v--> percent of its atoms lie within that distance. Chapters 8 to 10 address the radial distribution of the atoms.

The model is a closed Λ system with a harmonic axial motion. Chapter 2 replaces the harmonic oscillator with the bound states of the lattice site. Chapter 3 replaces the Λ system with the sixteen sublevels of the D1 line and two repumping tones. Chapter 4 derives the four tones from one laser through a fiber electro-optic modulator (EOM) and a double-passed acousto-optic modulator (AOM), which tie their frequencies and powers together.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig6_fano.png)

*__Fig. 1.6. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back. Their amplitudes therefore add before the rate is taken (a, b). Two resonances behave in the same way in a Fano profile. Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = −30.8 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to zero within the precision of the search (below 10⁻⁹).

The table gives the narrow peak and its offset from the red sideband at +301.2 kHz (e).

| | narrow peak |
|---|---|
| offset from the red sideband | +0.0 kHz |
| width γ/2π (full width at half maximum) | 7.8 kHz, 1.4 × 10⁻³ Γ |
| excitation of the red sideband relative to the blue one | 3.6 × 10⁴ |
<!-- end fano_text -->

## The optimum against the initial temperature

The optimum depends on the initial axial distribution. A hotter cloud has more motional quanta to remove in the same time. A colder one leaves more of the 10 ms to approach the stationary state. Fig. 1.7 compares the optima for the initial temperatures of 100/15, 200/30 and 400/60 µK (radial/axial) of [Table 1.2](#parameters). The radial part acts only from chapter 8. Each optimum is found by the same map and refinement. Fig. 1.5 shows the cooling from each at its own optimum.

<!-- begin starts_text -->
![The optimum against the initial temperature](images/fig7_starts.png)

*__Fig. 1.7. The optimum against the initial temperature.__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d) The detuning Δ/2π of the control. (e) Its Rabi frequency Ω_c/2π. (f) The probe ratio Ω_p/Ω_c. (g) The width γ₊/2π of the narrow dressed state. (h) The two-photon detuning δ/2π. (i) The light-shift ratio Ω²/[4ω_z(Δ + ω_z)], with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z.*
<!-- end starts_text -->

From 100/15 µK (⟨n⟩ = <!--v:nstart_colder-->0.617<!--/v-->) the optimum reaches <!--v:n10_colder-->4.3 × 10⁻⁵<!--/v--> after 10 ms, and from 400/60 µK (⟨n⟩ = <!--v:nstart_hotter-->3.670<!--/v-->) it reaches <!--v:n10_hotter-->2.4 × 10⁻⁴<!--/v-->. At the settings optimized for 200/30 µK, the same two clouds would reach <!--v:at_default_colder-->8.43 × 10⁻⁵<!--/v--> and <!--v:at_default_hotter-->1.93 × 10⁻³<!--/v-->. The optimum follows the initial temperature. For 400/60 µK it moves to Δ/2π = <!--v:Delta_hotter-->155.6<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_hotter-->0.0212<!--/v-->, which widen the narrow resonance and raise the cooling rate at the cost of a higher stationary occupation. Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_hotter-->8<!--/v--> compared with the settings for 200/30 µK (Fig. 1.7b). For 100/15 µK it moves to Δ/2π = <!--v:Delta_colder-->401.4<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_colder-->0.0095<!--/v-->, which lower the stationary occupation. From 400/60 µK the result depends on the levels near the depth: removing four of the <!--v:N_kept-->37<!--/v--> levels lowers ⟨n⟩ after 10 ms by <!--v:hot_trunc-->9<!--/v--> percent ([validation](VALIDATION.md#axial-motion-truncation)). The harmonic model does not describe these levels, and chapter 2 replaces them with the bound states of the site.

[Chapter 2](../02_lattice_motion/README.md) replaces the harmonic oscillator with the bound states of the lattice site. The anharmonicity of the site raises ⟨n⟩ after 10 ms substantially, both at these settings and at the settings re-optimized for the site.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
