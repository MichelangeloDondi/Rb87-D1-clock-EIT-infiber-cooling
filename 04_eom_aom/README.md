# 4. Single-laser tone generation

In the apparatus, a single laser supplies the four tones of chapter 3. A fiber electro-optic modulator adds a sideband at the frequency f_EOM to the forward beam. The beam then returns through the fiber after a double pass through an acousto-optic modulator, which shifts its frequency by f_A, and a reflection that returns the fraction R of its power to the atoms. The carrier and the upper sideband of the forward beam are the control and the F = 1 repumper; those of the backward beam are the F = 2 repumper and the probe (Appendix A and B). This ties the four tones together: the eight independent settings of chapter 3 reduce to six, namely the detuning, the two powers and the two-photon detuning of the Λ system, the acousto-optic shift f_A, and the back-reflection R, which the setup limits to 0 < R ≤ 0.5. The modulation frequency and index follow from these settings (Appendix C).

![The D1 manifold with the four tones of one laser at the optimum](images/fig1_scheme.png)

*Figure 4.1. The optimum of Table 4.1. (a) Each tone has its own color, the same in every chapter, and the line style distinguishes the forward beam (solid) from the backward beam (dashed); the breaks of the frequency axis are visual cuts labeled with the intervals they remove. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum; an excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. The table lists every transition with its dipole factor, Rabi frequency, detuning and saturation parameter s, those beyond the drawn range included. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With one laser, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.680<!--/v--> to <!--v:n10-->3.26 × 10⁻²<!--/v--> in 10 ms, <!--v:factor-->20<!--/v--> times the value of chapter 3, and the axial ground level then holds a fraction <!--v:P0-->0.9778<!--/v--> of the atoms. The configuration of chapter 3, realized with one laser, gives <!--v:n10_previous_config-->1.55 × 10⁻¹<!--/v-->, and re-optimizing lowers it by a factor of <!--v:gain-->4.8<!--/v-->. The optimum takes the largest back-reflection, R = <!--v:R-->0.5<!--/v-->, and a small modulation index, β = <!--v:beta-->0.550<!--/v-->. There the F = 1 repumper, which the comb ties to the probe, is as weak as the comb allows, and <!--v:inside-->0.96<!--/v--> of the atoms remain in the clock pair. The backward beam is shifted by f_A = <!--v:aom-->−925.0<!--/v--> MHz, and the modulator runs at f_EOM = <!--v:eom-->7759.7<!--/v--> MHz.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 28.5 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +15.7 kHz, +6.8 kHz |
| control: Ω_c/2π | 6.02 MHz |
| probe: Ω_p/2π | 0.702 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.1167, 1.0582 |
| magnetic field along the fiber axis B | none |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −925.0 MHz, 462.5 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound |
| electro-optic modulator: f_EOM, index β | 7759.7 MHz, 0.5497 |
| forward power at the atoms | 0.088 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1770.2 MHz, −79.8 MHz |
| ⟨n⟩ after 10 ms | 3.26 × 10⁻² |
| population of the axial ground level after 10 ms | 0.9778 |
| stationary ⟨n⟩ | 3.14 × 10⁻² |
<!-- end optimum -->

*Table 4.1. The optimum with the four tones of one laser, and the settings of the apparatus that realize it.*

## 4.1 Parameters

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
| optical setup | one laser; a fiber electro-optic modulator, up to 10 GHz; an acousto-optic modulator passed twice by the backward beam; a quarter-wave plate before the retro-reflecting mirror | the frequencies, powers and polarizations of the four tones |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic shift f_A of either sign, back-reflection R ≤ 0.5 | optimized with the detuning and the forward power |
| magnetic field | 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field | enters in chapter 5 |
| magnetic field, optimized | along the fiber axis | enters in chapter 6 |
| trap polarization | linear, transverse to the axis | enters in chapter 5 |
| position of the atoms | on the fiber axis, at the bottom of a lattice site | all atoms share the same dynamics |
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | enters in chapter 8 |
| radial motion | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 9 |
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 10 |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 4.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 4.2 Modulator sidebands as tones

