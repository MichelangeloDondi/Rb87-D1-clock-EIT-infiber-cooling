# 1. Three-level model

This chapter applies the theory of chapter 0 to the Λ system formed by the clock states of ⁸⁷Rb and one excited sublevel of the D1 line, in the 1064 nm lattice of the fiber. It solves the master equation with the exact recoil operator, establishes where the closed forms of chapter 0 hold at the lattice Lamb–Dicke parameter, and determines the detuning, the two-photon detuning and the two powers that minimize the mean axial occupation ⟨n⟩ after 10 ms.

![The three levels of the model at the optimum](images/fig1_scheme.png)

*Figure 1.1. The optimum of Table 1.1 on a common frequency axis. (a) The control (a2) and the probe (b2) are detuned by Δ/2π = <!--v:Delta-->244.1<!--/v--> MHz above the excited sublevel at which the two excitation paths interfere (vermilion), and the shaded ground sublevels form the dark state. Each tone has its own color, the same in every chapter, and the breaks of the frequency axis are visual cuts labeled with the intervals they remove. The table lists for each transition its dipole factor, its Rabi frequency, its detuning with its Stark and Zeeman shifts, both zero in this chapter, and its saturation parameter s. Arrow widths are proportional to the Rabi frequencies, so the probe arrow is <!--v:probe_width-->1.4<!--/v--> percent as wide as the control arrow. (b–d) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With the four settings free and optimized with the master equation, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.615<!--/v--> to <!--v:n10-->1.04 × 10⁻⁴<!--/v--> in 10 ms, when the axial ground level holds a fraction <!--v:P0-->0.9999<!--/v--> of the atoms, and to <!--v:nss-->8.42 × 10⁻⁵<!--/v--> in the stationary state (Table 1.1, Fig. 1.4a). The closed forms place the narrow resonance where the master equation places it (at δ = 0 the best placement is p = <!--v:p0-->1.0003<!--/v-->), but at the lattice Lamb–Dicke parameter they overestimate the cooling rate and underestimate the stationary occupation. The axial motion is taken here as a harmonic oscillator; chapter 2 shows that the anharmonicity of the lattice site raises ⟨n⟩ after 10 ms substantially, both at these settings and at the settings re-optimized for the site.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 1.615 |
| detuning of the control Δ/2π | 244.1 MHz |
| two-photon detuning δ/2π | +30.8 kHz |
| control: Ω_c/2π, power | 18.02 MHz, 0.68 µW |
| probe: Ω_p/2π, power | 0.245 MHz, 0.37 nW |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0136, 1.1025 |
| ⟨n⟩ after 10 ms | 1.04 × 10⁻⁴ |
| stationary ⟨n⟩ | 8.42 × 10⁻⁵ |
<!-- end optimum -->

*Table 1.1. The optimum of the three-level model. The powers are those of a guided LP01 beam that produces the stated Rabi frequency on the fiber axis (Appendix B); the probe ratio r and the placement p are defined in section 0.7.*

## 1.1 Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| trap wavelength | 1064 nm | the lattice depth, the axial frequency and the Lamb–Dicke parameter |
| trap beams | two counter-propagating beams of 500 mW each, with the same linear polarization | a standing wave with an antinode intensity of four times the peak intensity of one beam |
| trap beams, stronger | two counter-propagating beams of 1 W each, with the same linear polarization | enters in chapter 16 |
| trap mode | LP01, 1/e² intensity radius 19 µm | the intensity on the fiber axis |
| lattice depth U/h on the axis | 11.19 MHz (536.9 µK) | derived |
| axial trap frequency ω_z/2π | 301.24 kHz | derived from the curvature of the site at its bottom |
| Lamb–Dicke parameter η of one 795 nm photon | 0.110 | derived |
| axial motion | harmonic oscillator of frequency ω_z, the curvature of the site | 37 levels below the depth kept; a recoil above them is loss |
| axial motion, lattice site | bound states of the site U sin²(k_t z) of the standing wave | enters in chapter 2 |
| axial motion, lattice site, truncated | the lowest 20 bound states of the site where the atom is, or all of them where the site holds fewer | enters in chapter 9 |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩; probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system; their detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| 795 nm mode, revised | LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of 19 µm | enters in chapter 13 |
| start: internal state, radial/axial temperature | all atoms in \|1,−1⟩, every other sublevel empty; default 200/30 µK (⟨n⟩ = 1.615); colder 100/15 µK (⟨n⟩ = 0.617); hotter 400/60 µK (⟨n⟩ = 3.670) | the internal state is that of a complete optical pumping, which chapter 12 adds to the model; the axial temperature sets the thermal distribution over the harmonic levels; the radial temperature acts from chapter 8 |
| start: internal state, radial/axial temperature, in the lattice site | all atoms in \|1,−1⟩, every other sublevel empty; default 200/30 µK (⟨n⟩ = 1.680); colder 100/15 µK (⟨n⟩ = 0.632); hotter 400/60 µK (⟨n⟩ = 3.969) | enters in chapter 2 |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| excited hyperfine interval | 816.66 MHz | enters in chapter 3 |
| repumping tones | F = 1 repumper σ⁻ along +z; F = 2 repumper σ⁺ along −z | enters in chapter 3 |
| optical setup | one laser; a fiber electro-optic modulator, up to 10 GHz; an acousto-optic modulator passed twice by the backward beam; a quarter-wave plate before the retro-reflecting mirror | enters in chapter 4 |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic shift f_A of either sign, back-reflection R ≤ 0.5 | enters in chapter 4 |
| magnetic field | 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field | enters in chapter 5 |
| magnetic field, optimized | along the fiber axis | enters in chapter 6 |
| trap polarization | linear, transverse to the axis | enters in chapter 5 |
| position of the atoms | on the fiber axis, at the bottom of a lattice site | all atoms share the same dynamics |
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | enters in chapter 8 |
| radial motion | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 9 |
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 10 |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 1.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 1.2 Model

