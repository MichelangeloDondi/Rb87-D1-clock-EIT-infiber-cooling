# 8. Frozen three-dimensional cloud

Up to chapter 7 every atom sits on the fiber axis. A thermal cloud fills the core: at 200 µK radially, its atoms reach a large fraction of the core radius, where the lattice is shallower and the cooling beams are weaker. This chapter freezes the atoms at thermal radial positions and optimizes the settings for the whole cloud. An atom at the distance r from the axis sees the LP01 intensity profile p(r) in every beam: its lattice site is p(r) times as deep, its axial frequency and Lamb–Dicke parameter change accordingly, the Stark shifts scale with p(r), and the Rabi frequency of every cooling tone with p(r)^{1/2}, while the laser frequencies stay those set on the axis ([`core/cloud.py`](../core/cloud.py)).

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*Figure 8.1. The optimum of Table 8.1. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the atoms of the cloud; an excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** Averaged over the frozen cloud, the axial motion cools from ⟨n⟩ = <!--v:nstart-->2.576<!--/v--> to <!--v:n10-->1.29 × 10⁻¹<!--/v--> in 10 ms, <!--v:factor-->25<!--/v--> times the value of chapter 7 on the axis, and the axial ground level then holds a fraction <!--v:P0-->0.9116<!--/v--> of the atoms. The optimum of chapter 7 gives <!--v:n10_previous_config-->1.19 × 10⁰<!--/v--> for the cloud, and re-optimizing gains a factor of <!--v:gain-->9.2<!--/v-->. The optimum lies at B = <!--v:B-->+0.059<!--/v--> G, against <!--v:B_prev-->+0.059<!--/v--> G in chapter 7. At the optimum the backward beam is shifted by f_A = <!--v:aom-->−975.0<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the modulator runs at f_EOM = <!--v:eom-->7809.7<!--/v--> MHz with the index β = <!--v:beta-->1.097<!--/v-->.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 2.576 |
| detuning of the control Δ/2π | 34.1 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +12.2 kHz, +26.8 kHz |
| control: Ω_c/2π | 8.91 MHz |
| probe: Ω_p/2π | 2.370 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.2661, 2.0500 |
| magnetic field along the fiber axis B | +0.059 G |
| acousto-optic modulator, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −975.0 MHz, 487.5 MHz, −1, held |
| back-reflection R, a setting of at most 0.5 | 0.5000, at this bound, held |
| electro-optic modulator: f_EOM, index β | 7809.7 MHz, 1.0968 |
| forward power at the atoms | 0.318 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1825.7 MHz, −124.3 MHz |
| ⟨n⟩ after 10 ms | 1.29 × 10⁻¹ |
| population of the axial ground level after 10 ms | 0.9116 |
| stationary ⟨n⟩ | 1.17 × 10⁻¹ |
<!-- end optimum -->

*Table 8.1. The optimum for the cloud, and the settings of the apparatus that realize it.*

## 8.1 Parameters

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
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | the light shifts and Rabi frequencies vary across the cloud |
| radial motion | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 9 |
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 10 |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 8.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 8.2 Cloud model

The atoms are distributed in r as in thermal equilibrium in the radial potential of the lattice, Eq. (1) of [`core/cloud.py`](../core/cloud.py), and the average is a Gauss–Legendre quadrature over six radii. The cloud is cut where the local depth falls to a tenth of its value on the axis, since a site that shallow holds only a few axial levels; the atoms beyond the cut are reported and left out of the average. The radial motion is frozen here, and chapter 9 adds it.

## 8.3 Clock-state light shifts and scattering

<!-- begin processes -->
| tone | light shift of \\|1,−1⟩/2π (kHz) | light shift of \\|2,+1⟩/2π (kHz) | rate out of \\|1,−1⟩ (s⁻¹) | rate out of \\|2,+1⟩ (s⁻¹) |
|---|---|---|---|---|
| control | −5.83 | +0.00 | 3.1 × 10¹ | 0 |
| probe | +0.00 | +0.41 | 0 | 2.1 × 10⁰ |
| F = 1 repumper | +16.69 | +2.05 | 6.0 × 10² | 9.0 × 10⁰ |
| F = 2 repumper | −0.90 | −7.02 | 4.4 × 10⁰ | 2.7 × 10² |
<!-- end processes -->

*Table 8.3. The light shift and the rate at which each tone empties each clock state, at the optimum.*

The clock states are shifted by <!--v:shift_g1-->+10.0<!--/v--> kHz and <!--v:shift_g2-->−4.6<!--/v--> kHz by the tones. Photons are scattered from the dark state at <!--v:rate_g1-->6.3 × 10²<!--/v--> s⁻¹, mostly by the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->6.0 × 10²<!--/v--> s⁻¹).

