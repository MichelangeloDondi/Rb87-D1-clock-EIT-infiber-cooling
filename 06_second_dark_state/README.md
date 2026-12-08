# 6. Second dark resonance

The probe and the control drive a second Λ system, |1,0⟩ → |2′,+1⟩ ← |2,+2⟩, besides the clock Λ system |1,−1⟩ → |2′,0⟩ ← |2,+1⟩. Chapters 3 to 5 treat it incoherently. At the clock field of chapter 5 its two-photon resonance lies 4.5 MHz from that of the clock pair, so that an atom that decays into |1,0⟩ or |2,+2⟩ scatters photons, and is heated, until the repumpers return it. This chapter treats the second Λ system as a second coherent block and makes the axial magnetic field a free setting of either sign. The field moves the second two-photon resonance against the first by 1.4 MHz/G, so that a field of a few tens of milligauss can place the narrow resonance of the second Λ system on the red sideband as well, and the atoms in either pair are cooled.

![The D1 manifold with both dark resonances at the optimum](images/fig1_scheme.png)

*Figure 6.1. The optimum of Table 6.1. (a) Both Λ systems of the probe and the control are coherent: the clock Λ system through |2′,0⟩ (vermilion) and the second one through |2′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum; an excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With the second dark resonance and the field optimized, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.680<!--/v--> to <!--v:n10-->4.97 × 10⁻³<!--/v--> in 10 ms, <!--v:factor-->0.20<!--/v--> times the value of chapter 5, and the axial ground level then holds a fraction <!--v:P0-->0.9955<!--/v--> of the atoms. The optimum of chapter 5 gives <!--v:n10_previous_config-->2.72 × 10⁻²<!--/v--> in this model, and re-optimizing gains a factor of <!--v:gain-->5.5<!--/v-->. The optimum lies at B = <!--v:B-->+0.052<!--/v--> G, close to zero field. The search that begins at the optimum of chapter 5, at the clock field <!--v:B_clock-->3.229<!--/v--> G, ends at B = <!--v:B_other-->+10.000<!--/v--> G<!--v:other_note-->, the bound of the searched range,<!--/v--> with ⟨n⟩ after 10 ms = <!--v:n10_other-->1.47 × 10⁻²<!--/v-->, <!--v:other_factor-->3.0<!--/v--> times the optimum, which the search from the opposite field reaches. At the optimum the backward beam is shifted by f_A = <!--v:aom-->−984.4<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the modulator runs at f_EOM = <!--v:eom-->7819.1<!--/v--> MHz with the index β = <!--v:beta-->0.341<!--/v-->.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 49.0 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +11.6 kHz, −4.2 kHz |
| control: Ω_c/2π | 7.64 MHz |
| probe: Ω_p/2π | 0.540 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0707, 0.9874 |
| magnetic field along the fiber axis B | +0.052 G |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −984.4 MHz, 492.2 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound |
| electro-optic modulator: f_EOM, index β | 7819.1 MHz, 0.3413 |
| forward power at the atoms | 0.129 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1849.9 MHz, −118.8 MHz |
| ⟨n⟩ after 10 ms | 4.97 × 10⁻³ |
| population of the axial ground level after 10 ms | 0.9955 |
| stationary ⟨n⟩ | 4.22 × 10⁻³ |
<!-- end optimum -->

*Table 6.1. The optimum with both dark resonances and the field as a setting, and the settings of the apparatus that realize it.*

## 6.1 Parameters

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

*Table 6.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 6.2 Two dark resonances