The clock states |g₁⟩ = |F = 1, m_F = −1⟩ and |g₂⟩ = |F = 2, m_F = +1⟩ of 5S₁/₂, together with |e⟩ = |F′ = 2, m_F′ = 0⟩ of 5P₁/₂, form the Λ system of Fig. 1.1. The control drives |g₂⟩ → |e⟩ with σ⁻ polarization and propagates along +z; the probe drives |g₁⟩ → |e⟩ with σ⁺ polarization and propagates along −z. The model is that of chapter 0, Eqs. (0.1) and (0.2), with three specifications for this atom and this lattice:

* The levels carry no Zeeman or Stark shifts, which enter in chapter 5; the lattice enters here only through the axial oscillator.
* The state |e⟩ decays into |g₁⟩ and |g₂⟩ in the ratio b₁ : b₂ = 1 : 3 of the squared dipole matrix elements of the two legs, and the emitted photon follows the σ dipole pattern about the fiber axis, 𝒩(u) = 3(1 + u²)/8 (Appendix A).
* The axial motion is the harmonic oscillator of frequency ω_z, set by the curvature at the bottom of the site. It retains the N = <!--v:N_kept-->37<!--/v--> levels below the lattice depth, and a recoil into higher levels counts as loss; the recoil operator is not expanded in η (Appendix C). In the site itself the level spacing decreases by about one lattice-photon recoil energy, E_r/h = <!--v:recoil-->2.03<!--/v--> kHz, per quantum, which chapter 2 includes.

## 1.3 Closed-form validity

The closed forms of chapter 0 hold to second order in η and for a weak excitation of the narrow resonance, Eq. (0.22). Fig. 1.2 compares them with the master equation at the lattice Lamb–Dicke parameter, η = <!--v:eta-->0.110<!--/v-->, and at a tenth of it.

![Closed forms against the master equation](images/fig2_benchmark.png)

*Figure 1.2. The closed forms agree with the master equation only when both η and the probe are small. Closed forms (dashed) and master equation at η = <!--v:eta-->0.110<!--/v--> (circles) and at η/10 (triangles), at p = 1 and δ = 0: (a) stationary ⟨n⟩ and (b) relaxation rate W at η/10, the slowest decay rate of the populations, against r at Δ/2π = <!--v:bench_Delta-->200<!--/v--> MHz; (c) stationary ⟨n⟩ against Δ at r = <!--v:weak_ratio-->0.003<!--/v-->.*

With η reduced tenfold, the master equation reproduces the closed forms: the stationary ⟨n⟩ agrees within <!--v:bench_nss-->2.1<!--/v--> percent, for r ≤ 0.017 at Δ/2π = 200 MHz and for Δ/2π from 25 MHz to 1.6 GHz at r = 0.003, and W agrees with Eq. (0.15) within <!--v:bench_W-->0.6<!--/v--> percent up to r = 0.03, with the next decay rates at 2W and 3W, as the rate equation (0.17) predicts. At larger r the rate falls below Eq. (0.15), to <!--v:W_sat-->0.57<!--/v--> of it at r = 0.3, where ⟨n⟩A₋ approaches b₁γ₊ and the probe saturates the narrow resonance, Eq. (0.22).

