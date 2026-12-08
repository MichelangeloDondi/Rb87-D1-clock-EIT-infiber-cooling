# 9. Radial motion

Chapter 8 freezes the atoms at their radial positions. In the trap the radial frequency is ω_r/2π ≈ 3 kHz on the axis, a hundred times below the axial one, and an atom crosses the core tens of times during the 10 ms of cooling. This chapter lets every bound atom of the cloud move on its classical orbit, and cool at each instant as an atom at rest at its present position would ([`core/orbits.py`](../core/orbits.py)).

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*Figure 9.1. The optimum of Table 9.1. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the atoms of the cloud; an excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With the radial motion, the cloud cools from ⟨n⟩ = <!--v:nstart-->2.217<!--/v--> to <!--v:n10-->2.12 × 10⁻²<!--/v--> in 10 ms, <!--v:factor-->0.16<!--/v--> times the value of the frozen cloud of chapter 8, and the axial ground level then holds a fraction <!--v:P0-->0.9837<!--/v--> of the atoms; at the same settings, the same atoms at rest reach <!--v:frozen-->2.82 × 10⁻¹<!--/v--> (Sect. 9.7). The optimum of chapter 8 gives <!--v:n10_previous_config-->8.87 × 10⁻²<!--/v--> in this model, and re-optimizing gains a factor of <!--v:gain-->4.2<!--/v-->. The optimum lies at B = <!--v:B-->+0.055<!--/v--> G, against <!--v:B_prev-->+0.059<!--/v--> G in chapter 8. At the optimum the backward beam is shifted by f_A = <!--v:aom-->−975.0<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the modulator runs at f_EOM = <!--v:eom-->7809.7<!--/v--> MHz with the index β = <!--v:beta-->0.452<!--/v-->.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 2.217 |
| detuning of the control Δ/2π | 38.9 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +9.2 kHz, +10.8 kHz |
| control: Ω_c/2π | 7.60 MHz |
| probe: Ω_p/2π | 0.721 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0948, 1.2338 |
| magnetic field along the fiber axis B | +0.055 G |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −975.0 MHz, 487.5 MHz, −1, held |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound, held |
| electro-optic modulator: f_EOM, index β | 7809.7 MHz, 0.4525 |
| forward power at the atoms | 0.134 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1830.5 MHz, −119.5 MHz |
| ⟨n⟩ after 10 ms | 2.12 × 10⁻² |
| population of the axial ground level after 10 ms | 0.9837 |
| stationary ⟨n⟩ | 2.03 × 10⁻² |
<!-- end optimum -->

*Table 9.1. The optimum for the cloud, and the settings of the apparatus that realize it.*

## 9.1 Parameters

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
| axial motion, lattice site, truncated | the lowest 20 bound states of the site where the atom is, or all of them where the site holds fewer | a recoil above them is loss |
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
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | the light shifts and Rabi frequencies vary across the cloud |
| radial motion | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | each atom cools along its orbit as an atom at rest at its present radius would |
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 10 |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 9.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 9.2 Quasi-static radial motion

The radial motion is slow for the axial levels, which follow the local site and keep their index, and for the internal state, which the cooling light pumps into the dark state of the local fields at the rate γ₊, between about 40 ms⁻¹ at the cut and 400 ms⁻¹ on the axis. It is neither fast nor slow for the cooling, at one to a few per millisecond. Each atom is therefore quasi-static: at every instant it cools as an atom at rest at its present position would, and its mean axial occupation obeys

```math
\frac{d\langle n\rangle}{dt} = -w(r, e) \cdot e, \qquad e = \langle n\rangle - n_s(r), \qquad (1)
```

where n_s(r) is the stationary ⟨n⟩ of an atom at rest at the distance r from the axis and w(r, e) the rate at which that atom relaxes an excess e of ⟨n⟩ over n_s(r). Both follow from the master equation of chapter 8, solved at sixteen distances from the axis to the cut: w is read off the relaxation of the atom at rest from the start, so that Eq. (1) reproduces that relaxation exactly for an atom that does not move (Appendix A). The bound atoms follow thermal orbits in the radial potential U(1 − p(r)), each from sixteen starting phases (Appendix B).

## 9.3 Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −4.25 | +0.00 | 2.3 × 10¹ | 0 |
| probe | +0.00 | +0.04 | 0 | 2.0 × 10⁻¹ |
| F = 1 repumper | +1.54 | +0.19 | 5.5 × 10¹ | 8.3 × 10⁻¹ |
| F = 2 repumper | −0.66 | −5.14 | 3.2 × 10⁰ | 2.0 × 10² |
<!-- end processes -->

*Table 9.3. The light shift and the rate at which each tone empties each clock state, at the optimum.*

The clock states are shifted by <!--v:shift_g1-->−3.4<!--/v--> kHz and <!--v:shift_g2-->−4.9<!--/v--> kHz by the tones. Photons are scattered from the dark state at <!--v:rate_g1-->8.1 × 10¹<!--/v--> s⁻¹, mostly by the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->5.5 × 10¹<!--/v--> s⁻¹).

## 9.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 9.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->38.9<!--/v--> MHz and r = <!--v:ratio-->0.0948<!--/v-->, against Δ/2π = <!--v:Delta_prev-->34.1<!--/v--> MHz and r = <!--v:ratio_prev-->0.2661<!--/v--> in chapter 8. After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.13<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.03<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.5<!--/v--> percent, against <!--v:power_tol_prev-->0.1<!--/v--> percent in chapter 8, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->5<!--/v--> percent (Fig. 9.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 9.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 8 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 9.5 Cooling dynamics