The probe, σ⁺ along −z, and the control, σ⁻ along +z, connect the ground sublevels |1,m⟩ and |2,m+2⟩ through |2′,m+1⟩, and the pair exists for m = −1, the clock pair, and m = 0. The two blocks share no coherence: their ground sublevels differ in m_F by an odd number, which σ⁺ and σ⁻ light along the axis cannot connect (Appendix A). In a field B the two-photon resonance of the second pair is shifted from that of the clock pair by (g₂ − g₁)μ_B B ≈ 1.4 MHz/G × B, through the linear Zeeman shifts of |1,0⟩, |2,+2⟩, |1,−1⟩ and |2,+1⟩, with smaller corrections from the quadratic Zeeman shift and from the light shifts of the tones (Appendix B). At the optimum, B = <!--v:B-->+0.052<!--/v--> G, the two-photon resonance of the second Λ system lies <!--v:second-->73<!--/v--> kHz from that of the clock pair. The control and the probe drive the second Λ system with other Clebsch–Gordan coefficients, so its light shift differs, and at this field its narrow resonance also lies on the red sideband (Sect. 6.6). The atoms that decay into |1,0⟩ or |2,+2⟩ are then cooled rather than heated.

## 6.3 Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −4.30 | +16.85 | 2.3 × 10¹ | 7.0 × 10² |
| probe | +0.08 | +0.02 | 3.5 × 10⁰ | 1.1 × 10⁻¹ |
| F = 1 repumper | +0.85 | +0.11 | 3.0 × 10¹ | 4.6 × 10⁻¹ |
| F = 2 repumper | −0.66 | −5.20 | 3.3 × 10⁰ | 2.0 × 10² |
<!-- end processes -->

*Table 6.3. The light shift and the rate at which each tone empties each clock state, at the optimum.*

The clock states are shifted by <!--v:shift_g1-->−4.0<!--/v--> kHz and <!--v:shift_g2-->+11.8<!--/v--> kHz by the tones. Photons are scattered from the dark state at <!--v:rate_g1-->5.9 × 10¹<!--/v--> s⁻¹, mostly by the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->3.0 × 10¹<!--/v--> s⁻¹).

## 6.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 6.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->49.0<!--/v--> MHz and r = <!--v:ratio-->0.0707<!--/v-->, against Δ/2π = <!--v:Delta_prev-->23.7<!--/v--> MHz and r = <!--v:ratio_prev-->0.0948<!--/v--> in chapter 5. After 10 ms a fraction <!--v:outside-->0.18<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.16<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.01<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->1.9<!--/v--> percent, against <!--v:power_tol_prev-->0.5<!--/v--> percent in chapter 5, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 6.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 6.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 5 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 6.5 Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 56.6 | 49.0 | 43.2 |
| δ_eff/2π (kHz) | +5.8 | −4.2 | −6.2 |
| Ω_c/2π (MHz) | 8.35 | 7.64 | 7.15 |
| probe ratio r | 0.0509 | 0.0707 | 0.0840 |
| narrow width γ₊/2π (kHz) | 30.87 | 34.50 | 38.92 |
| f_A (MHz), R | −1021.9, 0.5000 | −984.4, 0.5000 | −956.2, 0.5000 |
| ⟨n⟩ after 10 ms | 4.28 × 10⁻³ | 4.97 × 10⁻³ | 5.33 × 10⁻³ |
| stationary ⟨n⟩ | 3.89 × 10⁻³ | 4.22 × 10⁻³ | 4.69 × 10⁻³ |
| fraction lost in 10 ms | < 10⁻⁹ | 6.0 × 10⁻⁸ | 9.0 × 10⁻⁵ |
<!-- end starts -->

*Table 6.4. The optimum for each starting temperature, radial/axial.*

At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->30.87<!--/v--> kHz wide for the colder cloud and <!--v:width_hotter-->38.92<!--/v--> kHz for the hotter one, against <!--v:width-->34.50<!--/v--> kHz for the default one. After 10 ms the colder start reaches ⟨n⟩ = <!--v:n10_colder-->4.28 × 10⁻³<!--/v--> and the hotter start <!--v:n10_hotter-->5.33 × 10⁻³<!--/v-->. At the settings of the default optimum the two clouds would reach <!--v:at_default_colder-->4.52 × 10⁻³<!--/v--> and <!--v:at_default_hotter-->6.46 × 10⁻³<!--/v-->, so that re-optimizing for the start lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->1.06<!--/v--> for the colder cloud and <!--v:gain_hotter-->1.21<!--/v--> for the hotter one.

