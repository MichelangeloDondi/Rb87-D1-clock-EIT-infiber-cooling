# 10. Quantum trajectories

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [11. The D2 line →](../11_d2_line/README.md)
<!-- end nav -->

Chapter 9 describes a moving atom by its ⟨n⟩ alone, which relaxes as that of an atom at rest at its present radius. Here each atom is a quantum trajectory of its internal and axial state. Each photon is a jump with its axial and transverse recoil. The radial force follows the atom's own axial state. An atom entering a site that binds fewer levels than it occupies is lost. At its optimum, chapter 9 gives an ⟨n⟩ after 10 ms <!--v:qs_excess_main-->68 ± 3<!--/v--> percent above that of the <!--v:count-->99993<!--/v--> trajectories of this chapter ([comparison](#validation-of-the-quasi-static-approximation)). The transverse recoil changes it by <!--v:recoil-->(−1.1 ± 7.0) × 10⁻⁴<!--/v-->. This is <!--v:recoil_z-->0.2<!--/v--> standard errors from zero. For a weak probe and one coupling for all atoms, the ratio of the areas of the first red and blue sidebands gives ⟨n⟩ in the Lamb–Dicke regime ([Raman thermometry](../../chapters/15_raman_thermometry/README.md)). The ground-level population is at least 1 − ⟨n⟩.

