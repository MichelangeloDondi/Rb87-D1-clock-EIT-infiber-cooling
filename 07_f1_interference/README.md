# 7. F′ = 1 interference

The probe and the control drive each of the two Λ systems of chapter 6 through F′ = 1 as well as through F′ = 2: the clock pair through |1′,0⟩ and the second pair through |1′,+1⟩. Chapters 3 to 6 eliminate these paths incoherently, adding the scattering of each ground sublevel separately. This chapter makes them coherent, so that each block holds both excited sublevels. The paths through F′ = 1 lie about 840 MHz from resonance, but the dark state of the F′ = 2 path is bright on F′ = 1, where its two amplitudes add: the interference doubles its scattering through |1′,0⟩ (Appendix B).

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*Figure 7.1. The optimum of Table 7.1. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum; an excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With the paths through F′ = 1 coherent, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.680<!--/v--> to <!--v:n10-->5.17 × 10⁻³<!--/v--> in 10 ms, <!--v:factor-->1.04<!--/v--> times the value of chapter 6, and the axial ground level then holds a fraction <!--v:P0-->0.9953<!--/v--> of the atoms. The optimum of chapter 6 gives <!--v:n10_previous_config-->7.63 × 10⁻³<!--/v--> in this model, and re-optimizing gains a factor of <!--v:gain-->1.48<!--/v-->. The optimum lies at B = <!--v:B-->+0.059<!--/v--> G, against <!--v:B_prev-->+0.052<!--/v--> G in chapter 6. At the optimum the backward beam is shifted by f_A = <!--v:aom-->−975.0<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the modulator runs at f_EOM = <!--v:eom-->7809.7<!--/v--> MHz with the index β = <!--v:beta-->0.333<!--/v-->.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 45.4 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +24.8 kHz, +25.8 kHz |
| control: Ω_c/2π | 7.51 MHz |
| probe: Ω_p/2π | 0.518 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0689, 1.0291 |
| magnetic field along the fiber axis B | +0.059 G |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −975.0 MHz, 487.5 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound |
| electro-optic modulator: f_EOM, index β | 7809.7 MHz, 0.3328 |
| forward power at the atoms | 0.125 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1837.0 MHz, −113.0 MHz |
| ⟨n⟩ after 10 ms | 5.17 × 10⁻³ |
| population of the axial ground level after 10 ms | 0.9953 |
| stationary ⟨n⟩ | 4.53 × 10⁻³ |
<!-- end optimum -->

*Table 7.1. The optimum with the paths through F′ = 1 coherent, and the settings of the apparatus that realize it.*

## 7.1 Parameters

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
| magnetic field, optimized | along the fiber axis | a setting of the search, which shifts the second dark resonance against the first |
| trap polarization | linear, transverse to the axis | no vector light shift; the Stark shift is diagonalized with the hyperfine and Zeeman terms |
| position of the atoms | on the fiber axis, at the bottom of a lattice site | all atoms share the same dynamics |
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | enters in chapter 8 |
| radial motion | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 9 |
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 10 |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 7.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 7.2 F′ = 1 excitation paths

At the optimum the control is detuned by Δ/2π = <!--v:Delta-->45.4<!--/v--> MHz from F′ = 2 and by about Δ/2π + 816.66 MHz from F′ = 1. The two-photon couplings through the two excited levels have opposite signs, so that the path through F′ = 1 reduces the coupling of the clock pair by a few percent, while the dark state of the path through F′ = 2 scatters through |1′,0⟩ at twice the rate of the incoherent treatment (Appendix B). The two-photon resonance of the second Λ system lies <!--v:second-->82<!--/v--> kHz from that of the clock pair.

## 7.3 Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −4.16 | +0.00 | 2.2 × 10¹ | 0 |
| probe | +0.00 | +0.02 | 0 | 1.0 × 10⁻¹ |
| F = 1 repumper | +0.79 | +0.10 | 2.8 × 10¹ | 4.3 × 10⁻¹ |
| F = 2 repumper | −0.64 | −5.06 | 3.2 × 10⁰ | 2.0 × 10² |
<!-- end processes -->

*Table 7.3. The light shift and the rate at which each tone empties each clock state, at the optimum.*

The clock states are shifted by <!--v:shift_g1-->−4.0<!--/v--> kHz and <!--v:shift_g2-->−4.9<!--/v--> kHz by the tones. Photons are scattered from the dark state at <!--v:rate_g1-->5.3 × 10¹<!--/v--> s⁻¹, mostly by the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->2.8 × 10¹<!--/v--> s⁻¹).

