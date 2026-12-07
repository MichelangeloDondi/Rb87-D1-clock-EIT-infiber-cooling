# 9. Radial motion

Chapter 8 freezes the atoms at their radial positions. In the trap the radial frequency is ω_r/2π ≈ 3 kHz, a hundred times below the axial one, and an atom crosses the core many times during the 10 ms of cooling. This chapter adds this motion semiclassically: the atoms of one radial energy fill the area of the core that this energy reaches, and each sees the cooling generator of chapter 8 averaged over that area, with every axial level following the local site adiabatically ([`core/cloud.py`](../core/cloud.py)).

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*Figure 9.1. The optimum of Table 9.1. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted): the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones, whose distances from the sublevels are the detunings of the table; a tag at the edge of a panel names a virtual level beyond it.*

**Result.** With the radial motion, the cloud cools from ⟨n⟩ = <!--v:nstart-->2.245<!--/v--> to <!--v:n10-->8.12 × 10⁻²<!--/v--> in 10 ms, <!--v:factor-->0.63<!--/v--> times the value of the frozen cloud of chapter 8, and the axial ground level then holds a fraction <!--v:P0-->0.9368<!--/v--> of the atoms. The optimum of chapter 8 gives <!--v:n10_previous_config-->1.40 × 10⁻¹<!--/v--> in this model, and re-optimizing gains a factor of <!--v:gain-->1.73<!--/v-->. The optimum lies at B = <!--v:B-->−0.066<!--/v--> G, against <!--v:B_prev-->+0.059<!--/v--> G in chapter 8. At the optimum the backward beam is shifted by f_A = <!--v:aom-->−975.0<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the modulator runs at f_EOM = <!--v:eom-->7809.7<!--/v--> MHz with the index β = <!--v:beta-->1.050<!--/v-->.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 2.245 |
| detuning of the control Δ/2π | 38.5 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +1.9 kHz, +15.8 kHz |
| control: Ω_c/2π | 9.23 MHz |
| probe: Ω_p/2π | 2.312 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.2505, 1.9384 |
| acousto-optic shift f_A, back-reflection R | −975.0 MHz, 0.5000 |
| electro-optic modulator: f_EOM, index β | 7809.7 MHz, 1.0498 |
| forward power at the atoms | 0.322 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1830.2 MHz, −119.8 MHz |
| ⟨n⟩ after 10 ms | 8.12 × 10⁻² |
| population of the axial ground level after 10 ms | 0.9368 |
| stationary ⟨n⟩ | 7.40 × 10⁻² |
<!-- end optimum -->

*Table 9.1. The optimum for the cloud, and the settings of the apparatus that realize it.*

## 9.1 Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| trap wavelength | 1064 nm | the lattice depth, the axial frequency and the Lamb–Dicke parameter |
| trap beams | two counter-propagating beams of 500 mW each, with the same linear polarization | a standing wave with an antinode intensity of four times the peak intensity of one beam |
| trap beams, stronger | two counter-propagating beams of 1 W each, with the same linear polarization | enters in chapter 14 |
| trap mode | LP01, 1/e² intensity radius 19 µm | the intensity on the fiber axis |
| lattice depth U/h on the axis | 11.19 MHz (536.9 µK) | derived |
| axial trap frequency ω_z/2π | 301.24 kHz | derived from the curvature of the site at its bottom |
| Lamb–Dicke parameter η of one 795 nm photon | 0.110 | derived |
| axial motion, lattice site | bound states of the site U sin²(k_t z) of the standing wave | 46 levels kept; a recoil above them is loss |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩; probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system; their detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| 795 nm mode, revised | LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of 19 µm | enters in chapter 11 |
| start, radial/axial temperature, in the lattice site | \|1,−1⟩; default 200/30 µK (⟨n⟩ = 1.680); colder 100/15 µK (⟨n⟩ = 0.632); hotter 400/60 µK (⟨n⟩ = 3.969) | the axial temperature sets the thermal distribution over the bound levels of the site; the radial temperature acts from chapter 8 |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| excited hyperfine interval | 816.66 MHz | the sixteen sublevels of the D1 line |
| repumping tones | F = 1 repumper σ⁻ along +z; F = 2 repumper σ⁺ along −z | return the atom to the clock pair; their detunings and powers are settings |
| optical setup | one laser; a fiber electro-optic modulator, up to 10 GHz; an acousto-optic modulator passed twice by the backward beam; a quarter-wave plate before the retro-reflecting mirror | the frequencies, powers and polarizations of the four tones |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic shift f_A of either sign, back-reflection R ≤ 0.5 | optimized with the detuning and the forward power |
| magnetic field, optimized | along the fiber axis | a setting of the search, which shifts the second dark resonance against the first |
| trap polarization | linear, transverse to the axis | no vector light shift; the Stark shift is diagonalized with the hyperfine and Zeeman terms |
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | the light shifts and Rabi frequencies vary across the cloud |
| radial motion | classical, thermal at the radial temperature of the start, a hundred times slower than the axial motion | each atom sees the cooling averaged over the area of the core that its radial energy reaches |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 9.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 9.2 Orbit average

In two dimensions, the atoms of one energy E fill the area V(r) < E uniformly, since the integral of δ(E − p²/2m − V) over the momentum plane is 2πm at every radius. The radial energies are thermal, with a density of states proportional to that area, and the average over the cloud is a quadrature over four energies, each orbit averaged over three radii. Averaging the generator over an orbit is valid because the radial motion is much slower than the axial motion, so that each axial level follows the local site, and much faster than the cooling, so that the cooling sees the mean over the orbit. Averaging over all angular momenta of one energy replaces each atom's own orbit by the mean of its energy shell.