<!-- begin result -->
This chapter runs 99993 quantum trajectories from the initial temperature of 200/30 µK at the optimum of chapter 9. Their mean axial occupation ⟨n⟩ falls from 2.498 to (1.751 ± 0.036) × 10⁻² in 10 ms, and 99 percent of the atoms end in the axial ground level. A separate run of 40008 trajectories at the same settings gives (1.710 ± 0.049) × 10⁻². The quasi-static description of chapter 9 gives 2.9 × 10⁻², and this chapter replaces it.
<!-- end result -->

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Validation of the quasi-static approximation](#validation-of-the-quasi-static-approximation) · [Optimum, map and cooling beyond 10 ms](#optimum-map-and-cooling-beyond-10-ms) · [Fano profile](#fano-profile) · [Trajectories at the optimum](#trajectories-at-the-optimum)
<!-- end contents -->

## Model and parameters

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 10.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 10.1](#optimum-map-and-cooling-beyond-10-ms), for an atom on the fiber axis. Both Λ systems of the probe and the control are coherent through both excited hyperfine levels. The clock pair runs through |2′,0⟩ and |1′,0⟩ (vermilion). The second pair runs through |2′,+1⟩ and |1′,+1⟩ (purple). Each system has the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The scheme is drawn as [Fig. 3.1](../03_d1_manifold/README.md#level-scheme-and-transitions), with the populations averaged over the trajectories of the cloud.*

<!-- begin far_note -->
The rows without a letter in the table are 24 couplings of the tones to the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. At the optimum of [chapter 7](../07_f1_interference/README.md#clock-state-light-shifts-and-scattering) for one atom on the axis, a model without them would give ⟨n⟩ after 10 ms = 5.00 × 10⁻³ in place of 5.17 × 10⁻³, 3.3 percent less.
<!-- end far_note -->

### Trajectories along the orbits

This chapter follows each atom with its full internal and axial state along its classical radial orbit. The master equation of the site of the atom is unraveled into quantum trajectories, in which each spontaneous photon is a quantum jump ([`core/trajectories.py`](../../core/trajectories.py)). The state is a vector in one block of the master equation of chapter 8 at the radius of the atom. The generators are computed at radii <!--v:spacing-->0.16<!--/v--> µm apart, from the axis through the cut of the cloud at <!--v:cut-->20.0<!--/v--> µm to the wall of the core at <!--v:wall-->24.5<!--/v--> µm. Between two spontaneous photons the state ψ evolves under the non-Hermitian Hamiltonian H − iK/2 of its block,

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

The ⟨n⟩ of one trajectory is near zero most of the time and near one for a while after a photon has heated it. Its standard deviation over the trajectories is therefore about <!--v:spread-->6<!--/v--> times its mean, and a standard error of two percent of ⟨n⟩ takes about <!--v:count_2pct-->1 × 10⁵<!--/v--> trajectories. They are shared among the atoms of the cloud in proportion to their weights ([Appendix D](APPENDIX.md)). Runs that are compared share their random numbers, so that the standard error of a difference is that of the paired trajectories.

### Quantum jumps, recoil and survival

An atom in the dark state |D, n⟩ couples to the light only through its motion ([Eq. (T.21)](../../theory/motion.md#t8-the-coupling-of-the-dark-state-to-the-motion)). The red sideband removes one quantum and the blue sideband adds one, at the rates

```math
|D, n\rangle \xrightarrow{\ nA_-\ } |D, n - 1\rangle, \qquad |D, n\rangle \xrightarrow{\ (n + 1)A_+\ } |D, n + 1\rangle. \qquad (4)
```

Each step passes through the narrow state, which is mostly |g₂⟩, and ends with a decay into |g₁⟩. A quantum removed therefore takes several photons. The other tones also excite the clock states, at the rates of [Fig. 9.7](../09_radial_motion/README.md#clock-state-light-shifts-and-scattering). A trajectory stays dark in its axial ground level for long stretches, and its ⟨n⟩ jumps at a heating photon ([Fig. 10.6](#trajectories-at-the-optimum)).

Each emitted photon kicks the atom by ħku along the axis and by ħk√(1 − u²) across it. On average the kick adds

```math
\Delta n = \eta^2\langle u^2\rangle, \qquad \Delta E_r = E_R\left(1 - \langle u^2\rangle\right), \qquad (5)
```

with ⟨u²⟩ = 2/5 for a σ photon and 1/5 for a π photon ([Appendix B](APPENDIX.md)). Nothing cools the radial motion, so that this heating accumulates.

An atom cooled into |D, 0⟩ in the region of best cooling reaches the weakly lit edge still dark and in its axial ground level. It leaves this state only through a photon, which the weak light there makes rare. The quasi-static description of [chapter 9](../09_radial_motion/README.md#the-dressed-states-along-an-orbit) keeps only ⟨n⟩ at each radius and misses this correlation (Fig. 10.2).

⟨n⟩ of the cloud is the mean over the atoms still trapped, and the survival is the fraction of the atoms of the cloud that they form ([which atoms](../../docs/LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). The loading efficiency lies outside the model, which follows neither the molasses nor the transport. The [Raman thermometry](../../chapters/15_raman_thermometry/README.md) and the [measured loss](../../docs/MEASUREMENT.md#selective-loss-and-the-axial-occupation) test these predictions.

### Parameters

This chapter adds or changes the parameters below. Every other one keeps its value from the previous chapters, beginning with [Table 1.1](../01_three_level/README.md#parameters).

<!-- begin parameters -->
- Radial motion: classical orbits of the bound atoms, thermal at the initial radial temperature, a hundred times slower than the axial motion. The state of each atom evolves with the fields of the site where the atom is. The axial levels keep their index, and a level that the site no longer binds is loss.
- Spontaneous emission: quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon. Trajectories of single atoms, and the radial heating by the transverse recoil.
<!-- end parameters -->

## Validation of the quasi-static approximation

<!-- begin check_text -->
![Validation of the quasi-static approximation](images/fig2_check.png)

*__Fig. 10.2. The quasi-static description of chapter 9 tested.__ (a) ⟨n⟩ against time of 10000 trajectories of an atom at rest at the optimum of chapter 9, at r = 0.0 µm (solid) and 11.9 µm (dash-dotted), with their standard errors (bands). The dotted lines are the master equation of chapter 8. (b) ⟨n⟩ of the cloud: the quasi-static description (dashed), and 40008 trajectories without and with the radial recoil (bands). (c) ⟨n⟩ after 10 ms of the atoms of each orbit against its largest distance from the axis, quasi-static (open circles) and from the trajectories.*

The trajectories of an atom at rest reproduce the master equation of chapter 8 at its distance from the axis (a). On the axis they give ⟨n⟩ = (3.78 ± 0.11) × 10⁻² after 10 ms and at r = 11.9 µm (6.93 ± 0.31) × 10⁻², 1.2 and 0.2 standard errors from it. Along the whole curves they stay within 1.9 standard errors.

For the cloud at the optimum of chapter 9 the trajectories without the radial recoil give ⟨n⟩ = (1.736 ± 0.054) × 10⁻² after 10 ms. The description of that chapter gives 2.9 × 10⁻², 69 ± 5 percent more (b). Over the trajectories trapped in both runs the recoil changes ⟨n⟩ after 10 ms by (−1.1 ± 7.0) × 10⁻⁴ and its mean over 15 to 20 ms by (−4.7 ± 2.6) × 10⁻⁴ (b, c). With the radial force of chapter 9, which holds the populations of the thermal start fixed, the trajectories without the recoil give (1.827 ± 0.051) × 10⁻². The state carried along the orbit thus accounts for a change of −38 percent, and the force of each atom's own state for a further −5 percent.
<!-- end check_text -->

With the radial recoil the <!--v:previous_count-->40008<!--/v--> trajectories give ⟨n⟩ = <!--v:n10_with-->(1.710 ± 0.049) × 10⁻²<!--/v--> after 10 ms, and chapter 9 gives <!--v:n10_qs-->2.9 × 10⁻²<!--/v-->, <!--v:qs_excess-->72 ± 5<!--/v--> percent more. The trajectories describe a moving atom in three other ways. They carry its axial distribution and its internal state from one region of the core into the next. Their radial force takes its own axial state, so that the orbits shrink as the atoms cool. They lose an atom that enters a site binding fewer axial levels than it occupies. The difference comes from the orbits that reach the weakly lit edge of the cloud (Fig. 10.2c).

## Optimum, map and cooling beyond 10 ms

### Optimum

<details>
<summary><b>The settings of the optimum (Table 10.1)</b></summary>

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

*Table 10.1. The optimum of the trajectories, and the settings of the apparatus that realize it. The Rabi frequencies, the detuning Δ and the cooling condition are those on the fiber axis. The initial ⟨n⟩ is the mean over the cloud. It exceeds that on the axis, since the shallower sites off the axis hold more quanta at 30 µK.*

</details>

### Map

![Optimization map](images/fig3_map.png)

*__Fig. 10.3. Optimization map.__ (a) ⟨n⟩ after 10 ms of <!--v:map_count-->4351<!--/v--> trajectories at each point of a grid of 7 × 7 detunings and probe ratios around the optimum (star). The quantities ε and δ_eff are held. The settings f_A, R and B are held as well. The powers follow the detuning. The colors are a smooth surface through the points computed (dots), within their errors. (b) The same points against the quasi-static description of chapter 9 at the same settings. The panel shows their standard errors and the line of equal values (dashed).*

Over the <!--v:map_points-->49<!--/v--> points of the map the trajectories give between <!--v:map_low-->0.42<!--/v--> and <!--v:map_high-->0.77<!--/v--> times the quasi-static value. At the optimum they give <!--v:map_center-->0.54<!--/v--> times<!--v:map_lowest-->, where both descriptions give their lowest ⟨n⟩<!--/v--> (Fig. 10.3b). <!--v:discussion_optimum-->The quasi-static description overestimates ⟨n⟩ over the whole map. Within the resolution of the search, it still finds the settings that minimize ⟨n⟩. Every neighbor of the optimum of chapter 9 in the search raises ⟨n⟩ after 10 ms. The trajectories of the map are lowest at the same settings (Figs. 10.3 and 10.4).<!--/v-->

### Search around the optimum of chapter 9

A compass search starts from the optimum of chapter 9. It varies the five settings of Fig. 10.4b and holds f_A and the back-reflection. The steps in the detuning and the probe ratio are the spacings of the map, over which the quasi-static ⟨n⟩ rises by <!--v:qs_step_low-->7<!--/v--> to <!--v:qs_step_high-->23<!--/v--> percent ([Fig. 9.2](../09_radial_motion/README.md#optimum-tolerances-and-cooling-dynamics)). Those in ε and δ_eff are <!--v:step_eps-->20<!--/v--> kHz. That in the field is <!--v:step_B-->0.02<!--/v--> G and moves the two-photon resonance of the second Λ system by <!--v:step_B_kHz-->28<!--/v--> kHz, <!--v:step_B_width-->0.48<!--/v--> times the width of the narrow resonance.

At each iteration the center and its ten neighbors, one step up and one step down in each coordinate, are evaluated with the same <!--v:search_count-->20000<!--/v--> trajectories. The best neighbor becomes the center if it lowers ⟨n⟩ after 10 ms by more than <!--v:significance-->2.5<!--/v--> standard errors of the difference, about <!--v:resolution-->16<!--/v--> percent. <!--v:search_outcome-->The search ended at its first iteration, after 11 evaluations. Every neighbor of the optimum of chapter 9 raises ⟨n⟩ after 10 ms. It does so in the difference of the two means and over the trajectories trapped in both runs. The second rise is 1.9 to 4.1 standard errors (Fig. 10.4b). Among these neighbors the trajectories therefore keep the settings of chapter 9 within the resolution of the search.<!--/v-->

![Cooling at the optimum](images/fig4_optimum.png)

*__Fig. 10.4. Cooling at the optimum.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum. The curve is the mean of <!--v:count-->99993<!--/v--> trajectories with its standard error (band). Its mean over the last 5 ms is dotted. At the optimum of chapter 9 the trajectories (dash-dotted, with band) and the quasi-static description of that chapter (dashed) are shown. (b) The change of ⟨n⟩ after 10 ms one step up and one step down in each coordinate of the search, from its last center. The panel shows the standard errors of the differences.*

### Cooling beyond 10 ms

The cloud is still cooling after 10 ms. After 20 ms ⟨n⟩ = <!--v:n20-->(1.584 ± 0.028) × 10⁻²<!--/v-->. Over the trajectories trapped to 20 ms, its mean over <!--v:late_from-->15<!--/v--> to <!--v:late_to-->20<!--/v--> ms differs from its value after 10 ms by <!--v:late_change-->−3.9 ± 1.9<!--/v--> percent (Fig. 10.4a). The two means over the atoms trapped at each time differ by <!--v:late_means-->−6.4 ± 2.1 percent<!--/v-->. The trajectories therefore give no stationary value within 20 ms, and the chapter keeps ⟨n⟩ after 10 ms as its figure of merit. In 20 ms a fraction <!--v:lost_20ms-->0.03<!--/v--> of the atoms of the cloud is lost, <!--v:wall_20ms-->0.01<!--/v--> on the wall of the core.

## Fano profile

The Fano profile is that of an atom at rest on the fiber axis. There the narrow resonance lies above the red sideband. Off the axis it moves down across the red sideband, where most atoms are ([chapter 8](../08_cloud/README.md#cooling-across-the-core)). [Chapter 9](../09_radial_motion/README.md#cooling-along-the-orbits) gives the cooling of an atom at rest at every distance from the axis.

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 10.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The panels are those of [Fig. 1.6](../01_three_level/README.md#fano-profile). Panels a to d give the modulus and the phase of each amplitude and of their sum. Panel e gives the excitation spectrum in units of the peak rate S₀ of the probe transition alone. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel that the control mixes with the excited state. Below the narrow resonance the amplitudes cancel and the atom is dark (c). Above it they add and the narrow peak appears. The best cancellation lies at ν/2π = +57.9 kHz. There the two amplitudes have equal moduli and opposite phases within 0.1 percent, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = +24.9 kHz instead, where it is 4.8 × 10⁻⁵ S₀.

The narrow peak lies 95.8 kHz above the red sideband at +299.2 kHz (e). It is γ/2π = 57.6 kHz wide at half maximum, 0.010 Γ, and excites the red sideband 33 times more strongly than the blue one. The second Λ system is driven through |2′,+1⟩ and |1′,+1⟩. Its narrow peak lies 67.3 kHz above the red sideband, is 38.8 kHz wide and excites the red sideband 17 times more strongly than the blue one.
<!-- end fano_text -->

## Trajectories at the optimum

<!-- begin trajectories_text -->
![The trajectories at the optimum](images/fig6_trajectories.png)

*__Fig. 10.6. The trajectories at the optimum.__ (a) ⟨n⟩ against time of 6 single trajectories of the atom of largest weight in the cloud (gray) and of the cloud, the mean of 99993 trajectories with its standard error (band). (b) The distribution of the number of spontaneous photons that an atom scatters in 10 ms. (c) The mean radial energy gained since the beginning of the cooling by the atoms still trapped, with its standard error (band). The dashed line is the mean sum of the recoil energies E_R(1 − u²) of the photons they emitted. Red marks what this chapter adds: a quantum jump of one trajectory.*

Each spontaneous photon moves an atom between the axial levels, and its ⟨n⟩ jumps and relaxes again in the dark state (a). Most of the time a trajectory is in the axial ground level, and the mean of the cloud comes from the few atoms that a recent photon has heated. An atom scatters 23 photons in 10 ms on average, and a fraction 0.08 of the atoms scatters none (b).

The mean radial energy of the atoms still trapped changes by (−2.628 ± 0.096) µK in 10 ms (c), −1.3 percent of the radial temperature of 200 µK. It falls by 2.37 µK within the first 0.1 ms, through the work of the axial term of the force and the loss of the atoms that leave at once. After 2.5 ms it rises again through the transverse recoil of the photons, whose energies E_R(1 − u²) sum to 2.69 µK. The axial term does −5.38 µK of work in all ([Appendix B](APPENDIX.md)).

After 10 ms 99 percent of the atoms are in the axial ground level. A fraction 2.1 × 10⁻² of the atoms of the cloud has been lost. The wall of the core takes 6.6 × 10⁻³, a recoil above the bound levels of the site 2.0 × 10⁻⁴, and a site that binds fewer levels than the atom occupies 1.4 × 10⁻².
<!-- end trajectories_text -->

The transverse recoil adds <!--v:recoil_heating-->2.69<!--/v--> µK of radial energy in 10 ms to atoms at a radial temperature of <!--v:T_radial-->200<!--/v--> µK. In the paired runs it raises the fraction of the cloud lost on the wall of the core by 10 ms from <!--v:wall_without-->1.0 × 10⁻⁴<!--/v--> to <!--v:wall_with-->6.1 × 10⁻³<!--/v-->.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).

[Chapter 11](../11_d2_line/README.md) moves the cooling to the D2 line, and the [planned chapters](../../docs/planned/README.md) follow.