At η = <!--v:eta-->0.110<!--/v--> the stationary ⟨n⟩ exceeds the closed form by <!--v:excess_real-->21<!--/v--> percent already at r = <!--v:r_min-->0.003<!--/v-->, a correction of higher order in η, and it grows approximately as r². The relaxation is then no longer a single exponential. Beyond the Lamb–Dicke regime the sideband coupling of a level grows more slowly than n, so the higher levels cool more slowly than Eq. (0.15) predicts, and the slowest decay rate of the master equation falls as levels are added: at r = <!--v:slow_ratio-->0.0169<!--/v-->, it is <!--v:slow_first-->1854<!--/v--> s⁻¹ with N = <!--v:slow_N_first-->12<!--/v--> levels and <!--v:slow_last-->1064<!--/v--> s⁻¹ with N = <!--v:slow_N_last-->26<!--/v-->, against <!--v:slow_closed-->3618<!--/v--> s⁻¹ from Eq. (0.15) ([validation](VALIDATION.md)). At this η the closed forms are therefore compared with the master equation through ⟨n⟩(t) itself (Fig. 1.4a).

## 1.4 Optimum

The settings are optimized with the master equation. The placement p is optimized at every point (Δ, r) of Fig. 1.3 at δ = 0, and the best point is then refined in all four settings simultaneously.

![Optimization maps](images/fig3_map.png)

*Figure 1.3. ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio, each at its best placement and at δ = 0; white lines are contours. The optimum after 10 ms (star) lies at finite settings, whereas the stationary ⟨n⟩ decreases monotonically toward a weak probe and a large detuning.*

The stationary ⟨n⟩ has no minimum at finite settings (Fig. 1.3b): it falls as the probe weakens and Δ grows, yet it exceeds (Γ/4Δ)² by a factor that grows with Δ, from <!--v:excess_low-->1.19<!--/v--> at Δ/2π = 25 MHz to <!--v:excess_high-->3.37<!--/v--> at 1.6 GHz for r = 0.003 (Fig. 1.2c). At the same time the cooling slows, because the narrow width decreases as Δ⁻¹, Eq. (0.21), and a weak probe drives the red sideband slowly. The optimum after 10 ms therefore lies where the cooling is just complete within that time (Fig. 1.4a), and its stationary ⟨n⟩ stays above the limit (Γ/4Δ)² = <!--v:floor-->3.47 × 10⁻⁵<!--/v-->. A nonzero two-photon detuning lowers ⟨n⟩ after 10 ms by <!--v:gain-->8<!--/v--> percent: Ω² lies <!--v:excess-->10<!--/v--> percent above the cooling condition, Eq. (0.19), while the narrow resonance, at δ₊/2π = <!--v:shift-->332.08<!--/v--> kHz and with δ/2π = <!--v:delta-->+30.77<!--/v--> kHz, remains on the red sideband of the carrier, δ₊ − δ = ω_z. The heating, which samples the spectrum at δ − ω_z, then lies closer to its zero at the two-photon resonance: at these powers the blue-sideband excitation is <!--v:heat_ratio-->0.89<!--/v--> of its value at δ = 0, while the carrier, now δ away from the zero, is excited at only <!--v:carrier-->1 × 10⁻⁶<!--/v--> S₀. Its width, γ₊/2π = <!--v:width-->7.80<!--/v--> kHz, sets the tolerances (Fig. 1.4b, c): a common change of both powers by 1.6 percent raises ⟨n⟩ after 10 ms by a factor of <!--v:power_rise-->13<!--/v-->, and a change of δ by 2.4 kHz raises it by <!--v:delta_rise-->41<!--/v--> percent.

![Cooling at the optimum and its tolerances](images/fig4_optimum.png)

*Figure 1.4. (a) ⟨n⟩ against time at the optimum, at the best settings with δ = 0 (Δ/2π = <!--v:Delta0-->226.3<!--/v--> MHz, r = <!--v:ratio0-->0.0150<!--/v-->, ⟨n⟩ = <!--v:n10_0-->1.14 × 10⁻⁴<!--/v--> after 10 ms), and from the closed-form rate equation at those settings, which relaxes at W = <!--v:W_closed-->3.2 × 10³<!--/v--> s⁻¹ toward <!--v:nss_closed-->4.0 × 10⁻⁵<!--/v-->, whereas the master equation reaches <!--v:nss0-->9.2 × 10⁻⁵<!--/v--> in the stationary state. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of both powers and against δ, around the optimum.*

## 1.5 Initial temperature

The optimum depends on the initial axial distribution: a hotter cloud has more motional quanta to remove in the same time, and a colder one leaves more of the 10 ms to approach the stationary state. Table 1.3 compares the optima for the three starts of Table 1.2, each found by the same map and refinement, and Fig. 1.5 shows the cooling from each start at its own optimum.

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.617 | 1.615 | 3.670 |
| Δ/2π (MHz) | 401.4 | 244.1 | 155.6 |
| δ/2π (kHz) | +28.6 | +30.8 | +29.6 |
| Ω_c/2π (MHz) | 23.02 | 18.02 | 14.37 |
| probe ratio r | 0.0095 | 0.0136 | 0.0212 |
| narrow width γ₊/2π (kHz) | 4.72 | 7.80 | 12.19 |
| ⟨n⟩ after 10 ms | 4.35 × 10⁻⁵ | 1.04 × 10⁻⁴ | 2.43 × 10⁻⁴ |
| stationary ⟨n⟩ | 3.56 × 10⁻⁵ | 8.42 × 10⁻⁵ | 2.05 × 10⁻⁴ |
| fraction lost in 10 ms | < 10⁻⁹ | 1.2 × 10⁻⁷ | 7.2 × 10⁻⁵ |
<!-- end starts -->