## 9.3 Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −6.27 | +0.00 | 3.3 × 10¹ | 0 |
| probe | +0.00 | +0.39 | 0 | 2.0 × 10⁰ |
| F = 1 repumper | +15.82 | +1.95 | 5.6 × 10² | 8.6 × 10⁰ |
| F = 2 repumper | −0.97 | −7.58 | 4.8 × 10⁰ | 2.9 × 10² |
<!-- end processes -->

*Table 9.3. The light shift and the rate at which each tone empties each clock state, at the optimum.*

The clock states are shifted by <!--v:shift_g1-->+8.6<!--/v--> kHz and <!--v:shift_g2-->−5.2<!--/v--> kHz by the tones. Photons are scattered from the dark state at <!--v:rate_g1-->6.0 × 10²<!--/v--> s⁻¹, mostly by the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->5.6 × 10²<!--/v--> s⁻¹).

## 9.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 9.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->38.5<!--/v--> MHz and r = <!--v:ratio-->0.2505<!--/v-->, against Δ/2π = <!--v:Delta_prev-->34.1<!--/v--> MHz and r = <!--v:ratio_prev-->0.2661<!--/v--> in chapter 8. After 10 ms a fraction <!--v:outside-->0.20<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.12<!--/v-->) and <!--v:outside_2-->|2,+2⟩<!--/v--> (<!--v:outside_2_pop-->0.05<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.7<!--/v--> percent, against <!--v:power_tol_prev-->0.1<!--/v--> percent in chapter 8, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 9.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 9.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 8 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 9.5 Cooling dynamics

The chapter reports the default initial temperature, 200/30 µK (radial/axial).

<!-- begin starts -->
| | 200/30 µK |
|---|---|
| initial ⟨n⟩ | 2.245 |
| Δ/2π (MHz) | 38.5 |
| δ_eff/2π (kHz) | +15.8 |
| Ω_c/2π (MHz) | 9.23 |
| probe ratio r | 0.2505 |
| narrow width γ₊/2π (kHz) | 84.14 |
| f_A (MHz), R | −975.0, 0.5000 |
| ⟨n⟩ after 10 ms | 8.12 × 10⁻² |
| stationary ⟨n⟩ | 7.40 × 10⁻² |
| fraction lost in 10 ms | 1.1 × 10⁻³ |
<!-- end starts -->

*Table 9.4. The optimum for the default start, radial/axial temperature.*

![Cooling dynamics](images/fig4_dynamics.png)

*Figure 9.4. (a) ⟨n⟩ against time from the default start at its optimum. (b) The populations P_n of the axial levels at 0, 0.3, 1, 3 and 10 ms.*

## 9.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 9.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak. The dash-dotted line is the spectrum of the second Λ system.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +79.5 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies at ν/2π = +555.0 kHz, +255.8 kHz from the red sideband at +299.2 kHz. It is 0.91 S₀ high and γ/2π = 79.1 kHz wide (full width at half maximum), 0.014 Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.01 S₀ at the red sideband, 8.7 × 10⁻⁴ S₀ at the blue sideband, a ratio of 7, and 6.6 × 10⁻⁵ S₀ at the carrier (e). The second Λ system, through |1′,+1⟩, has its own Fano profile: its narrow peak lies at ν/2π = +319.9 kHz, +20.7 kHz from the red sideband, 0.91 S₀ high and 53.7 kHz wide, with 0.55 S₀ at the red sideband and 1.1 × 10⁻³ S₀ at the blue sideband.
<!-- end fano -->

## 9.7 Cooling of each radial energy

<!-- begin orbits -->
![Cooling of the atoms of each radial energy](images/fig6_orbits.png)

*Figure 9.6. ⟨n⟩ after 10 ms of the atoms of each radial energy, against the largest distance from the axis that they reach, from each initial temperature at its own optimum.*

The radial motion carries every atom across the core many times during the cooling: an atom of radial energy E fills the area of the core that E reaches, and its cooling is that of the generator averaged over this area. At the default optimum, ⟨n⟩ after 10 ms is 2.38 × 10⁻¹ for the atoms that stay within 3.7 µm of the axis and 7.84 × 10⁻² for those that reach 17.3 µm. Averaged over the cloud it is 8.12 × 10⁻², against 2.52 × 10⁻¹ for the same atoms frozen at their thermal positions (chapter 8) at the same settings; the atoms whose radial energy exceeds that of the cut, a fraction 0.10 of the default cloud, are left out.
<!-- end orbits -->

## 9.8 Discussion

The radial motion averages the cooling over the core: an atom crosses the core many times during the 10 ms, so that its cooling is that of the region its radial energy reaches. Averaged over the cloud, ⟨n⟩ after 10 ms is <!--v:factor-->0.63<!--/v--> times the value of the frozen cloud of chapter 8, and optimizing again for the moving atoms gains a further factor of <!--v:gain-->1.73<!--/v-->; the field moves from <!--v:B_prev-->+0.059<!--/v--> G to <!--v:B-->−0.066<!--/v--> G, the optimum near zero field of the opposite sign. As in chapter 8, the optimum serves the atoms away from the axis: those that stay within <!--v:r_inner-->3.7<!--/v--> µm of the axis reach ⟨n⟩ = <!--v:n_inner-->2.38 × 10⁻¹<!--/v--> after 10 ms, and those that reach <!--v:r_outer-->17.3<!--/v--> µm reach <!--v:n_outer-->7.84 × 10⁻²<!--/v-->. The inhomogeneous intensity of the guided mode remains the limit, which chapter 12 addresses with a second radio-frequency tone. Chapter 10 unravels this model into single-atom trajectories, with the radial recoil of every spontaneous photon.

The derivations are given in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 09_radial_motion
python run.py      # results/*.json for the default start; below 0.5 GB per process; needs the results of chapter 8
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
