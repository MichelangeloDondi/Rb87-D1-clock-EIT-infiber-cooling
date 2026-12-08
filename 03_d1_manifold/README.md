# 3. D1 manifold

Chapters 1 and 2 treat a closed Λ system. In the real atom, |2′,0⟩ decays to three further sublevels of 5S₁/₂, so two thirds of its decays leave the clock pair. The control and the probe drive every transition their polarizations allow, to both excited hyperfine levels, and atoms that leave the clock pair must be returned to it. This chapter replaces the Λ system with the sixteen sublevels of the D1 line, still without the magnetic field and the lattice Stark shifts, and adds two repumping tones. The dark resonance through |2′,0⟩ stays coherent; the other couplings are eliminated into light shifts and optical pumping (Appendix C), and the other interference paths are deferred to chapters 6 and 7. The axial motion is that of the lattice site of chapter 2. The four tones, the control, the probe, an F = 1 repumper and an F = 2 repumper, are set independently.

![The D1 manifold with the four tones at the optimum](images/fig1_scheme.png)

*Figure 3.1. The optimum of Table 3.1. (a) The control and the probe drive the clock Λ system through |2′,0⟩ (vermilion), whose dark state is the superposition of the shaded clock states, and every other transition allowed by their polarizations; the repumpers lie near the transitions to F′ = 1. The open circles mark the two-photon resonances of the probe and the control: on the clock Λ system through |2′,0⟩ and on the second Λ system through |2′,+1⟩, which this chapter treats incoherently. Each tone has its own color, the same in every chapter, and the breaks of the frequency axis are visual cuts labeled with the intervals they remove. The gray figures next to the sublevels are their populations after 10 ms at the optimum; an excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. The table lists every transition with its dipole factor, Rabi frequency, detuning and saturation parameter s, those beyond the drawn range included. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With the four tones optimized, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.680<!--/v--> to <!--v:n10-->1.67 × 10⁻³<!--/v--> in 10 ms, <!--v:factor-->2.0<!--/v--> times the value of chapter 2, and the axial ground level then holds a fraction <!--v:P0-->0.9987<!--/v--> of the atoms. The optimum of chapter 2, completed by the starting repumpers of Appendix E, gives <!--v:n10_previous_config-->3.56 × 10⁻³<!--/v--> in this model. Most of the factor of <!--v:gain-->2.1<!--/v--> that re-optimizing gains comes from the repumpers: the settings of chapter 2 with the optimum repumpers already give <!--v:prev_reps-->2.02 × 10⁻³<!--/v-->. The main cost of the manifold is the off-resonant scattering of the dark state: the <!--v:dominant-->control<!--/v--> scatters photons from |1,−1⟩ at <!--v:rate_dominant-->4.1 × 10¹<!--/v--> s⁻¹, out of <!--v:rate_g1-->5.4 × 10¹<!--/v--> s⁻¹ in total, and these photons heat the motion. The interference through |1′,0⟩, which chapter 7 adds, would raise ⟨n⟩ after 10 ms by <!--v:f1_change-->+19<!--/v--> percent ([validation](VALIDATION.md)).

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 80.8 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +58.4 kHz, +21.8 kHz |
| control: Ω_c/2π, power | 10.19 MHz, 0.22 µW |
| probe: Ω_p/2π, power | 0.537 MHz, 1.80 nW |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0527, 1.0645 |
| F = 1 repumper: detuning from \|1,+1⟩ → \|1′,0⟩, Ω/2π, power | +0.00 MHz, 0.340 MHz, 0.72 nW |
| F = 2 repumper: detuning from \|2,−1⟩ → \|1′,0⟩, Ω/2π, power | +10.00 MHz, 0.708 MHz, 1.05 nW |
| magnetic field along the fiber axis B | none |
| ⟨n⟩ after 10 ms | 1.67 × 10⁻³ |
| population of the axial ground level after 10 ms | 0.9987 |
| stationary ⟨n⟩ | 1.56 × 10⁻³ |
<!-- end optimum -->

