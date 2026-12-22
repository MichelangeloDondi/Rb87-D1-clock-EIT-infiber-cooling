# 10. Quantum trajectories

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [11. The D2 line →](../11_d2_line/README.md)
<!-- end nav -->

Chapter 9 describes a moving atom by its ⟨n⟩ alone, which relaxes as that of an atom at rest at its present radius. Here each atom is a quantum trajectory of its internal and axial state. Each photon is a jump with its axial and transverse recoil. The radial force follows the atom's own axial state. An atom entering a site that binds fewer levels than it occupies is lost. At its optimum, chapter 9 gives an ⟨n⟩ after 10 ms <!--v:qs_excess_main-->68 ± 3<!--/v--> percent above that of the <!--v:count-->99993<!--/v--> trajectories of this chapter ([comparison](#validation-of-the-quasi-static-approximation)). The transverse recoil changes it by <!--v:recoil-->(−1.1 ± 7.0) × 10⁻⁴<!--/v-->. This is <!--v:recoil_z-->0.2<!--/v--> standard errors from zero. For a weak probe and one coupling for all atoms, the ratio of the areas of the first red and blue sidebands gives ⟨n⟩ in the Lamb–Dicke regime ([sideband thermometry](../../docs/THERMOMETRY.md)). The ground-level population is at least 1 − ⟨n⟩.

<!-- begin result -->
This chapter runs 99993 quantum trajectories from the initial temperature of 200/30 µK at the optimum of chapter 9. Their mean axial occupation ⟨n⟩ falls from 2.498 to (1.751 ± 0.036) × 10⁻² in 10 ms, and 99 percent of the atoms end in the axial ground level. A separate run of 40008 trajectories at the same settings gives (1.710 ± 0.049) × 10⁻². The quasi-static description of chapter 9 gives 2.9 × 10⁻² (Table 10.1), and this chapter replaces it.
<!-- end result -->

<!-- begin summary -->
| | optimum of chapters 9 and 10 |
|---|---|
| ⟨n⟩ after 10 ms, quasi-static description of chapter 9 | 2.9 × 10⁻² |
| ⟨n⟩ after 10 ms, 99993 quantum trajectories | (1.751 ± 0.036) × 10⁻² |
| detuning of the control Δ/2π | 37.6 MHz |
| two-photon detuning of the tones δ/2π | +5.5 kHz |
| axial magnetic field B | +55 mG |
| EOM: frequency f_EOM, index β | 7791 MHz, 0.532 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −956 MHz, 478 MHz |
| back-reflection R | 0.50 |
| forward power at the atoms | 0.141 µW |
<!-- end summary -->