![Cooling dynamics from the three starts](images/fig4_dynamics.png)

*Figure 6.4. (a) ⟨n⟩ against time from the three starts, each at its own optimum. (b) The populations P_n of the axial levels from the default start at its optimum, at 0, 0.3, 1, 3 and 10 ms.*

## 6.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 6.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak. The dash-dotted line is the spectrum of the second Λ system.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +4.2 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.4 × 10⁻⁵.

The narrow peak lies at ν/2π = +300.1 kHz, +0.9 kHz from the red sideband at +299.2 kHz. It is 1.00 S₀ high and γ/2π = 34.3 kHz wide (full width at half maximum), 6.0 × 10⁻³ Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.99 S₀ at the red sideband, 8.9 × 10⁻⁴ S₀ at the blue sideband, a ratio of 1121, and 1.4 × 10⁻⁵ S₀ at the carrier (e). The second Λ system, through |2′,+1⟩, has its own Fano profile: its narrow peak lies at ν/2π = +296.8 kHz, −2.4 kHz from the red sideband, 0.99 S₀ high and 23.1 kHz wide, with 0.95 S₀ at the red sideband and 1.6 × 10⁻³ S₀ at the blue sideband.
<!-- end fano -->

**Two Λ systems side by side.** The clock pair and the second pair start from different ground sublevels, |1,−1⟩ and |1,0⟩, which the light along the axis does not connect (Sect. 6.2). An atom is in one pair or the other, so the rates of the two Λ systems add, weighted by the populations of the pairs, while their amplitudes never add: the two resonances do not interfere. Each pair keeps its own dark state, and in each the broad and the narrow amplitude cancel at its own two-photon resonance (Fig. 6.5c, and the dip of the dash-dotted spectrum in e), to 2|A|/S₀ = <!--v:depth-->1.4 × 10⁻⁵<!--/v--> for the clock pair and <!--v:depth2-->3.3 × 10⁻⁵<!--/v--> for the second. The decay of the F = 2 sublevel sets these minima; without it the clock pair cancels to <!--v:depth_closed-->6.9 × 10⁻¹²<!--/v-->. With both narrow peaks near the red sideband, the two Λ systems cool side by side.

## 6.7 Magnetic-field robustness

<!-- begin field -->
![Cooling against the magnetic field](images/fig6_field.png)

*Figure 6.6. ⟨n⟩ after 10 ms from the default initial temperature at the settings of the optimum, against the magnetic field. (a) Along the fiber axis, over ±4 G in steps of 0.25 G (dots), with the scans around the optimum merged; the dotted line marks the clock field of chapter 5, +3.229 G, where the clock transition is stationary in the field (it is not at the opposite sign), and the star the optimum. (b) Along the axis within ±30 mG of the optimum, in steps of 1 mG. (c) Against a transverse field at the axial field of the optimum; the dotted line is ⟨n⟩ without it. (d) Averaged over a quasi-static Gaussian field noise, along the axis (filled) or isotropic with the same rms in each Cartesian component (open), against the rms; the dotted line is ⟨n⟩ without noise.*

