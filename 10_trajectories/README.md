# 10. Quantum trajectories

Chapter 9 describes a moving atom by its mean axial occupation alone, which relaxes at every instant as that of an atom at rest at its present radius would. This chapter follows each atom with its full state, internal and axial, along its classical radial orbit: the master equation of the site where the atom is, unraveled into quantum trajectories in which each spontaneous photon is a quantum jump ([`core/trajectories.py`](../core/trajectories.py)). The trajectories test the quasi-static description of chapter 9, and they add the transverse recoil of the photons, which heats the radial motion.

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*Figure 10.1. The optimum of Table 10.1. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the modulators stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the trajectories of the cloud; an excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. (b–e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement; the distances of the virtual levels from the sublevels are the detunings of the table, and a tag at the edge of a panel names a virtual level beyond it.*

**Result.** Followed as quantum trajectories, the cloud cools from ⟨n⟩ = <!--v:nstart-->2.217<!--/v--> to <!--v:n10-->(1.454 ± 0.029) × 10⁻²<!--/v--> in 10 ms at the optimum, the mean of <!--v:count-->100048<!--/v--> trajectories with its standard error, and the axial ground level then holds a fraction <!--v:P0-->0.9875<!--/v--> of the atoms. At the optimum of chapter 9<!--v:kept-->, which is also the optimum of this chapter,<!--/v--> a separate run of <!--v:previous_count-->40048<!--/v--> trajectories gives <!--v:n10_with-->(1.444 ± 0.045) × 10⁻²<!--/v-->, where the quasi-static description of that chapter gives <!--v:n10_qs-->2.12 × 10⁻²<!--/v-->, <!--v:qs_excess-->47<!--/v--> percent more (Sect. 10.3). The cloud is still cooling after 10 ms, and reaches <!--v:n20-->(1.312 ± 0.026) × 10⁻²<!--/v--> after 20 ms (Sect. 10.4). At the optimum the backward beam is shifted by f_A = <!--v:aom-->−975.0<!--/v--> MHz and carries R = <!--v:R-->0.5<!--/v--> of the forward power; the modulator runs at f_EOM = <!--v:eom-->7809.7<!--/v--> MHz with the index β = <!--v:beta-->0.452<!--/v-->.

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
| ⟨n⟩ after 10 ms | (1.454 ± 0.029) × 10⁻² |
| population of the axial ground level after 10 ms | 0.9875 |
| ⟨n⟩ after 20 ms, and its mean over 15 to 20 ms | (1.312 ± 0.026) × 10⁻², (1.334 ± 0.013) × 10⁻² |
<!-- end optimum -->

*Table 10.1. The optimum of the trajectories, and the settings of the apparatus that realize it.*

## 10.1 Parameters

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
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | the state of each atom evolves with the fields of the site where the atom is; the axial levels keep their index, and a level that the site no longer binds is loss |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | trajectories of single atoms, and the radial heating by the transverse recoil |
<!-- end parameters -->

*Table 10.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 10.2 Trajectories along the orbits

The state of an atom is a vector in one block of the master equation of chapter 8 at the radius of the atom: the internal sublevels of the block times the axial levels of the site. The generators are computed at radii <!--v:spacing-->0.16<!--/v--> µm apart, from the axis through the cut of the cloud at <!--v:cut-->20.0<!--/v--> µm to the wall of the core at <!--v:wall-->24.5<!--/v--> µm, and an atom uses that of the radius nearest to it. Between two spontaneous photons the state evolves under the non-Hermitian Hamiltonian H − iK/2 of its block, K being the sum of the products L†L of the jump operators, and its squared norm decays at the emission rate. When the squared norm falls to a random number drawn at the previous photon, a photon is emitted: its channel, the decay into one ground sublevel with one direction of emission, is drawn with its probability, and the state jumps to the normalized result, which carries the axial recoil of the photon. A recoil above the bound axial levels of the site removes the atom, as in the master equation (Appendix A). Each atom starts in |1,−1⟩, with an axial level drawn from the thermal distribution of its starting site at the axial temperature of the start.

The radial motion is classical. Each atom of chapter 9, a thermal orbit with one of its starting phases, moves in the radial potential U(1 − p(r)), integrated by the velocity Verlet method in steps of <!--v:step-->1<!--/v--> µs. An emitted photon kicks the atom by ħk√(1 − u²) across the axis in a random direction, u being the cosine of its direction of emission on the fiber axis; on average the kick adds E_R(1 − u²) to the radial energy, with E_R = h²/(2mλ²) = <!--v:E_R-->0.174<!--/v--> µK the recoil energy of a 795 nm photon (Appendix B). An atom that reaches the wall of the core is lost on it, and an atom that enters a site binding fewer axial levels than it occupies leaves the trap with the probability of the levels above.

The ⟨n⟩ of one trajectory is near zero most of the time and near one for a while after a photon has heated it, so that its standard deviation over the trajectories is about <!--v:spread-->6<!--/v--> times its mean (Sect. 10.6): a standard error of two percent of ⟨n⟩ takes about <!--v:count_2pct-->1 × 10⁵<!--/v--> trajectories. The trajectories are shared among the atoms of the cloud in proportion to their weights, and ⟨n⟩ of the cloud is the stratified mean over the atoms still trapped, with its standard error (Appendix C). The random numbers of a trajectory depend on its index and on the run alone, so that the same atom with and without the radial recoil, or at neighboring settings of the search, draws the same numbers, and the standard error of a difference is taken from the differences of the paired trajectories.

## 10.3 The quasi-static description tested

<!-- begin check -->
![The quasi-static description tested](images/fig2_check.png)

*Figure 10.2. The quasi-static description of chapter 9 tested. (a) ⟨n⟩ against time of 10000 trajectories of an atom at rest at r = 0.0 µm (solid) and at r = 11.9 µm (dash-dotted), with their standard errors (bands), and the master equation of chapter 8 at the same distances from the axis (dotted). (b) ⟨n⟩ of the cloud at the optimum of chapter 9: the quasi-static description of that chapter (dashed), and 40048 trajectories without and with the radial recoil (bands). (c) ⟨n⟩ after 10 ms of the atoms of each orbit at that optimum, against the largest distance of the orbit from the axis: quasi-static (open circles), and the trajectories without and with the radial recoil, with their standard errors.*

The trajectories of an atom at rest reproduce the master equation of chapter 8 at its distance from the axis: after 10 ms they give (2.420 ± 0.090) × 10⁻² on the axis and (1.650 ± 0.042) × 10⁻¹ at r = 11.9 µm, 1.4 and 0.2 standard errors from the master equation, and along the whole curve they stay within 2.1 standard errors of it (a). At the optimum of chapter 9, the trajectories without the radial recoil follow the atoms of that chapter with the full state of each atom instead of its ⟨n⟩ alone. They give ⟨n⟩ after 10 ms = (1.477 ± 0.047) × 10⁻² for the cloud, where the quasi-static description gives 2.12 × 10⁻², 43 percent more, while after 1 ms it gives 7 percent less (b). The quasi-static description therefore overestimates ⟨n⟩ by far more than the two percent to which the chapters converge their results, and this chapter keeps the explicit trajectories. The radial recoil, which chapter 9 neglects, changes ⟨n⟩ after 10 ms by (−3.1 ± 5.8) × 10⁻⁴, and its mean over 15 to 20 ms by (−1.8 ± 2.1) × 10⁻⁴ (b, c).
<!-- end check -->

## 10.4 Optimum

![Optimization map](images/fig3_map.png)

*Figure 10.3. (a) ⟨n⟩ after 10 ms of <!--v:map_count-->4096<!--/v--> trajectories at each point of a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning. (b) The same points against the quasi-static description of chapter 9 at the same settings, with their standard errors, and the line of equal values (dashed).*

The search is a compass search from the optimum of chapter 9 over the detuning, the probe ratio, ε, δ_eff and the field, with the acousto-optic shift and the back-reflection held. Its steps are the spacings of the map in Δ and r, over which the quasi-static ⟨n⟩ of chapter 9 rises by <!--v:qs_step_low-->8<!--/v--> to <!--v:qs_step_high-->29<!--/v--> percent around its optimum (Fig. 9.2); <!--v:step_eps-->20<!--/v--> kHz in ε and δ_eff; and <!--v:step_B-->0.02<!--/v--> G in the field, which moves the two-photon resonance of the second Λ system against that of the clock pair by <!--v:step_B_kHz-->28<!--/v--> kHz, <!--v:step_B_width-->0.52<!--/v--> times the width of the narrow resonance at the optimum of chapter 9. At each iteration the center and its ten neighbors, one step up and one step down in each coordinate, are each evaluated with the same <!--v:search_count-->20000<!--/v--> trajectories. The best neighbor becomes the center if it lowers ⟨n⟩ after 10 ms by more than <!--v:significance-->2.5<!--/v--> standard errors of the difference, about <!--v:resolution-->15<!--/v--> percent; otherwise the search ends, because a smaller step would change ⟨n⟩ by less than this resolution. <!--v:search_outcome-->The search ended at its first iteration, after 11 evaluations: every neighbor of the optimum of chapter 9 raises ⟨n⟩ after 10 ms, by 1.6 to 6.2 standard errors of the difference, and that optimum is the optimum of this chapter (Fig. 10.4b).<!--/v--> Over the <!--v:map_points-->49<!--/v--> points of the map the trajectories give between <!--v:map_low-->0.56<!--/v--> and <!--v:map_high-->0.96<!--/v--> times the quasi-static value, and <!--v:map_center-->0.62<!--/v--> times at the optimum<!--v:map_lowest-->, where both are lowest<!--/v--> (Fig. 10.3b).

![Cooling at the optimum](images/fig4_optimum.png)

*Figure 10.4. (a) ⟨n⟩ against time at the optimum, the mean of <!--v:count-->100048<!--/v--> trajectories with its standard error (band), and its mean over the last 5 ms (dotted); at the optimum of chapter 9, the trajectories (dash-dotted, with band) and the quasi-static description of that chapter (dashed). (b) The change of ⟨n⟩ after 10 ms one step up and one step down in each coordinate of the search, from its last center, with the standard errors of the differences.*

The cloud is still cooling after 10 ms: after 20 ms ⟨n⟩ = <!--v:n20-->(1.312 ± 0.026) × 10⁻²<!--/v-->, and its mean over <!--v:late_from-->15<!--/v--> to <!--v:late_to-->20<!--/v--> ms differs from its value after 10 ms by <!--v:late_change-->−6.8 ± 2.0<!--/v--> percent (Fig. 10.4a). The trajectories therefore give no stationary value within 20 ms, and the chapter keeps ⟨n⟩ after 10 ms as its figure of merit. In 20 ms a fraction <!--v:lost_20ms-->8.4 × 10⁻³<!--/v--> of the atoms is lost, <!--v:wall_20ms-->6.1 × 10⁻³<!--/v--> on the wall of the core.

## 10.5 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 10.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak. The dash-dotted line is the spectrum of the second Λ system.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +53.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies at ν/2π = +373.8 kHz, +74.6 kHz from the red sideband at +299.2 kHz. It is 0.91 S₀ high and γ/2π = 53.2 kHz wide (full width at half maximum), 9.2 × 10⁻³ Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.07 S₀ at the red sideband, 1.3 × 10⁻³ S₀ at the blue sideband, a ratio of 53, and 6.6 × 10⁻⁵ S₀ at the carrier (e). The second Λ system, through |1′,+1⟩, has its own Fano profile: its narrow peak lies at ν/2π = +350.5 kHz, +51.3 kHz from the red sideband, 0.90 S₀ high and 35.8 kHz wide, with 0.06 S₀ at the red sideband and 2.3 × 10⁻³ S₀ at the blue sideband.
<!-- end fano -->

## 10.6 Trajectories at the optimum

<!-- begin trajectories -->
![The trajectories at the optimum](images/fig6_trajectories.png)

*Figure 10.6. The trajectories at the optimum. (a) ⟨n⟩ against time of 6 single trajectories of the most populated atom of the cloud (gray), and of the cloud, the mean of 100048 trajectories with its standard error (band). (b) The distribution of the number of spontaneous photons that an atom scatters in 10 ms, over the cloud. (c) The mean radial energy gained since the start by the atoms still trapped, with its standard error (band), and the mean sum of the recoil energies E_R(1 − u²) of the photons they emitted (dashed).*

A single atom does not relax smoothly: each spontaneous photon moves it between the axial levels, and its ⟨n⟩ jumps and relaxes again in the dark state (a). Most of the time a trajectory is in the axial ground level, and the mean of the cloud comes from the few atoms that a recent photon has heated; the standard deviation of ⟨n⟩ over the trajectories is therefore several times its mean, and the standard error of the cloud falls only as the inverse square root of their number. An atom scatters 19 photons in 10 ms on average, and a fraction 0.11 of the atoms scatters none (b). The transverse recoil of the photons raises the mean radial energy of the atoms still trapped by (1.781 ± 0.080) µK in 10 ms (c), 0.9 percent of the radial temperature of 200 µK, so that the radial heating is slow during the cooling; the recoil energies E_R(1 − u²) of their photons sum to 2.19 µK on average. After 10 ms a fraction 0.9875 of the atoms is in the axial ground level, and a fraction 5.7 × 10⁻³ has been lost: 3.5 × 10⁻³ on the wall of the core, 6.7 × 10⁻⁴ by a recoil above the bound levels of its site, and 1.6 × 10⁻³ on entering a site that binds fewer levels than the atom occupies.
<!-- end trajectories -->

## 10.7 Discussion

Followed with the full state of each atom, the cloud at the optimum of chapter 9 cools further than the quasi-static description of that chapter predicts, whose ⟨n⟩ after 10 ms is <!--v:qs_excess-->47<!--/v--> percent higher. The trajectories of an atom at rest reproduce the master equation of chapter 8 (Sect. 10.3), so that the difference belongs to the quasi-static description: it keeps only ⟨n⟩ of a moving atom, which relaxes at each instant as that of an atom at rest at the same radius would, and it discards the axial distribution and the internal state that the atom carries from one region of the core into the next. The difference comes from the orbits that reach the weakly lit edge of the cloud (Fig. 10.2c), where the quasi-static description lets ⟨n⟩ relax toward the high stationary value of the site, while the trajectories carry the axial distribution and the internal state in which the atom arrives. <!--v:discussion_optimum-->The quasi-static description misjudges ⟨n⟩, which the trajectories put at 0.56 to 0.96 times its value over the map, but, within the resolution of the search, not the settings that minimize it: every neighbor of the optimum of chapter 9 in the search raises ⟨n⟩ after 10 ms, and the trajectories of the map are lowest at the same settings (Sect. 10.4).<!--/v--> The transverse recoil of the photons heats the radial motion by <!--v:heating-->(1.781 ± 0.080) µK<!--/v--> in 10 ms, from a radial temperature of <!--v:T_radial-->200<!--/v--> µK, and changes ⟨n⟩ after 10 ms by <!--v:recoil-->(−3.1 ± 5.8) × 10⁻⁴<!--/v-->, <!--v:recoil_z-->0.5<!--/v--> standard errors from zero. Since the cloud is still cooling after 20 ms, a longer cooling time lowers ⟨n⟩ further. The inhomogeneous intensity of the guided mode, which leaves the atoms on the axis and near the edge of the cloud with a higher stationary ⟨n⟩ than those in between (Fig. 9.6a), remains the limit; chapter 14 addresses it with a second radio-frequency tone.

The derivations are given in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 10_trajectories
python run.py      # results/*.json; up to 0.8 GB per process; needs the results of chapter 9
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