## 7.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 7.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->45.4<!--/v--> MHz and r = <!--v:ratio-->0.0689<!--/v-->, against Δ/2π = <!--v:Delta_prev-->49.0<!--/v--> MHz and r = <!--v:ratio_prev-->0.0707<!--/v--> in chapter 6. After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.15<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.01<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->2.2<!--/v--> percent, against <!--v:power_tol_prev-->1.9<!--/v--> percent in chapter 6, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 7.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 7.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 6 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 7.5 Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 52.8 | 45.4 | 41.9 |
| δ_eff/2π (kHz) | +45.8 | +25.8 | +26.8 |
| Ω_c/2π (MHz) | 8.32 | 7.51 | 7.25 |
| probe ratio r | 0.0488 | 0.0689 | 0.0805 |
| narrow width γ₊/2π (kHz) | 35.15 | 38.69 | 42.29 |
| f_A (MHz), R | −1012.5, 0.5000 | −975.0, 0.5000 | −956.2, 0.5000 |
| ⟨n⟩ after 10 ms | 4.53 × 10⁻³ | 5.17 × 10⁻³ | 5.50 × 10⁻³ |
| stationary ⟨n⟩ | 4.16 × 10⁻³ | 4.53 × 10⁻³ | 4.92 × 10⁻³ |
| fraction lost in 10 ms | < 10⁻⁹ | 6.2 × 10⁻⁸ | 9.4 × 10⁻⁵ |
<!-- end starts -->

*Table 7.4. The optimum for each starting temperature, radial/axial.*

At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->35.15<!--/v--> kHz wide for the colder cloud and <!--v:width_hotter-->42.29<!--/v--> kHz for the hotter one, against <!--v:width-->38.69<!--/v--> kHz for the default one. After 10 ms the colder start reaches ⟨n⟩ = <!--v:n10_colder-->4.53 × 10⁻³<!--/v--> and the hotter start <!--v:n10_hotter-->5.50 × 10⁻³<!--/v-->. At the settings of the default optimum the two clouds would reach <!--v:at_default_colder-->4.79 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.29 × 10⁻³<!--/v-->, so that re-optimizing for the start lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->1.06<!--/v--> for the colder cloud and <!--v:gain_hotter-->1.14<!--/v--> for the hotter one.

![Cooling dynamics from the three starts](images/fig4_dynamics.png)

*Figure 7.4. (a) ⟨n⟩ against time from the three starts, each at its own optimum. (b) The populations P_n of the axial levels from the default start at its optimum, at 0, 0.3, 1, 3 and 10 ms.*

## 7.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 7.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak. The dash-dotted line is the spectrum of the second Λ system.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +36.4 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies at ν/2π = +299.1 kHz, −0.1 kHz from the red sideband at +299.2 kHz. It is 0.89 S₀ high and γ/2π = 38.5 kHz wide (full width at half maximum), 6.7 × 10⁻³ Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.89 S₀ at the red sideband, 1.1 × 10⁻³ S₀ at the blue sideband, a ratio of 834, and 4.9 × 10⁻⁵ S₀ at the carrier (e). The second Λ system, through |1′,+1⟩, has its own Fano profile: its narrow peak lies at ν/2π = +299.8 kHz, +0.6 kHz from the red sideband, 0.89 S₀ high and 25.9 kHz wide, with 0.89 S₀ at the red sideband and 1.8 × 10⁻³ S₀ at the blue sideband.
<!-- end fano -->

**Two paths into one Λ system.** Here the probe and the control drive the clock pair through |1′,0⟩ as well as through |2′,0⟩. The two paths start and end in the same states, so their amplitudes add, and the spectrum has three resonances (Fig. 7.5a–d). The ratio of the probe to the control coupling is <!--v:r2-->0.0689<!--/v--> on the path through F′ = 2 and <!--v:r1-->−0.0689<!--/v--> on the path through F′ = 1, equal in modulus and opposite in sign (Appendix B): the superposition of |1,−1⟩ and |2,+1⟩ that is dark on one path is bright on the other, and no superposition is dark on both. The amplitudes therefore no longer cancel exactly. Even without the decay of |2,+1⟩, the minimum of 2|A|/S₀ stays at <!--v:depth_closed-->9.9 × 10⁻⁵<!--/v-->, against <!--v:depth_closed_prev-->6.9 × 10⁻¹²<!--/v--> in chapter 6, where only that decay limits it. The two Λ systems of chapter 6 add side by side without interfering and both cool; the two paths of one Λ system interfere and leave no exact dark state. Because the path through F′ = 1 is a further 817 MHz from resonance, the residual stays small.

## 7.7 Magnetic-field robustness

<!-- begin field -->
![Cooling against the magnetic field](images/fig6_field.png)

*Figure 7.6. ⟨n⟩ after 10 ms from the default initial temperature at the settings of the optimum, against the magnetic field. (a) Along the fiber axis, over ±4 G in steps of 0.25 G (dots), with the scans around the optimum merged; the dotted line marks the clock field of chapter 5, +3.229 G, where the clock transition is stationary in the field (it is not at the opposite sign), and the star the optimum. (b) Along the axis within ±30 mG of the optimum, in steps of 1 mG. (c) Against a transverse field at the axial field of the optimum; the dotted line is ⟨n⟩ without it. (d) Averaged over a quasi-static Gaussian field noise, along the axis (filled) or isotropic with the same rms in each Cartesian component (open), against the rms; the dotted line is ⟨n⟩ without noise.*