*Table 3.1. The optimum with the sixteen sublevels and four independent tones. The powers are those of guided LP01 beams with the stated Rabi frequencies on the axis.*

## 3.1 Parameters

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
| axial motion, lattice site | bound states of the site U sin²(k_t z) of the standing wave | 46 levels kept; a recoil above them is loss |
| axial motion, lattice site, truncated | the lowest 20 bound states of the site where the atom is, or all of them where the site holds fewer | enters in chapter 9 |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩; probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system; their detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| 795 nm mode, revised | LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of 19 µm | enters in chapter 13 |
| start: internal state, radial/axial temperature, in the lattice site | all atoms in \|1,−1⟩, every other sublevel empty; default 200/30 µK (⟨n⟩ = 1.680); colder 100/15 µK (⟨n⟩ = 0.632); hotter 400/60 µK (⟨n⟩ = 3.969) | the internal state is that of a complete optical pumping, which chapter 12 adds to the model; the axial temperature sets the thermal distribution over the bound levels of the site; the radial temperature acts from chapter 8 |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| excited hyperfine interval | 816.66 MHz | the sixteen sublevels of the D1 line |
| repumping tones | F = 1 repumper σ⁻ along +z; F = 2 repumper σ⁺ along −z | return the atom to the clock pair; their detunings and powers are settings |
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

*Table 3.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 3.2 Model

The control (σ⁻, along +z) and the probe (σ⁺, along −z) of chapters 1 and 2 drive every transition of the D1 line that their polarizations allow, each at its own detuning. The control, for instance, drives |2,+1⟩ → |1′,0⟩ 817 MHz further from resonance than |2,+1⟩ → |2′,0⟩, and drives the transitions from the F = 1 ground sublevels 5.9 to 6.8 GHz below resonance. The F = 1 repumper (σ⁻, along +z) and the F = 2 repumper (σ⁺, along −z) are referenced to |1,+1⟩ → |1′,0⟩ and |2,−1⟩ → |1′,0⟩. On the transitions to F′ = 1 neither repumper excites a clock state: a σ⁻ tone cannot drive |1,−1⟩ to m′ = −2 within F′ = 1, nor a σ⁺ tone |2,+1⟩ to m′ = +2. Both drive the clock states through F′ = 2, about 817 MHz further from resonance (Table 3.3).

The dark resonance of the clock pair through |2′,0⟩ is treated as in chapters 1 and 2, coherently and with the recoil of every photon. Every other coupling is eliminated adiabatically: it shifts the ground sublevel and empties it at a rate set by its Rabi frequency and detuning, and the excited sublevel then decays to every ground sublevel with its branching ratio and emission pattern (Appendix C). The density matrix is kept block diagonal, with one block for the Λ system and one for each of the other six ground sublevels, each carrying its full motional density matrix (Appendix D). This requires every pair of tones other than the probe–control pair to stay away from two-photon resonance, and the model refuses settings at which such a pair comes within 5 MHz of it. The probe and the control are themselves two-photon resonant also through |1′,0⟩ and on a second Λ system, |1,0⟩–|2′,+1⟩–|2,+2⟩. This chapter treats these paths incoherently by construction, and chapters 6 and 7 add them.

## 3.3 Clock-state light shifts and scattering

The eliminated couplings shift the two clock states by different amounts, <!--v:shift_g1-->−7.8<!--/v--> kHz for |1,−1⟩ and <!--v:shift_g2-->+28.8<!--/v--> kHz for |2,+1⟩ at the optimum, which moves the two-photon resonance by <!--v:shift_ratio-->1.62<!--/v--> times the width of the narrow resonance, γ₊/2π = <!--v:width-->22.63<!--/v--> kHz. The settings are therefore expressed through the two-photon detuning between the light-shifted clock states, δ_eff/2π = <!--v:delta_eff-->+21.8<!--/v--> kHz, to which the narrow-resonance placement refers, δ₊ = ω_z + δ_eff + ε (Appendix E). The probe itself is detuned from the control by δ/2π = <!--v:delta-->+58.4<!--/v--> kHz. The same couplings empty the clock states and thereby destroy the dark state (Table 3.3).

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −7.68 | +28.90 | 4.1 × 10¹ | 1.2 × 10³ |
| probe | +0.08 | +0.02 | 3.2 × 10⁰ | 1.1 × 10⁻¹ |
| F = 1 repumper | −0.21 | +0.03 | 9.4 × 10⁰ | 1.5 × 10⁻¹ |
| F = 2 repumper | −0.01 | −0.10 | 5.8 × 10⁻² | 4.6 × 10⁰ |
<!-- end processes -->