*Table 1.3. The optimum for each starting temperature, radial/axial. The radial temperature acts from chapter 8.*

From the colder start (⟨n⟩ = <!--v:nstart_colder-->0.617<!--/v-->) the optimum reaches <!--v:n10_colder-->4.35 × 10⁻⁵<!--/v--> after 10 ms, and from the hotter start (⟨n⟩ = <!--v:nstart_hotter-->3.670<!--/v-->) it reaches <!--v:n10_hotter-->2.43 × 10⁻⁴<!--/v-->. At the settings optimized for the default start, the same two clouds would reach <!--v:at_default_colder-->8.43 × 10⁻⁵<!--/v--> and <!--v:at_default_hotter-->1.93 × 10⁻³<!--/v-->. The optimum follows the start. For the hotter start it moves to Δ/2π = <!--v:Delta_hotter-->155.6<!--/v--> MHz and r = <!--v:ratio_hotter-->0.0212<!--/v-->, which widen the narrow resonance and raise the cooling rate at the cost of a higher stationary occupation. Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_hotter-->8<!--/v--> compared with the default-start settings. For the colder start it moves to Δ/2π = <!--v:Delta_colder-->401.4<!--/v--> MHz and r = <!--v:ratio_colder-->0.0095<!--/v-->, which lower the stationary occupation. From the hotter start the result depends on the levels near the depth: removing four of the <!--v:N_kept-->37<!--/v--> levels lowers ⟨n⟩ after 10 ms by <!--v:hot_trunc-->9<!--/v--> percent ([validation](VALIDATION.md)). The harmonic model does not describe these levels, and chapter 2 replaces them with the bound states of the site.

![Cooling dynamics from the three starts](images/fig5_dynamics.png)

*Figure 1.5. (a) ⟨n⟩ against time from the three starts, each at its own optimum. (b) The populations P_n of the axial levels from the default start at its optimum, at 0, 0.3, 1, 3 and 10 ms: the low levels empty within a few milliseconds, while the levels above n ≈ 5, for which the Lamb–Dicke expansion fails, cool slowly and leave a long tail. The small rise at the highest kept level, at populations below 10⁻⁷, results from truncating the motion at that level, and the [validation](VALIDATION.md) bounds its weight.*

## 1.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig6_fano.png)

*Figure 1.6. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −30.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 8.1 × 10⁻¹².

The narrow peak lies at ν/2π = +301.2 kHz, +0.0 kHz from the red sideband at +301.2 kHz. It is 1.00 S₀ high and γ/2π = 7.8 kHz wide (full width at half maximum), 1.4 × 10⁻³ Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 1.00 S₀ at the red sideband, 2.8 × 10⁻⁵ S₀ at the blue sideband, a ratio of 35785, and 1.4 × 10⁻⁶ S₀ at the carrier (e).
<!-- end fano -->

## 1.7 Discussion

The optimum is narrow in the powers (section 1.4), because the narrow resonance must stay on the red sideband within its width. For the same reason it holds only near the fiber axis: off the axis, the light shift of the narrow state follows the intensity of the 795 nm light, while the trap frequency follows the square root of the lattice intensity. The resonance then moves off the red sideband by more than half its width beyond a distance r_⊥ = <!--v:r_tol-->2.3<!--/v--> µm from the axis. A cloud at 200 µK has a radial spread of <!--v:sigma_r-->6.6<!--/v--> µm, and only <!--v:inside-->6<!--/v--> percent of its atoms lie within that distance. Chapters 8 to 12 address the radial distribution of the atoms.

The model is a closed Λ system with a harmonic axial motion. Chapter 2 replaces the harmonic oscillator with the bound states of the lattice site, and chapter 3 replaces the Λ system with the sixteen sublevels of the D1 line and two repumping tones. Chapter 4 derives the four tones from one laser through a fiber electro-optic modulator and a double-passed acousto-optic modulator, which tie their frequencies and powers together.

The [appendix](APPENDIX.md) details the specifications of the model, and the [validation](VALIDATION.md) verifies each number.

## Reproduction

```bash
cd 01_three_level
python run.py      # results/*.json for the three starts; about 80 minutes on eight cores, below 0.6 GB per process
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