Given the probe and the control, the acousto-optic shift places both repumpers: the F = 2 repumper at the control frequency plus f_A, and the F = 1 repumper at the probe frequency minus f_A. Their powers follow from R: the F = 2 repumper carries R times the control power, and the F = 1 repumper carries the probe power divided by R. The two repumpers cannot both lie on their transitions to F′ = 1 (Appendix C). The optimum places the F = 2 repumper <!--v:rep2-->−79.8<!--/v--> MHz from |2,−1⟩ → |1′,0⟩, and the F = 1 repumper then lies <!--v:rep1-->+1770.2<!--/v--> MHz from |1,+1⟩ → |1′,0⟩, about 1 GHz above the transitions from F = 1 to F′ = 2. The back-reflection trades the F = 1 repumper power, which falls as 1/R, against the F = 2 repumper power, which grows as R. The optimum takes R at its bound, where the F = 1 repumper is weakest, Ω₀/2π = <!--v:rabi_rep1-->3.4<!--/v--> MHz. The forward power at the atoms is <!--v:forward-->0.088<!--/v--> µW. At the modulation index of the optimum the lower first-order sideband carries <!--v:lower-->7.0<!--/v--> percent of the forward power, as much as the upper one, and each second-order sideband <!--v:second-->0.14<!--/v--> percent. This chapter omits them. Adding them as further tones changes ⟨n⟩ after 10 ms by <!--v:sidebands_change-->+0.02<!--/v--> percent ([validation](VALIDATION.md)), and chapter 15 includes them.

## 4.3 Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −2.66 | +10.72 | 1.4 × 10¹ | 4.6 × 10² |
| probe | +0.15 | +0.04 | 6.2 × 10⁰ | 1.9 × 10⁻¹ |
| F = 1 repumper | +1.55 | +0.18 | 5.9 × 10¹ | 8.0 × 10⁻¹ |
| F = 2 repumper | −0.41 | −3.37 | 2.1 × 10⁰ | 1.4 × 10² |
<!-- end processes -->

*Table 4.3. The light shift and the rate at which each tone empties each clock state, at the optimum.*

The clock states are shifted by <!--v:shift_g1-->−1.4<!--/v--> kHz and <!--v:shift_g2-->+7.6<!--/v--> kHz. The dark state scatters photons at <!--v:rate_g1-->8.1 × 10¹<!--/v--> s⁻¹, <!--v:out_ratio-->1.51<!--/v--> times the rate of chapter 3, mostly from the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->5.9 × 10¹<!--/v--> s⁻¹), on |1,−1⟩ → |2′,−2⟩.

## 4.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 4.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A and R held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz and r = <!--v:ratio-->0.1167<!--/v-->, against Δ/2π = <!--v:Delta_prev-->80.8<!--/v--> MHz and r = <!--v:ratio_prev-->0.0527<!--/v--> in chapter 3. After 10 ms a fraction <!--v:outside-->0.04<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.02<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->9.8 × 10⁻³<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.4<!--/v--> percent, against <!--v:power_tol_prev-->8.7<!--/v--> percent in chapter 3, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 4.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 4.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 3 in its own model and, realized with one laser, in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 4.5 Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 32.0 | 28.5 | 26.0 |
| δ_eff/2π (kHz) | +5.8 | +6.8 | +6.8 |
| Ω_c/2π (MHz) | 6.34 | 6.02 | 5.74 |
| probe ratio r | 0.0878 | 0.1167 | 0.1423 |
| narrow width γ₊/2π (kHz) | 55.28 | 62.85 | 68.87 |
| f_A (MHz), R | −950.0, 0.5000 | −925.0, 0.5000 | −907.8, 0.5000 |
| ⟨n⟩ after 10 ms | 2.96 × 10⁻² | 3.26 × 10⁻² | 3.55 × 10⁻² |
| stationary ⟨n⟩ | 2.87 × 10⁻² | 3.14 × 10⁻² | 3.42 × 10⁻² |
| fraction lost in 10 ms | 8.8 × 10⁻⁸ | 8.5 × 10⁻⁶ | 6.3 × 10⁻⁴ |
<!-- end starts -->