Along the axis, the field moves the two-photon resonance of the second Λ system against that of the clock pair by 1.40 MHz/G, while the narrow resonance is γ/2π = 34.3 kHz wide, so that the cooling changes on a field scale of about 24 mG; the scans around the optimum resolve it in steps of 1 mG within ±30 mG and of 10 mG within ±250 mG. At the settings of the optimum, ⟨n⟩ after 10 ms lies between 1.04 × 10⁻¹ and 1.72 × 10⁻¹ for 1 G ≤ |B| ≤ 4 G, and is largest, 5.21 × 10⁻¹, at B = −0.50 G (Fig. 6.6a). Around the optimum, B = +0.052 G, it reaches 1.1 times its value at −9 mG and +12 mG, and reaches 2 times its value at −40 mG and +29 mG (b). A transverse field B_t tilts the quantization axis by arctan(B_t/|B|), so that each beam, σ along the fiber, acquires a π component and a component of the opposite σ along the field, which open transitions out of the dark state; at B_t = 1, 10 and 50 mG, ⟨n⟩ after 10 ms is 4.98 × 10⁻³, 6.27 × 10⁻³ and 1.43 × 10⁻¹ (c).

Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (d) treat all noise in this way. Drifts over seconds to hours, from the temperature and the currents of the laboratory, are of this kind, and a calibration of the field on the atoms, for instance by maximizing the cooling itself, removes them between runs. Noise at the line frequency, 50 or 60 Hz, changes the field within one cooling, so that for it the quasi-static average is an approximation. For scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency, and a magnetic shield with active stabilization brings it to the order of 0.1 mG or below; the rms values of the averages, 0.1, 0.3, 1, 3, 10, 30 mG, span this range. The table gives ⟨n⟩ after 10 ms averaged over the noise, with its ratio to the value at the exact field, and the same averages at the other optimum of the search, B = +10.000 G.

| rms of the noise (mG) | axial | ratio | isotropic | ratio | other optimum, axial | other optimum, isotropic |
|---|---|---|---|---|---|---|
| 0.1 | 4.97 × 10⁻³ | 1.00 | 4.97 × 10⁻³ | 1.00 | 1.47 × 10⁻² | 1.47 × 10⁻² |
| 0.3 | 4.97 × 10⁻³ | 1.00 | 4.97 × 10⁻³ | 1.00 | 1.47 × 10⁻² | 1.47 × 10⁻² |
| 1 | 4.97 × 10⁻³ | 1.00 | 5.00 × 10⁻³ | 1.01 | 1.47 × 10⁻² | 1.47 × 10⁻² |
| 3 | 5.01 × 10⁻³ | 1.01 | 5.24 × 10⁻³ | 1.06 | 1.47 × 10⁻² | 1.47 × 10⁻² |
| 10 | 5.49 × 10⁻³ | 1.11 | 9.57 × 10⁻³ | 1.93 | 1.47 × 10⁻² | 1.47 × 10⁻² |
| 30 | 1.12 × 10⁻² | 2.25 | 1.77 × 10⁻¹ | 35.55 | 1.47 × 10⁻² | 1.46 × 10⁻² |
<!-- end field -->

## 6.8 Discussion

The second dark resonance turns from a loss channel into a second cooling channel. At an axial field of about 50 mG both Λ systems have their narrow resonance on the red sideband, and ⟨n⟩ after 10 ms falls <!--v:gain-->5.5<!--/v--> times below the value of the optimum of chapter 5 in this model. The price is the sensitivity to the magnetic field (Sect. 6.7): along the axis the second resonance moves at 1.4 MHz/G, and at such a small field a transverse component of a few tens of milligauss tilts the quantization axis enough to open π transitions.

The search that begins at the clock field moves away from zero instead, to the bound of the searched range, B = <!--v:B_other-->+10.000<!--/v--> G, where the second Λ system is far from two-photon resonance. Its result, ⟨n⟩ after 10 ms = <!--v:n10_other-->1.47 × 10⁻²<!--/v-->, does not change with field noise up to tens of milligauss (Sect. 6.7). With magnetic shielding, which keeps the noise at a few milligauss or below, the optimum near zero field is <!--v:other_factor-->3.0<!--/v--> times better. In an unshielded laboratory, with an isotropic noise of tens of milligauss, the optimum at high field is the better choice.

Chapter 7 adds the interference through F′ = 1: the probe and the control drive both Λ systems through |1′,0⟩ and |1′,+1⟩ as well, and those paths join the coherent blocks.

The derivations are given in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 06_second_dark_state
python run.py      # results/*.json for the three starts; about four hours on ten cores, below 0.3 GB per process; needs the results of chapter 5
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
