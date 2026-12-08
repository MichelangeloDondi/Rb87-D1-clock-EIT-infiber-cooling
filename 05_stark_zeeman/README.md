# 5. Zeeman and Stark shifts

Chapters 1 to 4 take the sublevels without magnetic field and without lattice light. This chapter adds both. A field of B = <!--v:B-->3.229<!--/v--> G along the fiber axis is the field at which the clock-pair frequency |1,−1⟩ ↔ |2,+1⟩ in the lattice is stationary in B, so field noise does not shift it to first order. The lattice of depth U/h = <!--v:U-->11.19<!--/v--> MHz shifts the ground and excited sublevels by different amounts, and the two ground hyperfine levels by slightly different amounts. The hyperfine, Zeeman and Stark terms are diagonalized together, and every energy and dipole matrix element of the chapter 4 model is taken from the diagonalization (Appendix A). The four tones remain those of one laser, with the settings of chapter 4.

![The D1 manifold with the Zeeman and Stark shifts at the optimum](images/fig1_scheme.png)

*Figure 5.1. The optimum of Table 5.1, with the sublevels shifted by the field and the lattice light. (a) The scheme, with the settings of the modulators above it. The gray figures next to the sublevels are their populations after 10 ms at the optimum; an excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. The table lists every transition with its dipole factor, Rabi frequency, detuning and saturation parameter s, those beyond the drawn range included. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With the field and the lattice light, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.680<!--/v--> to <!--v:n10-->2.53 × 10⁻²<!--/v--> in 10 ms, <!--v:factor-->0.78<!--/v--> times the value of chapter 4, and the axial ground level then holds a fraction <!--v:P0-->0.9823<!--/v--> of the atoms. The optimum of chapter 4, with its detuning referred to the shifted transition, already gives <!--v:n10_previous_config-->2.65 × 10⁻²<!--/v--> in this model, <!--v:self_change-->0.81<!--/v--> times its value in chapter 4, and re-optimizing gains a further factor of <!--v:gain-->1.05<!--/v-->. The Zeeman and Stark shifts at the clock field thus lower ⟨n⟩ slightly and leave the chapter 4 optimum nearly in place. At the optimum the backward beam is shifted by f_A = <!--v:aom-->−900.0<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the modulator runs at f_EOM = <!--v:eom-->7734.7<!--/v--> MHz with the index β = <!--v:beta-->0.451<!--/v-->.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 23.7 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +14.7 kHz, +6.8 kHz |
| control: Ω_c/2π | 5.48 MHz |
| probe: Ω_p/2π | 0.520 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0948, 1.0482 |
| magnetic field along the fiber axis B | +3.229 G, held at the clock field |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −900.0 MHz, 450.0 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound |
| electro-optic modulator: f_EOM, index β | 7734.7 MHz, 0.4508 |
| forward power at the atoms | 0.070 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1735.8 MHz, −64.1 MHz |
| ⟨n⟩ after 10 ms | 2.53 × 10⁻² |
| population of the axial ground level after 10 ms | 0.9823 |
| stationary ⟨n⟩ | 2.45 × 10⁻² |
<!-- end optimum -->

*Table 5.1. The optimum with the Zeeman and Stark shifts, and the settings of the apparatus that realize it.*

## 5.1 Parameters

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
| magnetic field | 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field | the Zeeman shifts, diagonalized with the hyperfine and Stark terms |
| magnetic field, optimized | along the fiber axis | enters in chapter 6 |
| trap polarization | linear, transverse to the axis | no vector light shift; the Stark shift is diagonalized with the hyperfine and Zeeman terms |
| position of the atoms | on the fiber axis, at the bottom of a lattice site | all atoms share the same dynamics |
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | enters in chapter 8 |
| radial motion | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 9 |
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 10 |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 5.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 5.2 Shifted sublevels

The field splits the sublevels of each hyperfine level by about 0.7 MHz/G in the ground state and 0.23 MHz/G in F′ = 2. The lattice shifts the ground state down by U and the excited state up by |α(5P₁/₂)/α(5S₁/₂)|U (Appendix A). The detuning Δ is referred to the shifted transition |2,+1⟩ → |2′,0⟩, and the tables of Fig. 5.1 give each detuning with its Stark and Zeeman parts. At the clock field the two clock states shift by the same amount to first order, while the second Λ system of chapter 3, |1,0⟩ → |2′,1⟩ ← |2,+2⟩, is detuned from two-photon resonance by <!--v:second-->4.5<!--/v--> MHz, far outside the narrow resonance.

## 5.3 Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −2.21 | +9.01 | 1.2 × 10¹ | 3.9 × 10² |
| probe | +0.08 | +0.02 | 3.4 × 10⁰ | 1.0 × 10⁻¹ |
| F = 1 repumper | +0.87 | +0.10 | 3.4 × 10¹ | 4.4 × 10⁻¹ |
| F = 2 repumper | −0.35 | −2.86 | 1.7 × 10⁰ | 1.2 × 10² |
<!-- end processes -->

*Table 5.3. The light shift and the rate at which each tone empties each clock state, at the optimum.*