## 8.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 8.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning; white lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->34.1<!--/v--> MHz and r = <!--v:ratio-->0.2661<!--/v-->, against Δ/2π = <!--v:Delta_prev-->45.4<!--/v--> MHz and r = <!--v:ratio_prev-->0.0689<!--/v--> in chapter 7. After 10 ms a fraction <!--v:outside-->0.18<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.11<!--/v-->) and <!--v:outside_2-->|2,−2⟩<!--/v--> (<!--v:outside_2_pop-->0.02<!--/v-->). A common change of the powers of the control and the probe by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.1<!--/v--> percent, against <!--v:power_tol_prev-->2.2<!--/v--> percent in chapter 7, and over ±12 kHz around the optimum in δ_eff it rises by at most <!--v:delta_flat-->20<!--/v--> percent (Fig. 8.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 8.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 7 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

## 8.5 Cooling dynamics

The chapter reports the default initial temperature, 200/30 µK (radial/axial).

<!-- begin starts -->
| | 200/30 µK |
|---|---|
| initial ⟨n⟩ | 2.576 |
| Δ/2π (MHz) | 34.1 |
| δ_eff/2π (kHz) | +26.8 |
| Ω_c/2π (MHz) | 8.91 |
| probe ratio r | 0.2661 |
| narrow width γ₊/2π (kHz) | 99.68 |
| f_A (MHz), R | −975.0, 0.5000 |
| ⟨n⟩ after 10 ms | 1.29 × 10⁻¹ |
| stationary ⟨n⟩ | 1.17 × 10⁻¹ |
| fraction lost in 10 ms | 8.4 × 10⁻³ |
<!-- end starts -->

*Table 8.4. The optimum for the default start, radial/axial temperature.*

![Cooling dynamics](images/fig4_dynamics.png)

*Figure 8.4. (a) ⟨n⟩ against time from the default start at its optimum. (b) The populations P_n of the axial levels at 0, 0.3, 1, 3 and 10 ms.*

## 8.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 8.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak. The dash-dotted line is the spectrum of the second Λ system.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +62.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies at ν/2π = +568.6 kHz, +269.4 kHz from the red sideband at +299.2 kHz. It is 0.92 S₀ high and γ/2π = 92.9 kHz wide (full width at half maximum), 0.016 Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.01 S₀ at the red sideband, 9.8 × 10⁻⁴ S₀ at the blue sideband, a ratio of 8, and 5.6 × 10⁻⁵ S₀ at the carrier (e). The second Λ system, through |1′,+1⟩, has its own Fano profile: its narrow peak lies at ν/2π = +498.0 kHz, +198.8 kHz from the red sideband, 0.92 S₀ high and 62.9 kHz wide, with 0.01 S₀ at the red sideband and 2.1 × 10⁻³ S₀ at the blue sideband.
<!-- end fano -->

## 8.7 Cooling across the core

<!-- begin sites -->
![Cooling across the fiber core](images/fig6_sites.png)

*Figure 8.6. (a) ⟨n⟩ after 10 ms from the default initial temperature at the default optimum, for an atom frozen at the distance r from the axis; the dotted line is the cut of the cloud, where the local depth falls to a tenth of its value on the axis. (b) The thermal radial distribution of the three initial temperatures, Eq. (1) of [`core/cloud.py`](../core/cloud.py).*

An atom off the axis sees a shallower site, with a lower axial frequency and a larger Lamb–Dicke parameter, and weaker cooling beams, while the laser frequencies stay those set on the axis: the narrow resonance moves away from the red sideband. At the default optimum, ⟨n⟩ after 10 ms is 1.60 × 10⁻¹ on the axis, doubles at r = 18.1 µm, and reaches 1.25 × 10⁰ at r = 20.0 µm, where the intensity is 0.10 of its value on the axis. The cloud of the default initial temperature has a fraction 0.15 of its atoms beyond the cut at 20.0 µm (0.03 for the colder and 0.28 for the hotter cloud), which the average leaves out. Averaged over the cloud, ⟨n⟩ after 10 ms is 1.29 × 10⁻¹, 0.81 times its value on the axis.
<!-- end sites -->

## 8.8 Discussion

Freezing the atoms across the core exposes how strongly the cooling depends on the local intensity: the narrow resonance is set for the axial frequency on the axis, and moves away from the red sideband as the lattice and the cooling beams weaken off the axis. Re-optimizing for the cloud gains a factor of <!--v:gain-->9.2<!--/v-->. The optimum places the narrow resonance of an atom on the axis <!--v:eps-->284<!--/v--> kHz above its red sideband: the light shift falls in proportion to the local intensity and the axial frequency only as its square root, so that the resonance meets the red sideband of the atoms away from the axis, where most of the cloud lies. An atom on the axis then reaches ⟨n⟩ = <!--v:n_axis-->1.60 × 10⁻¹<!--/v--> after 10 ms, against <!--v:n10_prev-->5.17 × 10⁻³<!--/v--> at the optimum of chapter 7. The search also moves the probe ratio from <!--v:ratio_prev-->0.0689<!--/v--> to <!--v:ratio-->0.2661<!--/v--> and the detuning from <!--v:Delta_prev-->45.4<!--/v--> MHz to <!--v:Delta-->34.1<!--/v--> MHz. The frozen cloud is the pessimistic limit, since each atom stays where it is. Chapter 9 adds the radial motion, which carries every atom across the core during the cooling.

The derivations are given in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 08_cloud
python run.py      # results/*.json for the default start; below 0.5 GB per process; needs the results of chapter 7
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