*Table 3.3. The light shift and the rate at which each tone empties each clock state, through the couplings eliminated from the coherent block, at the optimum.*

## 3.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 3.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff and the repumpers held, so that the powers follow the detuning; white lines are contours.*

The optimum moves from Δ/2π = <!--v:Delta_prev-->104.1<!--/v--> MHz and r = <!--v:ratio_prev-->0.0447<!--/v--> in chapter 2 to Δ/2π = <!--v:Delta-->80.8<!--/v--> MHz and r = <!--v:ratio-->0.0527<!--/v-->, with the F = 1 repumper <!--v:rep1-->+0.0<!--/v--> MHz from its reference transition at Ω/2π = <!--v:rep1_rabi-->0.340<!--/v--> MHz, and the F = 2 repumper <!--v:rep2-->+10.0<!--/v--> MHz from its reference transition at Ω/2π = <!--v:rep2_rabi-->0.708<!--/v--> MHz. After 10 ms a fraction <!--v:outside-->2.3 × 10⁻³<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|2,−2⟩<!--/v--> (<!--v:outside_1_pop-->1.3 × 10⁻³<!--/v-->) and <!--v:outside_2-->|2,−1⟩<!--/v--> (<!--v:outside_2_pop-->5.1 × 10⁻⁴<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->8.7<!--/v--> percent, against <!--v:power_tol_prev-->10.7<!--/v--> percent in chapter 2, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 3.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 3.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 2 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 3.5 Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 92.8 | 80.8 | 64.9 |
| δ_eff/2π (kHz) | +2.8 | +21.8 | +27.8 |
| Ω_c/2π (MHz) | 10.59 | 10.19 | 9.22 |
| probe ratio r | 0.0414 | 0.0527 | 0.0731 |
| narrow width γ₊/2π (kHz) | 18.57 | 22.63 | 28.67 |
| F = 1 repumper: detuning, Ω/2π (MHz) | +0.0, 0.274 | +0.0, 0.340 | +0.0, 0.480 |
| F = 2 repumper: detuning, Ω/2π (MHz) | +10.0, 0.622 | +10.0, 0.708 | +10.0, 0.879 |
| ⟨n⟩ after 10 ms | 1.43 × 10⁻³ | 1.67 × 10⁻³ | 2.26 × 10⁻³ |
| stationary ⟨n⟩ | 1.43 × 10⁻³ | 1.56 × 10⁻³ | 2.13 × 10⁻³ |
| fraction lost in 10 ms | < 10⁻⁹ | 4.3 × 10⁻⁷ | 2.3 × 10⁻⁴ |
<!-- end starts -->

*Table 3.4. The optimum for each starting temperature, radial/axial. ⟨n⟩ after 10 ms depends only weakly on the two-photon detuning, which the search therefore determines only to about ten kilohertz.*

At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->18.57<!--/v--> kHz wide for the colder cloud and <!--v:width_hotter-->28.67<!--/v--> kHz for the hotter one, against <!--v:width-->22.63<!--/v--> kHz for the default one. After 10 ms the colder start reaches ⟨n⟩ = <!--v:n10_colder-->1.43 × 10⁻³<!--/v--> and the hotter start <!--v:n10_hotter-->2.26 × 10⁻³<!--/v-->. At the settings of the default optimum the two clouds would reach <!--v:at_default_colder-->1.56 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->1.30 × 10⁻²<!--/v-->, so re-optimizing for the start lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->1.09<!--/v--> for the colder cloud and <!--v:gain_hotter-->5.8<!--/v--> for the hotter one. Compared with chapter 2, the colder cloud loses the most: its ⟨n⟩ after 10 ms rises by a factor of <!--v:factor_colder-->6.3<!--/v--> and lies within <!--v:close_colder-->1<!--/v--> percent of its stationary value, so the scattering out of the dark state, not the starting temperature, sets the result. The hotter cloud loses a factor of <!--v:factor_hotter-->1.33<!--/v-->.

![Cooling dynamics from the three starts](images/fig4_dynamics.png)

*Figure 3.4. (a) ⟨n⟩ against time from the three starts, each at its own optimum. (b) The populations P_n of the axial levels from the default start at its optimum, at 0, 0.3, 1, 3 and 10 ms. The levels above the lowest few keep populations of order 10⁻⁷, the remainder of the thermal tail, and the small rise at the highest kept level results from truncating the motion at that level, whose weight the [validation](VALIDATION.md) bounds.*

## 3.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 3.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −21.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁵.

The narrow peak lies at ν/2π = +297.8 kHz, −1.4 kHz from the red sideband at +299.2 kHz. It is 0.99 S₀ high and γ/2π = 22.7 kHz wide (full width at half maximum), 3.9 × 10⁻³ Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.98 S₀ at the red sideband, 2.8 × 10⁻⁴ S₀ at the blue sideband, a ratio of 3546, and 1.9 × 10⁻⁵ S₀ at the carrier (e).
<!-- end fano -->

## 3.7 Discussion

The sixteen sublevels of the D1 line raise ⟨n⟩ after 10 ms by a factor of <!--v:factor-->2.0<!--/v--> for the default start, through two effects. In the Λ system of chapter 2 at the same detuning, Rabi frequencies and two-photon detuning δ_eff, the stationary ⟨n⟩ is <!--v:lambda_nss-->9.7 × 10⁻⁴<!--/v-->, already <!--v:lambda_above-->3.1<!--/v--> times the limit (Γ/4Δ)² = <!--v:floor-->3.2 × 10⁻⁴<!--/v--> at this smaller detuning. The manifold adds the off-resonant couplings of the control and the probe to the other transitions, which scatter photons from the dark state (Table 3.3), mostly the control on |1,−1⟩ → |2′,−2⟩, <!--v:dominant_D-->6.75<!--/v--> GHz below that transition. Half of these events return the atom to |1,−1⟩ with the recoil of two photons; the other half leave it in |2,−2⟩ or |2,−1⟩, from which the repumpers return it after further photons. This heating raises the stationary ⟨n⟩ by a further factor of <!--v:scatter_factor-->1.60<!--/v-->, to <!--v:nss-->1.56 × 10⁻³<!--/v-->, and after 10 ms ⟨n⟩ is within <!--v:close-->7<!--/v--> percent of it.

The repumpers carry most of the re-optimization gain, while their detunings matter little where the search left them, the F = 1 repumper on its reference transition and the F = 2 repumper <!--v:rep2-->+10.0<!--/v--> MHz from its own. In the last iterations of the search, no change of either detuning by <!--v:rep_step-->1.25<!--/v--> MHz lowered ⟨n⟩ after 10 ms by more than 10⁻⁴ of itself. The two repumpers then lie <!--v:secular-->10<!--/v--> MHz from their common two-photon resonance, where the model admits no less than 5 MHz.

Two approximations of this chapter are tested at the optimum ([validation](VALIDATION.md)): every pair of tones treated incoherently stays at least <!--v:secular-->10<!--/v--> MHz from two-photon resonance, and the interference through |1′,0⟩ changes ⟨n⟩ after 10 ms by <!--v:f1_change-->+19<!--/v--> percent. The second Λ system is not tested here; chapter 5 detunes it with the magnetic field, and chapter 6 adds its dark resonance.

Chapter 4 derives the four tones from one laser, which ties their frequencies and powers together.

The [appendix](APPENDIX.md) gives the derivations, and the [validation](VALIDATION.md) verifies each number.

## Reproduction

```bash
cd 03_d1_manifold
python run.py      # results/*.json for the three starts; about four hours on six cores, below 0.2 GB per process; needs the results of chapter 2
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