The clock states are shifted by <!--v:shift_g1-->−1.6<!--/v--> kHz and <!--v:shift_g2-->+6.3<!--/v--> kHz by the tones. The dark state scatters photons at <!--v:rate_g1-->5.1 × 10¹<!--/v--> s⁻¹, against <!--v:rate4-->8.1 × 10¹<!--/v--> s⁻¹ at the optimum of chapter 4, mostly from the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->3.4 × 10¹<!--/v--> s⁻¹).

## 5.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 5.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A and R held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->23.7<!--/v--> MHz and r = <!--v:ratio-->0.0948<!--/v-->, against Δ/2π = <!--v:Delta_prev-->28.5<!--/v--> MHz and r = <!--v:ratio_prev-->0.1167<!--/v--> in chapter 4. After 10 ms a fraction <!--v:outside-->0.02<!--/v--> of the atoms lies outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.01<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->5.4 × 10⁻³<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.5<!--/v--> percent, against <!--v:power_tol_prev-->0.4<!--/v--> percent in chapter 4, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 5.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 5.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 4 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 5.5 Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 25.1 | 23.7 | 22.0 |
| δ_eff/2π (kHz) | +5.8 | +6.8 | +6.8 |
| Ω_c/2π (MHz) | 5.62 | 5.48 | 5.27 |
| probe ratio r | 0.0719 | 0.0948 | 0.1147 |
| narrow width γ₊/2π (kHz) | 69.82 | 74.54 | 80.17 |
| f_A (MHz), R | −914.0, 0.5000 | −900.0, 0.5000 | −887.5, 0.5000 |
| ⟨n⟩ after 10 ms | 2.34 × 10⁻² | 2.53 × 10⁻² | 2.72 × 10⁻² |
| stationary ⟨n⟩ | 2.29 × 10⁻² | 2.45 × 10⁻² | 2.63 × 10⁻² |
| fraction lost in 10 ms | 1.3 × 10⁻⁷ | 9.1 × 10⁻⁶ | 6.5 × 10⁻⁴ |
<!-- end starts -->

*Table 5.4. The optimum for each starting temperature, radial/axial.*

At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->69.82<!--/v--> kHz wide for the colder cloud and <!--v:width_hotter-->80.17<!--/v--> kHz for the hotter one, against <!--v:width-->74.54<!--/v--> kHz for the default one. After 10 ms the colder start reaches ⟨n⟩ = <!--v:n10_colder-->2.34 × 10⁻²<!--/v--> and the hotter start <!--v:n10_hotter-->2.72 × 10⁻²<!--/v-->. At the settings of the default optimum the two clouds would reach <!--v:at_default_colder-->2.46 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->3.41 × 10⁻²<!--/v-->, so re-optimizing for the start lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->1.05<!--/v--> for the colder cloud and <!--v:gain_hotter-->1.26<!--/v--> for the hotter one.

![Cooling dynamics from the three starts](images/fig4_dynamics.png)

*Figure 5.4. (a) ⟨n⟩ against time from the three starts, each at its own optimum. (b) The populations P_n of the axial levels from the default start at its optimum, at 0, 0.3, 1, 3 and 10 ms. The small rise at the highest kept level results from truncating the motion at that level, whose weight the [validation](VALIDATION.md) bounds.*

## 5.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 5.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −6.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.5 × 10⁻⁵.

The narrow peak lies at ν/2π = +305.9 kHz, +6.7 kHz from the red sideband at +299.2 kHz. It is 1.00 S₀ high and γ/2π = 73.0 kHz wide (full width at half maximum), 0.013 Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.97 S₀ at the red sideband, 3.4 × 10⁻³ S₀ at the blue sideband, a ratio of 282, and 2.3 × 10⁻⁵ S₀ at the carrier (e).
<!-- end fano -->

## 5.7 Discussion

At the clock field the Zeeman and Stark shifts lower ⟨n⟩ after 10 ms by a factor of <!--v:factor-->0.78<!--/v-->. The clock states shift together to first order in the field, and the lattice light shifts the two ground hyperfine levels nearly equally. The clock Λ system and its narrow resonance are therefore those of chapter 4 with the detuning referred to the shifted transition, and the optimum stays at the largest back-reflection with a small modulation index. The shifts of the other sublevels move the off-resonant couplings of the tones, and at the optimum the dark-state scattering is <!--v:rate_g1-->5.1 × 10¹<!--/v--> s⁻¹ against <!--v:rate4-->8.1 × 10¹<!--/v--> s⁻¹ in chapter 4. The field also detunes the second Λ system of chapter 3 from two-photon resonance by <!--v:second-->4.5<!--/v--> MHz, far outside the narrow resonance. The incoherent treatment of that system, imposed by construction in chapters 3 and 4, thus becomes a valid approximation.

Chapter 6 adds the dark resonance of the second Λ system, with the magnetic field as a further setting, explored for both of its signs.

The [appendix](APPENDIX.md) gives the derivations, and the [validation](VALIDATION.md) verifies each number.

## Reproduction

```bash
cd 05_stark_zeeman
python run.py      # results/*.json for the three starts; about two hours on eight cores, below 0.2 GB per process; needs the results of chapter 4
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