The chapter reports the default initial temperature, 200/30 µK (radial/axial).

<!-- begin starts -->
| | 200/30 µK |
|---|---|
| initial ⟨n⟩ | 2.217 |
| Δ/2π (MHz) | 38.9 |
| δ_eff/2π (kHz) | +10.8 |
| Ω_c/2π (MHz) | 7.60 |
| probe ratio r | 0.0948 |
| narrow width γ₊/2π (kHz) | 53.81 |
| f_A (MHz), R | −975.0, 0.5000 |
| ⟨n⟩ after 10 ms | 2.12 × 10⁻² |
| stationary ⟨n⟩ | 2.03 × 10⁻² |
| fraction lost in 10 ms | 4.6 × 10⁻⁵ |
<!-- end starts -->

*Table 9.4. The optimum for the default start, radial/axial temperature.*

![Cooling dynamics](images/fig4_dynamics.png)

*Figure 9.4. (a) ⟨n⟩ against time from the default start at its optimum. (b) The populations P_n of the axial levels at 0, 0.3, 1, 3 and 10 ms.*

## 9.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 9.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak. The dash-dotted line is the spectrum of the second Λ system.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +53.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies at ν/2π = +373.8 kHz, +74.6 kHz from the red sideband at +299.2 kHz. It is 0.91 S₀ high and γ/2π = 53.2 kHz wide (full width at half maximum), 9.2 × 10⁻³ Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.07 S₀ at the red sideband, 1.3 × 10⁻³ S₀ at the blue sideband, a ratio of 53, and 6.6 × 10⁻⁵ S₀ at the carrier (e). The second Λ system, through |1′,+1⟩, has its own Fano profile: its narrow peak lies at ν/2π = +350.5 kHz, +51.3 kHz from the red sideband, 0.90 S₀ high and 35.8 kHz wide, with 0.06 S₀ at the red sideband and 2.3 × 10⁻³ S₀ at the blue sideband.
<!-- end fano -->

## 9.7 Cooling along the orbits

<!-- begin orbits -->
![The radial motion at the optimum](images/fig6_orbits.png)

*Figure 9.6. The radial motion at the optimum. (a) The stationary ⟨n⟩ n_s of an atom at rest at the distance r from the axis, and its ⟨n⟩ after 10 ms from the start, up to the cut of the cloud. (b) ⟨n⟩ of the cloud against time, for the moving atoms and for the same atoms at rest at their starting positions. (c) ⟨n⟩ of one atom against time on an orbit that reaches 17.7 µm from the axis and passes 0.5 µm from it, with n_s of the site where the atom is. (d) ⟨n⟩ after 10 ms of the atoms of each orbit, moving and at rest at their starting positions, against the largest distance of the orbit from the axis.*

At the optimum an atom at rest cools best 6.7 µm from the axis, to n_s = 6.35 × 10⁻³, against 2.50 × 10⁻² on the axis and 8.28 × 10⁻¹ at the cut, 20.0 µm from the axis, where it relaxes at 0.02 ms⁻¹ instead of 0.4 ms⁻¹ (a). A moving atom passes through these sites in turn: its ⟨n⟩ falls fastest while it crosses the region of best cooling and follows n_s of the site where it is with a delay set by the cooling rate (c). Averaged over the cloud, ⟨n⟩ after 10 ms is 2.12 × 10⁻² for the moving atoms, against 2.82 × 10⁻¹ for the same atoms at rest at their starting positions (b), and every orbit that reaches beyond the region of best cooling gains from the motion (d). The cloud counts the bound atoms whose orbits stay inside the cut; it leaves out those whose orbits cross it, a fraction 0.11 of the bound atoms, and the atoms above the depth of the trap, a fraction 0.34 of the thermal distribution at 200 µK.
<!-- end orbits -->

## 9.8 Discussion

The radial motion carries each atom through sites that cool very differently, and a moving atom averages them along its orbit, weighted by their cooling rates, so that the moving cloud ends below the same atoms at rest, which stay in the sites that cool worst. Re-optimizing for the moving atoms gains a factor of <!--v:gain-->4.2<!--/v--> over the optimum of chapter 8, with Δ/2π = <!--v:Delta-->38.9<!--/v--> MHz and r = <!--v:ratio-->0.0948<!--/v--> against <!--v:Delta_prev-->34.1<!--/v--> MHz and <!--v:ratio_prev-->0.2661<!--/v-->, and the field moves from <!--v:B_prev-->+0.059<!--/v--> G to <!--v:B-->+0.055<!--/v--> G. The description is quasi-static: it neglects the lag of the internal state behind the fields along the orbit, and the departure of the axial distribution of a moving atom from that of an atom at rest with the same ⟨n⟩. Chapter 10 follows single atoms along their orbits with the explicit time-dependent dynamics and finds that these approximations overestimate ⟨n⟩ by far more than the two percent to which the chapters converge their results; its quantum trajectories therefore replace this description, and they add the radial recoil of every spontaneous photon. The inhomogeneous intensity of the guided mode remains the limit, which chapter 14 addresses with a second radio-frequency tone.

The derivations are given in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 09_radial_motion
python run.py      # results/*.json for the default start; below 0.5 GB per process; needs the results of chapter 8
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