*Table 10.1. ⟨n⟩ after 10 ms and the settings of chapters 9 and 10 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩. ⟨n⟩ is the mean over the atoms still trapped, for the trajectories with its standard error.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Validation of the quasi-static approximation](#validation-of-the-quasi-static-approximation) · [Optimum, map and cooling beyond 10 ms](#optimum-map-and-cooling-beyond-10-ms) · [Fano profile](#fano-profile) · [Trajectories at the optimum](#trajectories-at-the-optimum)
<!-- end contents -->

## Model and parameters

### Trajectories along the orbits

Chapter 9 describes a moving atom by its mean axial occupation alone, which relaxes at every instant as that of an atom at rest at its present radius would. This chapter follows each atom with its full state along its classical radial orbit. The state is internal and axial. The master equation of the site of the atom is unraveled into quantum trajectories, in which each spontaneous photon is a quantum jump ([`core/trajectories.py`](../../core/trajectories.py)). The trajectories test the quasi-static description of chapter 9. They add the transverse recoil of the photons, which heats the radial motion.

The state of an atom is a vector in one block of the master equation of chapter 8 at the radius of the atom. It spans the internal sublevels of the block times the axial levels of the site. The generators are computed at radii <!--v:spacing-->0.16<!--/v--> µm apart. They run from the axis through the cut of the cloud at <!--v:cut-->20.0<!--/v--> µm to the wall of the core at <!--v:wall-->24.5<!--/v--> µm. An atom uses the generator of the radius nearest to it. Between two spontaneous photons the state ψ evolves under the non-Hermitian Hamiltonian H − iK/2 of its block,

```math
\frac{d\psi}{dt} = -i\left(H - iK/2\right)\psi, \qquad K = \sum L^\dagger L. \qquad (1)
```

Here K is the sum of the products L†L of the jump operators. The squared norm of the state decays at the emission rate. When the squared norm falls to a random number drawn at the previous photon, a photon is emitted. Its channel is drawn with its probability. The channel is the decay into one ground sublevel with one direction of emission. The state jumps to the normalized result, which carries the axial recoil of the photon. A recoil above the bound axial levels of the site removes the atom, as in the master equation ([Appendix A](APPENDIX.md)). Each atom starts in |1,−1⟩, with an axial level drawn from the thermal distribution of its starting site at the initial axial temperature.

The radial motion is classical. Each atom of chapter 9 is a thermal orbit with one of its starting phases. It moves under the radial force of [Eq. (3) of chapter 9](../09_radial_motion/README.md#the-dressed-states-along-an-orbit),

```math
F(r) = -V'(r)\left[1 - \langle\psi|\sin^2(k_t z)|\psi\rangle\right]. \qquad (2)
```

The force is taken in the axial state ψ of its own trajectory. The motion is integrated by the velocity Verlet method in steps of <!--v:step-->1<!--/v--> µs. The atoms of the cloud are those of chapter 9. They are the radially bound atoms whose orbits stay inside the cut of the cloud ([Appendix 8B](../08_cloud/APPENDIX.md#b-thermal-distribution-and-quadrature)). Every fraction of atoms lost in this chapter is a fraction of these atoms. An emitted photon kicks the atom by ħk√(1 − u²) across the axis in a random direction, u being the cosine of its direction of emission on the fiber axis. On average the kick adds E_R(1 − u²) to the radial energy. Here E_R is the recoil energy of a 795 nm photon ([Appendix B](APPENDIX.md)),

```math
E_R = \frac{h^2}{2m\lambda^2}, \qquad (3)
```

with E_R/k_B = <!--v:E_R-->0.174<!--/v--> µK. An atom that reaches the wall of the core is lost on it. An atom that enters a site binding fewer axial levels than it occupies leaves the trap with the probability of the levels above ([Appendix C](APPENDIX.md)).

The ⟨n⟩ of one trajectory is near zero most of the time and near one for a while after a photon has heated it. Its standard deviation over the trajectories is therefore about <!--v:spread-->6<!--/v--> times its mean ([Trajectories at the optimum](#trajectories-at-the-optimum)). A standard error of two percent of ⟨n⟩ takes about <!--v:count_2pct-->1 × 10⁵<!--/v--> trajectories. The trajectories are shared among the atoms of the cloud in proportion to their weights. The ⟨n⟩ of the cloud is the stratified mean over the atoms still trapped, with its standard error ([Appendix D](APPENDIX.md)). The random numbers of a trajectory depend only on its index and on a seed, which the runs that are compared share. The same atom with and without the radial recoil thus draws the same numbers, and so does the atom at neighboring settings of the search. The standard error of a difference is taken from the differences of the paired trajectories.

### Quantum jumps, recoil and survival

The trajectories unravel the master equation into quantum jumps ([Appendix A](APPENDIX.md)), and their physics is that of the dressed states. Between photons the state evolves under H − iK/2 (Eq. (1)). Its eigenstates in the Λ system are the dressed states of [Sect. T.5](../../theory/dark_states.md#t5-dressed-states-and-the-autlertownes-doublet), with complex energies carrying their widths. The table gives the decay rate of each dressed state.

| dressed state | decay rate |
|---|---|
| narrow | γ₊ |
| broad | γ₋ |
| dark \|D⟩ | zero at two-photon resonance in the three-level atom, small but finite in the D1 manifold ([Sect. T.26](../../theory/four_paths.md#t26-no-exact-dark-state)) |

A photon takes the atom from one manifold of the dressed atom ([Sect. T.5](../../theory/dark_states.md#t5-dressed-states-and-the-autlertownes-doublet)) to the next lower one. The recoil is exp[−iηu(a + a†)] for a photon emitted with the cosine u on the axis (Eq. (T.18)). A trajectory is thus the radiative cascade of one atom, read photon by photon. The mean of many obeys the master equation ([Fig. 10.2](#validation-of-the-quasi-static-approximation)).

In the Λ system of the probe and the control an atom in |D, n⟩ couples to the light only through its motion ([Eq. (T.21)](../../theory/motion.md#t8-the-coupling-of-the-dark-state-to-the-motion)). The red and the blue sideband excite it into the narrow state at the rates of the table.

| sideband | rate | quanta of the axial motion |
|---|---|---|
| red | nA₋ | one less |
| blue | (n + 1)A₊ | one more |

The narrow state is mostly |B⟩ ≃ |g₂⟩. From it the atom returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩ ([Sect. T.11](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). Each quantum removed therefore costs several photons. The other tones also excite the clock states through the couplings that the master equation eliminates. The rates are those of [Fig. 9.7](../09_radial_motion/README.md#clock-state-light-shifts-and-scattering) at the optimum of chapter 9. A dark atom therefore also scatters photons without a sideband excitation. A trajectory stays dark in its axial ground level for long stretches, and its ⟨n⟩ jumps at a heating photon ([Fig. 10.6](#trajectories-at-the-optimum)).

Each emitted photon kicks the atom by ħku along the axis. In the Lamb–Dicke regime the kick raises or lowers n with the probabilities (ηu)²(n + 1) and (ηu)²n. It adds η²⟨u²⟩ quanta on average. The table below gives ⟨u²⟩ for a σ and a π photon. The photons scattered after a sideband excitation add this heating at a higher order in η than the rates of Eq. (T.22). The photons that the eliminated couplings scatter from the clock states add it at their own rate. This rate is at the same order as the rates of Eq. (T.22). The trajectories apply the exact recoil operator of the site to every photon. The same photon kicks the atom across the axis by ħk√(1 − u²) in a uniform azimuth, while the absorbed photons of the guided beams carry momentum along the axis only. The transverse kicks add to the radial velocity as a random walk. Each raises the radial energy by E_R(1 − u²) on average, which the table gives for each photon ([Appendix B](APPENDIX.md)).

| emitted photon | ⟨u²⟩ | mean radial energy of its transverse kick |
|---|---|---|
| σ | 2/5 | 3E_R/5 |
| π | 1/5 | 4E_R/5 |

Nothing cools the radial motion (Sect. T.9). This heating therefore accumulates. Each kick is far below the thermal radial energy (Fig. 10.6).

The trajectories hold the joint state of the internal sublevels, the axial levels and the radius. The quasi-static description of [chapter 9](../09_radial_motion/README.md#the-dressed-states-along-an-orbit) reduces it to ⟨n⟩ at each radius. An atom cooled into |D, 0⟩ in the region of best cooling reaches the weakly lit edge still dark and in its axial ground level. It leaves this state only through a photon, which the weak light there makes rare. Its photons, heating and kicks come where the light excites it. Its force is Eq. (3) of chapter 9 with its own axial state, which changes at each photon. These correlations are the first of three parts of the difference between the two descriptions (Fig. 10.2).

⟨n⟩ of the cloud is the mean over the atoms still trapped, and the survival is the fraction of the atoms of the cloud that they form ([which atoms](../../docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). The trajectories count an atom as lost when they lose it ([Appendix C](APPENDIX.md)). The survival is not a loading efficiency, since the model follows neither the molasses nor the transport.

In the experiment axial motional sideband spectroscopy tests these predictions. The table relates the ratio of the red to the blue sideband and the population P₀ of the axial ground level to ⟨n⟩. The ratio assumes a weak probe and one coupling for all atoms. Across the core the coupling varies with the radius ([sideband thermometry](../../docs/THERMOMETRY.md)).

| quantity | in terms of ⟨n⟩ | distribution of the levels |
|---|---|---|
| ratio of the red to the blue sideband, in the Lamb–Dicke regime | ⟨n⟩/(⟨n⟩ + 1) | any |
| population P₀ of the axial ground level | 1/(1 + ⟨n⟩) | thermal |
| population P₀ of the axial ground level | at least 1 − ⟨n⟩ | any |

The number of atoms still trapped after the same time with and without the cooling light measures the loss. The selective loss of hot atoms also lowers ⟨n⟩ of the remaining atoms. With the initial distribution known, the measured loss bounds this effect ([measurements](../../docs/MEASUREMENT.md#selective-loss-and-the-axial-occupation)).

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 10.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 10.3](#optimum-map-and-cooling-beyond-10-ms), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels. The clock pair runs through |2′,0⟩ and |1′,0⟩ (vermilion). The second pair runs through |2′,+1⟩ and |1′,+1⟩ (purple). Each system has the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures centered above the sublevels are their populations after 10 ms at the optimum, averaged over the trajectories of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. This population is evaluated with the couplings on the fiber axis. Each tone also drives the other ground hyperfine level, several GHz from resonance. The model includes these couplings, which the legend names and the scheme does not draw. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. The panels show the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them. The arrows are drawn with the slope they have in (a) and are therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table under (a). A label at the edge of a panel names a virtual level that lies beyond the panel.*

<!-- begin transitions -->
The visual cuts of Fig. 10.1 remove the D1 frequency and the ground hyperfine splitting. Their literature values carry their uncertainties in the last digits.

| interval | value | measured by |
|---|---|---|
| D1 frequency | 377.107 463 380(11) THz | Barwood et al. [2] |
| D1 wavelength in vacuum | 794.978 851 156(23) nm | from the frequency |
| ground hyperfine splitting | 6.834 682 610 904 290(90) GHz | Bize et al. [3] |

Tables 4 and 5 of Steck [1] give both values from these measurements.

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025).
2. G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991).
3. S. Bize et al., Europhys. Lett. **45**, 558 (1999).
<!-- end transitions -->

<!-- begin far_note -->
The rows without a letter in the table under the scheme are the couplings of the tones to the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. These are 24 of the 48 couplings that the model includes. The scheme does not draw them, since they lie far beyond its range. They shift the clock states and excite the dark state, and so cost cooling. At the optimum of [chapter 7](../07_f1_interference/README.md#clock-state-light-shifts-and-scattering) for one atom on the axis, a model without them would give ⟨n⟩ after 10 ms = 5.00 × 10⁻³ instead of 5.17 × 10⁻³. That model keeps the laboratory tones of the optimum, and its ⟨n⟩ is 3.3 percent lower. The difference comes from the excitation of |1,−1⟩ through these couplings, which that model misses. This sublevel is the main component of the dark state. These couplings give 25 s⁻¹ of the 53 s⁻¹ at which the light excites it.
<!-- end far_note -->

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| radial motion, followed | classical orbits of the bound atoms, thermal at the initial radial temperature, a hundred times slower than the axial motion | the state of each atom evolves with the fields of the site where the atom is. The axial levels keep their index, and a level that the site no longer binds is loss |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | trajectories of single atoms, and the radial heating by the transverse recoil |
<!-- end parameters -->

*Table 10.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Validation of the quasi-static approximation

<!-- begin check_text -->
![Validation of the quasi-static approximation](images/fig2_check.png)

*__Fig. 10.2. The quasi-static description of chapter 9 tested.__ (a) ⟨n⟩ against time of 10000 trajectories of an atom at rest at the optimum of chapter 9, at r = 0.0 µm (solid) and at r = 11.9 µm (dash-dotted). The bands are their standard errors. The dotted lines are the master equation of chapter 8 at the same distances from the axis. (b) ⟨n⟩ of the cloud at the same optimum: the quasi-static description of that chapter (dashed), and 40008 trajectories without and with the radial recoil (bands). (c) ⟨n⟩ after 10 ms of the atoms of each orbit at that optimum against the largest distance of the orbit from the axis. The values are quasi-static (open circles) or from the trajectories without and with the radial recoil, with their standard errors.*

The trajectories of an atom at rest reproduce the master equation of chapter 8 at its distance from the axis. The table gives their ⟨n⟩ after 10 ms.

| atom at rest | ⟨n⟩ after 10 ms from the trajectories | distance from the master equation |
|---|---|---|
| on the axis | (3.78 ± 0.11) × 10⁻² | 1.2 standard errors |
| at r = 11.9 µm | (6.93 ± 0.31) × 10⁻² | 0.2 standard errors |

Along the whole curve they stay within 1.9 standard errors of it (a). At the optimum of chapter 9, the trajectories without the radial recoil follow the atoms of that chapter with the full state of each atom instead of its ⟨n⟩ alone. They give ⟨n⟩ after 10 ms = (1.736 ± 0.054) × 10⁻² for the cloud. The description of that chapter gives 2.9 × 10⁻², 69 ± 5 percent more. After 1 ms it gives 9 percent more (b). The difference lies far above the two percent to which the chapters converge their results, and this chapter keeps the explicit trajectories. The difference combines the three ways in which they differ from that description, named below. Chapter 9 neglects the radial recoil. Over the trajectories trapped in both runs the recoil changes ⟨n⟩ after 10 ms by (−1.1 ± 7.0) × 10⁻⁴. It changes the mean over 15 to 20 ms by (−4.7 ± 2.6) × 10⁻⁴ (b, c). The differences of the two means over the atoms still trapped in each run are (−2.6 ± 6.9) × 10⁻⁴ and (−5.5 ± 2.6) × 10⁻⁴. In the radial force of chapter 9 the populations of each atom's thermal start are held fixed. In this force the orbits stay those of that chapter, and the trajectories without the radial recoil give (1.827 ± 0.051) × 10⁻². From the description of chapter 9 to these trajectories ⟨n⟩ after 10 ms changes by −38 percent. From this force to that of each atom's own state it changes by −5 percent. These two steps follow one order of the changes. The trajectories also lose atoms that the description of chapter 9 keeps, and they use another time grid and another interpolation in r. The two steps therefore do not divide the difference among single causes. The table gives the fractions of the cloud lost by 10 ms in the three runs without the radial recoil.

| model | on entering a site that binds fewer levels | on the wall of the core | by a recoil above the bound levels |
|---|---|---|---|
| trajectories, radial force of each atom's own state | 1.0 × 10⁻² | 1.0 × 10⁻⁴ | 1.8 × 10⁻⁴ |
| trajectories, radial force of chapter 9 | 2.5 × 10⁻³ | none | 1.3 × 10⁻⁴ |
| quasi-static description of chapter 9 | none | none | 2.9 × 10⁻⁴ |
<!-- end check_text -->

Followed with the full state of each atom, the cloud at the optimum of chapter 9 cools further than the description of that chapter predicts. The <!--v:previous_count-->40008<!--/v--> trajectories with the radial recoil give ⟨n⟩ after 10 ms = <!--v:n10_with-->(1.710 ± 0.049) × 10⁻²<!--/v-->. Chapter 9 gives <!--v:n10_qs-->2.9 × 10⁻²<!--/v-->. This is <!--v:qs_excess-->72 ± 5<!--/v--> percent more. The trajectories of an atom at rest reproduce the master equation of chapter 8 (Fig. 10.2a). The difference therefore comes from the description of a moving atom. In this description the trajectories differ from chapter 9 in three ways. First, they carry the axial distribution and the internal state of each atom from one region of the core into the next. Chapter 9 keeps only its ⟨n⟩, which relaxes at each instant as that of an atom at rest at the same radius would. Second, their radial force takes each atom's own axial state. Chapter 9 takes the populations of its thermal start. Only here do the orbits therefore shrink as the atoms cool. Third, they lose an atom that enters a site binding fewer axial levels than it occupies. Chapter 9 keeps this atom. These are hot atoms, whose loss lowers the mean of the atoms still trapped. The difference comes from the orbits that reach the weakly lit edge of the cloud (Fig. 10.2c), where all three act. The difference given here combines them.

## Optimum, map and cooling beyond 10 ms

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 2.498 |
| detuning of the control Δ/2π | 37.6 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +5.5 kHz, +7.8 kHz |
| control: Ω_c/2π | 7.65 MHz |
| probe: Ω_p/2π | 0.862 MHz |
| probe ratio Ω_p/Ω_c | 0.113 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.30 |
| magnetic field along the fiber axis B | +55 mG |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −956 MHz, 478 MHz, −1, held |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound, held |
| EOM: f_EOM, index β | 7791 MHz, 0.532 |
| forward power at the atoms | 0.141 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1810 MHz, −102 MHz |
| ⟨n⟩ after 10 ms | (1.751 ± 0.036) × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 1.5 × 10⁻² |
| ⟨n⟩ after 20 ms, and its mean over 15 to 20 ms | (1.584 ± 0.028) × 10⁻², (1.638 ± 0.013) × 10⁻² |
<!-- end optimum -->

*Table 10.3. The optimum of the trajectories, and the settings of the apparatus that realize it. The Rabi frequencies, the detuning Δ and the cooling condition are those on the fiber axis. The initial ⟨n⟩ is the mean over the cloud. It exceeds that on the axis, since the shallower sites off the axis hold more quanta at 30 µK.*

### Map

![Optimization map](images/fig3_map.png)

*__Fig. 10.3. Optimization map.__ (a) ⟨n⟩ after 10 ms of <!--v:map_count-->4351<!--/v--> trajectories at each point of a grid of 7 × 7 detunings and probe ratios around the optimum (star). The quantities ε and δ_eff are held. The settings f_A, R and B are held as well. The powers follow the detuning. (b) The same points against the quasi-static description of chapter 9 at the same settings. The panel shows their standard errors and the line of equal values (dashed).*

Over the <!--v:map_points-->49<!--/v--> points of the map the trajectories give between <!--v:map_low-->0.42<!--/v--> and <!--v:map_high-->0.77<!--/v--> times the quasi-static value. At the optimum they give <!--v:map_center-->0.54<!--/v--> times<!--v:map_lowest-->, where both descriptions give their lowest ⟨n⟩<!--/v--> (Fig. 10.3b). <!--v:discussion_optimum-->The quasi-static description overestimates ⟨n⟩ over the whole map. Within the resolution of the search, it still finds the settings that minimize ⟨n⟩. Every neighbor of the optimum of chapter 9 in the search raises ⟨n⟩ after 10 ms. The trajectories of the map are lowest at the same settings (Figs. 10.3 and 10.4).<!--/v-->

### Search around the optimum of chapter 9

The search is a compass search from the optimum of chapter 9 over the detuning and the probe ratio. It also varies ε, δ_eff and the field. The frequency shift f_A of the acousto-optic modulator and the back-reflection are held. The table gives the steps.

| coordinate | step |
|---|---|
| detuning Δ and probe ratio Ω_p/Ω_c | the spacings of the map |
| ε and δ_eff | <!--v:step_eps-->20<!--/v--> kHz |
| field B | <!--v:step_B-->0.02<!--/v--> G |

Over the steps in Δ and Ω_p/Ω_c the quasi-static ⟨n⟩ of chapter 9 rises by <!--v:qs_step_low-->7<!--/v--> to <!--v:qs_step_high-->23<!--/v--> percent around its optimum ([Fig. 9.2](../09_radial_motion/README.md#optimum-tolerances-and-cooling-dynamics)). The field step moves the two-photon resonance of the second Λ system against that of the clock pair by <!--v:step_B_kHz-->28<!--/v--> kHz. This is <!--v:step_B_width-->0.48<!--/v--> times the width of the narrow resonance at the optimum of chapter 9. At each iteration the center and its ten neighbors are each evaluated with the same <!--v:search_count-->20000<!--/v--> trajectories. The neighbors are one step up and one step down in each coordinate. The best neighbor becomes the center if it lowers ⟨n⟩ after 10 ms by more than <!--v:significance-->2.5<!--/v--> standard errors of the difference, about <!--v:resolution-->16<!--/v--> percent. Otherwise the search ends, because a smaller step would change ⟨n⟩ by less than this resolution. <!--v:search_outcome-->The search ended at its first iteration, after 11 evaluations. Every neighbor of the optimum of chapter 9 raises ⟨n⟩ after 10 ms. It does so in the difference of the two means and over the trajectories trapped in both runs. The second rise is 1.9 to 4.1 standard errors (Fig. 10.4b). Among these neighbors the trajectories therefore keep the settings of chapter 9 within the resolution of the search.<!--/v-->

![Cooling at the optimum](images/fig4_optimum.png)

*__Fig. 10.4. Cooling at the optimum.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum. The curve is the mean of <!--v:count-->99993<!--/v--> trajectories with its standard error (band). Its mean over the last 5 ms is dotted. At the optimum of chapter 9 the trajectories (dash-dotted, with band) and the quasi-static description of that chapter (dashed) are shown. (b) The change of ⟨n⟩ after 10 ms one step up and one step down in each coordinate of the search, from its last center. The panel shows the standard errors of the differences.*

### Cooling beyond 10 ms

The cloud is still cooling after 10 ms. After 20 ms ⟨n⟩ = <!--v:n20-->(1.584 ± 0.028) × 10⁻²<!--/v-->. Over the trajectories trapped to 20 ms, its mean over <!--v:late_from-->15<!--/v--> to <!--v:late_to-->20<!--/v--> ms differs from its value after 10 ms by <!--v:late_change-->−3.9 ± 1.9<!--/v--> percent (Fig. 10.4a). The two means over the atoms trapped at each time differ by <!--v:late_means-->−6.4 ± 2.1 percent<!--/v-->. The trajectories therefore give no stationary value within 20 ms, and the chapter keeps ⟨n⟩ after 10 ms as its figure of merit. In 20 ms a fraction <!--v:lost_20ms-->0.03<!--/v--> of the atoms of the cloud is lost, <!--v:wall_20ms-->0.01<!--/v--> on the wall of the core.

## Fano profile

The Fano profile is that of an atom at rest on the fiber axis. There the narrow resonance lies above the red sideband. Off the axis it moves down across the red sideband, where most atoms are ([chapter 8](../08_cloud/README.md#cooling-across-the-core)). [Chapter 9](../09_radial_motion/README.md#cooling-along-the-orbits) gives the cooling of an atom at rest at every distance from the axis.

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 10.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = +57.9 kHz. There the two amplitudes have equal moduli and opposite phases within 0.1 percent, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = +24.9 kHz instead, where it is 4.8 × 10⁻⁵ S₀.

The second Λ system is driven through |2′,+1⟩ and |1′,+1⟩. The table gives the narrow peak of each Λ system and its offset from the red sideband at +299.2 kHz (e).

| | clock Λ system | second Λ system |
|---|---|---|
| offset from the red sideband | +95.8 kHz | +67.3 kHz |
| width γ/2π (full width at half maximum) | 57.6 kHz, 0.010 Γ | 38.8 kHz |
| excitation of the red sideband relative to the blue one | 33 | 17 |
<!-- end fano_text -->

## Trajectories at the optimum

<!-- begin trajectories_text -->
![The trajectories at the optimum](images/fig6_trajectories.png)

*__Fig. 10.6. The trajectories at the optimum.__ (a) ⟨n⟩ against time of 6 single trajectories of the atom of largest weight in the cloud (gray) and of the cloud. The cloud is the mean of 99993 trajectories, with its standard error (band). (b) The distribution of the number of spontaneous photons that an atom scatters in 10 ms, over the cloud. (c) The mean radial energy gained since the beginning of the cooling by the atoms still trapped, with its standard error (band). The dashed line is the mean sum of the recoil energies E_R(1 − u²) of the photons they emitted. Red marks what this chapter adds: a quantum jump of one trajectory.*

A single atom does not relax smoothly: each spontaneous photon moves it between the axial levels, and its ⟨n⟩ jumps and relaxes again in the dark state (a). Most of the time a trajectory is in the axial ground level, and the mean of the cloud comes from the few atoms that a recent photon has heated. The standard deviation of ⟨n⟩ over the trajectories is therefore several times its mean. The standard error of the cloud falls only as the inverse square root of their number. An atom scatters 23 photons in 10 ms on average, and a fraction 0.08 of the atoms scatters none (b). The mean radial energy of the atoms still trapped changes by (−2.628 ± 0.096) µK in 10 ms (c), −1.3 percent of the radial temperature of 200 µK. This energy falls by 2.37 µK within the first 0.1 ms. The fall comes from the work of the axial term of the force on atoms whose start is drawn in the potential V alone. The atoms that leave at once also lower this mean. The energy rises again after 2.5 ms, when the transverse recoil of the photons outweighs that work. The recoil energies E_R(1 − u²) of their photons sum to 2.69 µK on average, and the axial term does −5.38 µK of work in all ([Appendix B](APPENDIX.md)). After 10 ms 99 percent of the atoms are in the axial ground level. A fraction 2.1 × 10⁻² of the atoms of the cloud has been lost. The table divides this fraction among the ways in which the atoms are lost.

| atoms lost by 10 ms | fraction of the cloud |
|---|---|
| on the wall of the core | 6.6 × 10⁻³ |
| by a recoil above the bound levels of its site | 2.0 × 10⁻⁴ |
| on entering a site that binds fewer levels than the atom occupies | 1.4 × 10⁻² |
<!-- end trajectories_text -->

The transverse recoil adds <!--v:recoil_heating-->2.69<!--/v--> µK of radial energy in 10 ms to atoms at a radial temperature of <!--v:T_radial-->200<!--/v--> µK. It leaves ⟨n⟩ after 10 ms unchanged within its standard error ([Validation of the quasi-static approximation](#validation-of-the-quasi-static-approximation)). In the paired runs it raises the fraction of the cloud lost on the wall of the core by 10 ms from <!--v:wall_without-->1.0 × 10⁻⁴<!--/v--> to <!--v:wall_with-->6.1 × 10⁻³<!--/v-->. The intensity of the guided mode is inhomogeneous. This inhomogeneity leaves the atoms on the axis and near the edge of the cloud with a higher stationary ⟨n⟩ than those in between ([Fig. 9.6a](../09_radial_motion/README.md#cooling-along-the-orbits)). A second radio-frequency tone on the acousto-optic modulator may compensate it, which the planned chapter [Two tones on the AOM](../../docs/planned/37_two_aom_tones.md) tests.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).

[Chapter 11](../11_d2_line/README.md) moves the cooling to the D2 line, and the [planned chapters](../../docs/planned/README.md) follow.