Along the axis, the field moves the two-photon resonance of the second Λ system against that of the clock pair by 1.40 MHz/G, while the narrow resonance is γ/2π = 38.5 kHz wide, so that the cooling changes on a field scale of about 27 mG; the scans around the optimum resolve it in steps of 1 mG within ±30 mG and of 10 mG within ±250 mG. At the settings of the optimum, ⟨n⟩ after 10 ms lies between 9.32 × 10⁻² and 1.63 × 10⁻¹ for 1 G ≤ |B| ≤ 4 G, and is largest, 5.45 × 10⁻¹, at B = −0.50 G (Fig. 7.6a). Around the optimum, B = +0.059 G, it reaches 1.1 times its value at −10 mG and +10 mG, and reaches 2 times its value at −40 mG and +27 mG (b). A transverse field B_t tilts the quantization axis by arctan(B_t/|B|), so that each beam, σ along the fiber, acquires a π component and a component of the opposite σ along the field, which open transitions out of the dark state; at B_t = 1, 10 and 50 mG, ⟨n⟩ after 10 ms is 5.18 × 10⁻³, 6.36 × 10⁻³ and 1.11 × 10⁻¹ (c).

Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (d) treat all noise in this way. Drifts over seconds to hours, from the temperature and the currents of the laboratory, are of this kind, and a calibration of the field on the atoms, for instance by maximizing the cooling itself, removes them between runs. Noise at the line frequency, 50 or 60 Hz, changes the field within one cooling, so that for it the quasi-static average is an approximation. For scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency, and a magnetic shield with active stabilization brings it to the order of 0.1 mG or below; the rms values of the averages, 0.1, 0.3, 1, 3, 10, 30 mG, span this range. The table gives ⟨n⟩ after 10 ms averaged over the noise, with its ratio to the value at the exact field.

| rms of the noise (mG) | axial | ratio | isotropic | ratio |
|---|---|---|---|---|
| 0.1 | 5.17 × 10⁻³ | 1.00 | 5.17 × 10⁻³ | 1.00 |
| 0.3 | 5.17 × 10⁻³ | 1.00 | 5.18 × 10⁻³ | 1.00 |
| 1 | 5.18 × 10⁻³ | 1.00 | 5.20 × 10⁻³ | 1.01 |
| 3 | 5.22 × 10⁻³ | 1.01 | 5.44 × 10⁻³ | 1.05 |
| 10 | 5.74 × 10⁻³ | 1.11 | 9.17 × 10⁻³ | 1.77 |
| 30 | 1.17 × 10⁻² | 2.26 | 1.66 × 10⁻¹ | 32.09 |
<!-- end field -->

## 7.8 Discussion

The paths through F′ = 1 leave each Λ system without an exact dark state, but they lie 817 MHz further from resonance, and once the settings are optimized again they raise ⟨n⟩ after 10 ms only by a factor of <!--v:factor-->1.04<!--/v--> relative to chapter 6. At the optimum of chapter 6 the cost is larger, a factor of <!--v:gain-->1.48<!--/v-->: the light shift of the new paths moves the narrow resonance of the clock pair, and the excitation of the red sideband falls to <!--v:red_prev_here-->0.399<!--/v--> S₀, against <!--v:red-->0.893<!--/v--> S₀ at the optimum of this chapter. The search recovers it mainly through the two-photon detuning and the detunings of the other tones (Table 7.1), while the field moves only from <!--v:B_prev-->+0.052<!--/v--> G to <!--v:B-->+0.059<!--/v--> G.

The search repeated with the acousto-optic shift of the opposite sign, f_A = <!--v:aom_other-->+975.0<!--/v--> MHz, ends at its limit of iterations with ⟨n⟩ after 10 ms = <!--v:n10_other-->2.78 × 10⁻²<!--/v-->, <!--v:other_factor-->5.4<!--/v--> times the optimum. With f_A > 0 the F = 2 repumper lies above F′ = 2, far from the transitions that empty the F = 2 sublevels outside the clock pair ([`DESIGN.md`](../DESIGN.md)), and the negative shift remains the better choice.

The sensitivity to the field is that of chapter 6 (Sect. 7.7), and the conclusion of chapter 6 on magnetic shielding holds unchanged. The cloud in three dimensions, which Part III adds, starts from this model.

The derivations are given in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 07_f1_interference
python run.py      # results/*.json for the three starts; about eight hours on ten cores, below 0.5 GB per process; needs the results of chapter 6
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