*Table 4.4. The optimum for each starting temperature, radial/axial.*

At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->55.28<!--/v--> kHz wide for the colder cloud and <!--v:width_hotter-->68.87<!--/v--> kHz for the hotter one, against <!--v:width-->62.85<!--/v--> kHz for the default one. After 10 ms the colder start reaches ⟨n⟩ = <!--v:n10_colder-->2.96 × 10⁻²<!--/v--> and the hotter start <!--v:n10_hotter-->3.55 × 10⁻²<!--/v-->. At the settings of the default optimum the two clouds would reach <!--v:at_default_colder-->3.15 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->4.50 × 10⁻²<!--/v-->, so re-optimizing for the start lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->1.06<!--/v--> for the colder cloud and <!--v:gain_hotter-->1.27<!--/v--> for the hotter one.

![Cooling dynamics from the three starts](images/fig4_dynamics.png)

*Figure 4.4. (a) ⟨n⟩ against time from the three starts, each at its own optimum. (b) The populations P_n of the axial levels from the default start at its optimum, at 0, 0.3, 1, 3 and 10 ms. The small rise at the highest kept level results from truncating the motion at that level, whose weight the [validation](VALIDATION.md) bounds.*

## 4.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 4.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −6.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.5 × 10⁻⁵.

The narrow peak lies at ν/2π = +307.4 kHz, +8.2 kHz from the red sideband at +299.2 kHz. It is 1.00 S₀ high and γ/2π = 61.5 kHz wide (full width at half maximum), 0.011 Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.93 S₀ at the red sideband, 2.4 × 10⁻³ S₀ at the blue sideband, a ratio of 394, and 2.1 × 10⁻⁵ S₀ at the carrier (e).
<!-- end fano -->

## 4.7 Discussion

Deriving the four tones from one laser raises ⟨n⟩ after 10 ms by a factor of <!--v:factor-->20<!--/v-->. The comb fixes the repumpers once the probe, the control, f_A and R are chosen. The F = 2 repumper takes R times the control power, and the F = 1 repumper, at the probe frequency shifted by −f_A, lies about 1 GHz above the transitions from F = 1 to F′ = 2 whenever the F = 2 repumper lies near its own (Appendix C). The weak repumpers of chapter 3, each on its transition, are therefore out of reach, and atoms that leave the clock pair return to it more slowly.

⟨n⟩ after 10 ms has two basins in the settings of the comb (Appendix D). With a small back-reflection, the probe takes its power from the upper sideband of a strong forward beam at a large modulation index, and the F = 1 repumper is strong. The best optimum of this basin, which the searches begun at the optimum of chapter 3 reach, gives <!--v:other_basin-->9.19 × 10⁻²<!--/v--> after 10 ms. At the largest back-reflection the F = 1 repumper is weak and the modulation index small, and the optimum moves to a small detuning, Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz, where the narrow resonance is <!--v:width-->62.85<!--/v--> kHz wide. Its stationary ⟨n⟩, <!--v:nss-->3.14 × 10⁻²<!--/v-->, lies <!--v:above_floor-->12<!--/v--> times above the limit (Γ/4Δ)² = <!--v:floor-->2.5 × 10⁻³<!--/v--> of the narrow resonance, because the scattering from the dark state and the slower repumping heat the motion.

The [appendix](APPENDIX.md) gives the derivations, and the [validation](VALIDATION.md) verifies each number.

## Reproduction

```bash
cd 04_eom_aom
python run.py      # results/*.json for the three starts; about six hours on five to eight cores, below 0.2 GB per process; needs the results of chapter 3
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
