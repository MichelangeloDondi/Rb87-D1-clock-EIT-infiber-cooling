# Sideband thermometry inside the fiber

[← README](../README.md) · [Measurements](MEASUREMENT.md) · [The apparatus](APPARATUS.md) · [Index](INDEX.md)

The study predicts the mean axial occupation ⟨n⟩ of the atoms held in the lattice inside the fiber ([chapter 10](../chapters/10_trajectories/README.md)). Inside the core the cloud cannot be imaged after a free expansion. Raman sideband spectroscopy estimates ⟨n⟩ in the trap [1, 2]. Inside a hollow-core fiber it has read ⟨n⟩ = 0.25 after Raman sideband cooling [3]. The estimate depends on the state distribution and the spatial variation of the Raman coupling. This page computes the spectrum that the apparatus should record before and after the cooling. It chooses the Raman transition and its detuning. It then states the coldest cloud that the measurement can read, the atoms that the reading needs and the requirements on the apparatus.

## Raman pulse sequence

The measurement drives the transition |1,−1⟩ → |2,−1⟩, with Δm = 0. Two Raman beams travel along the fiber in opposite directions at <!--v:th_lambda-->781.25<!--/v--> nm. Beam 1 lies <!--v:th_detuning-->500<!--/v--> GHz below the D2 line from F = 1 to the centroid of 5P₃/₂. Their linear polarizations are crossed, and both lie across the fiber. [The Raman transition](#raman-transition-and-optical-detuning) gives the reasons for these choices. The table lists one run of the sequence.

| Step | Action | Purpose |
|---|---|---|
| 1 | Cool for a time t with the four tones of the optimum | Prepare the state that the study predicts |
| 2 | Remove the atoms in F = 2 with a resonant pulse along the fiber | Start the spectroscopy from F = 1 alone |
| 3 | Raise the axial field to a few gauss | Separate the transitions with Δm = 0 from \|1,0⟩ and \|1,+1⟩, which lie 1.40 and 2.80 MHz/G away |
| 4 | Apply a Raman pulse at the two-photon detuning δ | Transfer atoms on the carrier or on one sideband |
| 5 | Count the atoms in F = 2, clear them, pump F = 1 into F = 2 and count again | The transfer, out of the atoms read in both counts |
| 6 | Repeat across both sidebands, and twice far from every line | The spectrum and its background |

Runs without steps 2 to 4 count all the atoms after the cooling. They give its survival and the share of the atoms in F = 1. The atoms are counted by the absorption of a guided 780 nm probe on the cycling transition. They can also be imaged after the moving lattice carries them back out of the fiber.

## Red-to-blue sideband ratio

A Raman pulse of envelope w(t) and area A transfers an atom at the distance r from the axis from the axial level n to the level m. For a weak pulse the probability is

```math
P_{n\to m}(\delta) = \frac{A^{2}}{4} p(r)^{2} M_{nm} \left|F(\delta-\delta_{nm})\right|^{2}, \qquad M_{nm} = \left|\langle m|e^{i\eta_R(a+a^{\dagger})}|n\rangle\right|^{2}. \qquad (1)
```

Both beams are guided, so that the two-photon Rabi frequency follows the profile p(r) of the guided mode ([the apparatus](APPARATUS.md#the-guided-mode)). The frequency δ_nm is that of the transition between the levels n and m of the local site. F is the Fourier transform of w, with F(0) = 1. The beams counter-propagate. The Lamb–Dicke parameter is therefore η_R = 2η(λ_D1/λ_R) p(r)^(−1/4), twice that of one photon at λ_R. Here η is that of one photon of the cooling light. On the axis η_R = <!--v:th_eta-->0.22<!--/v-->.

The area of a sideband is its integral over δ. For a weak pulse the envelope enters it through a factor common to all lines, by Parseval's theorem. A shift of the resonance during the pulse does not enter it either, as long as the coupling stays fixed. The ratio R_sb of the red area (m = n − 1) to the blue area (m = n + 1) is

```math
R_\mathrm{sb} = \frac{\sum_n p_n M_{n,n-1}}{\sum_n p_n M_{n,n+1}} = \frac{\langle n\rangle}{\langle n\rangle+1}. \qquad (2)
```

For a thermal distribution Eq. (2) is exact at any η_R. Detailed balance gives $`p_{n+1} = q p_n`$. The matrix elements are symmetric, $`M_{n,n+1} = M_{n+1,n}`$. Hence R_sb = q. For any other distribution Eq. (2) holds at leading order in η_R, with corrections of relative order η_R². The self-test of [`tools/thermometry.py`](../tools/thermometry.py) checks both statements and the theorem of Parseval.

## Predicted Raman spectrum

![The Raman spectrum of the trapped cloud before and after the cooling, and the ratio of its sidebands against the cooling time](../images/thermometry.png)

*__Fig. 16. The Raman spectrum of the trapped cloud.__ (a) The transfer per atom of a weak Blackman pulse of <!--v:th_tau-->50<!--/v--> µs against the two-photon detuning δ, in units of (A/2)². The dashed line is the cloud before the cooling and the solid line the cloud after 10 ms. The dotted lines mark ±ω_z on the axis. (b) The ratio of the red to the blue area against the cooling time. The line is Eq. (2) with ⟨n⟩(t) of chapter 10. The circles are the ratios of the areas of the spectra of panel (a). They fall below the line mostly because the areas favor the colder sites near the axis.*

The axial frequency of a site follows the local depth as p(r)^(1/2). It falls from <!--v:th_wz-->301<!--/v--> kHz on the axis to <!--v:th_wz_cut-->93<!--/v--> kHz at the edge of the trapped population. Each sideband therefore spreads over this range, and its outer edge comes from the atoms on the axis. The carrier stays narrow, since the lattice shifts the two ground states nearly alike. Before the cooling the red sideband is nearly as strong as the blue one. After 10 ms its area is <!--v:th_r10-->1.6<!--/v--> percent of the blue area. The table gives the ratio of Eq. (2) for the mean ⟨n⟩ of chapter 10 along the cooling, the line of Fig. 16b. The reading at the sampled points follows.

<!-- begin thermometry -->
| Cooling time | ⟨n⟩ of chapter 10 | R_sb = ⟨n⟩/(⟨n⟩ + 1) |
|---|---|---|
| 0 | 2.50 | 0.71 |
| 0.1 ms | 1.91 | 0.66 |
| 0.3 ms | 1.23 | 0.55 |
| 1 ms | 0.44 | 0.31 |
| 3 ms | 6.9 × 10⁻² | 6.4 × 10⁻² |
| 10 ms | 1.8 × 10⁻² | 1.7 × 10⁻² |
<!-- end thermometry -->

The areas weight each site by p(r)² M, which is largest near the axis. The sites off the axis are hotter, so that ⟨n⟩_R = R_sb/(1 − R_sb) falls below the mean over the atoms. For a weak pulse it reads <!--v:th_nR0-->2.03<!--/v--> before the cooling against <!--v:th_n0-->2.50<!--/v-->, which is <!--v:th_bias0-->19<!--/v--> percent low. After 10 ms the pulse of the design reads ⟨n⟩_R = <!--v:th_nR10-->1.63 × 10⁻²<!--/v--> from the sums over the sampled points, the quantity that the detector measures. The page rebuilds the cloud from the orbits of chapter 10, each with its weight in the cloud that chapter 10 follows, the axial weight of its starting radius included. At each radius it takes the atoms as thermal at the mean ⟨n⟩ of the orbits that pass there. Chapter 10 records no survival per orbit, so the rebuilt cloud keeps the hot atoms that chapter 10 loses. Its mean is therefore <!--v:th_n10r3-->1.77 × 10⁻²<!--/v--> against <!--v:th_n10c3-->1.75 × 10⁻²<!--/v--> in chapter 10. The reading lies <!--v:th_bias_areas-->8<!--/v--> percent below the first and <!--v:th_bias10-->7<!--/v--> percent below the second.

The reading therefore depends on how ⟨n⟩ is distributed over the radii and over the levels. In chapter 10 the population 1 − P₀ outside n = 0 is <!--v:th_tail-->15<!--/v--> percent below ⟨n⟩. For a thermal distribution of the same mean it is <!--v:th_tail_thermal-->2<!--/v--> percent below. The table reads clouds with the radial weights of the rebuilt cloud. Its last row gives each site a hot part that reproduces P₀ of chapter 10.

| Distribution of ⟨n⟩ | ⟨n⟩_R against ⟨n⟩ |
|---|---|
| The mean of the rebuilt cloud at every radius, thermal | Exact within <!--v:th_spread_even-->0.1<!--/v--> percent |
| ⟨n⟩ as 1/p(r), <!--v:th_spread_edge-->10<!--/v--> times larger at the edge than on the axis | <!--v:th_spread_low-->22<!--/v--> percent low |
| ⟨n⟩ as p(r) | <!--v:th_spread_high-->14<!--/v--> percent high |
| The radial profile of the rebuilt cloud at ⟨n⟩ of chapter 10, thermal | <!--v:th_tail_0-->8<!--/v--> percent low |
| The same with a hot part of mean 0.5, 1 or 2 | <!--v:th_tail_lo-->17<!--/v--> to <!--v:th_tail_hi-->19<!--/v--> percent low |

The reading addresses the atoms in |1,−1⟩, <!--v:th_share1m1-->85<!--/v--> percent of those trapped after 10 ms. It assumes that their axial motion is that of the whole cloud. On the fiber axis it is not. In the stationary state of the present optics these atoms are <!--v:op_pop1m1-->86<!--/v--> percent of the atoms, with ⟨n⟩ = <!--v:op_n1m1-->1.4 × 10⁻³<!--/v-->, while the other sublevels carry <!--v:op_minor_share-->74<!--/v--> percent of the mean ⟨n⟩ ([optics](OPTICS.md#residual-heating-by-ground-sublevel)). [The next section](#thermometry-of-the-final-clouds) gives the size of this bias for the final clouds. A test of the model compares the measured areas with the computed ones.

## Thermometry of the final clouds

[Chapters 11 to 13](../chapters/11_d2_line/README.md) give the final clouds of the study on both lines, without a pump, with a pump laser and with a second tone on the EOM. Their trajectories record the axial levels of each ground sublevel at every distance from the axis, from the state of each atom, in which the two are correlated. The table reads each of these clouds with the pulse of the design, which addresses |1,−1⟩ alone.

<!-- begin thermometry_clouds -->
| Line | Cloud | ⟨n⟩ of all atoms | atoms in \|1,−1⟩ (%) | their ⟨n⟩ | ⟨n⟩_R read | read over ⟨n⟩ of all | atoms per point |
|---|---|---|---|---|---|---|---|
| D1 | no pump, near zero field | (1.68 ± 0.07) × 10⁻² | 85 | 9.4 × 10⁻³ | 8.0 × 10⁻³ | 0.48 | 1.6 × 10⁴ |
| D1 | no pump, high field | (3.06 ± 0.13) × 10⁻² | 97 | 2.0 × 10⁻² | 1.5 × 10⁻² | 0.49 | 5.9 × 10³ |
| D2 | no pump, near zero field | (7.45 ± 0.13) × 10⁻² | 11 | 1.3 × 10⁻¹ | 1.0 × 10⁻¹ | 1.37 | 5.5 × 10² |
| D2 | no pump, high field | (6.27 ± 0.14) × 10⁻² | 91 | 4.5 × 10⁻² | 3.8 × 10⁻² | 0.60 | 1.8 × 10³ |
| D1 | pump laser, clock field | (2.10 ± 0.09) × 10⁻² | 97 | 1.6 × 10⁻² | 1.3 × 10⁻² | 0.64 | 7.2 × 10³ |
| D2 | pump laser, clock field | (3.42 ± 0.11) × 10⁻² | 95 | 2.8 × 10⁻² | 2.7 × 10⁻² | 0.78 | 2.8 × 10³ |
| D1 | second tone, clock field | (2.17 ± 0.09) × 10⁻² | 98 | 1.6 × 10⁻² | 1.2 × 10⁻² | 0.56 | 8.4 × 10³ |
| D2 | second tone, clock field | (3.87 ± 0.13) × 10⁻² | 94 | 3.1 × 10⁻² | 2.9 × 10⁻² | 0.74 | 2.6 × 10³ |
<!-- end thermometry_clouds -->

The pulse reads the atoms in |1,−1⟩ alone, and among them it favors those near the axis.

- **D1 line without a pump, near zero field.** The hot atoms sit in the other sublevels. The pulse reads <!--v:th_clouds_d1-->0.5<!--/v--> times the ⟨n⟩ of all the atoms.
- **With a pump.** Nearly every atom is in |1,−1⟩. The reading is <!--v:th_clouds_pump-->0.6 to 0.8<!--/v--> times ⟨n⟩. The few atoms in the other sublevels are hot and make most of the difference.
- **D2 line without a pump, near zero field.** Only <!--v:th_clouds_d2_share-->11<!--/v--> percent of the atoms are in |1,−1⟩, and they are hotter than the rest. The pulse reads <!--v:th_clouds_d2-->1.4<!--/v--> times ⟨n⟩.

A second pulse on |1,0⟩ → |2,0⟩, 1.40 MHz/G away, reads the atoms in |1,0⟩.

## Raman transition and optical detuning

The pulse that transfers <!--v:th_blue-->0.2<!--/v--> at the highest point of the blue sideband after the cooling has the area A = <!--v:th_area-->9.7<!--/v-->. Its two-photon Rabi frequency peaks at <!--v:th_rabi-->73<!--/v--> kHz on the axis. It transfers <!--v:th_red-->2.9 × 10⁻³<!--/v--> at the highest red point. An atom in n = 0 on the axis goes to n = 1 with the probability <!--v:th_axis01-->0.76<!--/v--> on resonance, so the pulse is far from weak. The transfers therefore come from propagating the pulse at each site, over both internal states and the lowest <!--v:th_levels-->10<!--/v--> axial levels. Eq. (1) is its weak limit, which would give the area <!--v:th_area_weak-->7.5<!--/v-->. Each Raman beam also scatters photons, and an atom scattered into F = 2 adds to the transfer.

![The background of the Raman beams against their detuning, and the atoms per point that read the mean occupation to 20 percent](../images/thermometry_reach.png)

*__Fig. 17. The background of the Raman beams and the reach of the measurement.__ (a) The background per atom against the detuning below the D2 line, for the pulse that transfers <!--v:th_blue-->0.2<!--/v--> at the highest blue point after 10 ms. The circle marks the design at <!--v:th_detuning-->500<!--/v--> GHz. (b) The atoms per point of the spectrum that read ⟨n⟩ to ±<!--v:th_precision-->20<!--/v--> percent, against ⟨n⟩ of the cloud. The circles mark a residual of 10⁻⁴ in F = 2.*

For each final sublevel the background b per atom sums the scattering amplitudes through every hyperfine sublevel of 5P₁/₂ and 5P₃/₂ [4]. Far from resonance the two-photon coupling between ground sublevels of J = 1/2 is a scalar plus a vector in the electron spin. Neither part changes m_F by two. The clock transition |1,−1⟩ → |2,+1⟩ is therefore driven through the hyperfine splitting of the excited states alone. Its Rabi frequency falls as 1/Δ_R², as fast as the scattering. At <!--v:th_detuning-->500<!--/v--> GHz its background is <!--v:th_b_clock-->5.1 × 10⁻¹<!--/v--> per atom, <!--v:th_clock_ratio-->174<!--/v--> times the red peak. At 3 THz it is still <!--v:th_b_clock_far-->7.2 × 10⁻¹<!--/v--> (Fig. 17a). Such backgrounds are first-order estimates, since at these values the scattering depletes the atoms and repeats. At <!--v:th_detuning-->500<!--/v--> GHz its two beams would need <!--v:th_clock_P1-->1292<!--/v--> and <!--v:th_clock_P2-->589<!--/v--> mW. They would shift both ground states by <!--v:th_clock_common-->1272<!--/v--> MHz, against a depth of the lattice of <!--v:th_depth_MHz-->11<!--/v--> MHz. They would shift the transition by <!--v:th_clock_diff-->17.3<!--/v--> MHz, more than the whole range of the sidebands. This shift follows the intensity across the mode and along the pulse. The transition with Δm = 0 avoids these costs.

The vector part drives the transition |1,−1⟩ → |2,−1⟩. It arises through the fine-structure splitting, so that its Rabi frequency falls as 1/Δ_R. At a fixed pulse the background then falls as 1/Δ_R as well. Both scalings hold between the excited hyperfine splittings and the fine-structure splitting of 7.12 THz. The table and Fig. 17a sum over both fine-structure lines at every detuning. Beams of σ⁺ polarization and crossed linear beams drive this transition with nearly the same Rabi frequency. The σ⁺ beams shift the transition by <!--v:th_shift_sigma-->83<!--/v--> kHz through the vector light shift. Linear beams carry no vector light shift, and their differential light shift is <!--v:th_shift_diff-->2.1<!--/v--> kHz.

At a fixed pulse the power of each beam grows as Δ_R. The table lists the background, the powers and the differential light shift of crossed linear beams against the detuning.

<!-- begin thermometry_detuning -->
| Δ_R/2π below D2 (GHz) | b, crossed linear | b / red peak (%) | Power per beam (µW) | Differential light shift (kHz) | b, clock transition |
|---|---|---|---|---|---|
| 30 | 1.0 × 10⁻³ | 34 | 6.45 and 9.71 | 38 | 3.5 × 10⁻¹ |
| 100 | 3.5 × 10⁻⁴ | 12 | 24.5 and 28.0 | 11 | 4.2 × 10⁻¹ |
| 300 | 1.3 × 10⁻⁴ | 4.3 | 74.7 and 78.0 | 3.6 | 4.7 × 10⁻¹ |
| 500 | 7.8 × 10⁻⁵ | 2.7 | 122 and 125 | 2.1 | 5.1 × 10⁻¹ |
| 1000 | 4.2 × 10⁻⁵ | 1.4 | 227 and 230 | 0.97 | 6.7 × 10⁻¹ |
| 3000 | 2.1 × 10⁻⁵ | 0.71 | 461 and 462 | 0.28 | 7.2 × 10⁻¹ |
<!-- end thermometry_detuning -->

At <!--v:th_detuning-->500<!--/v--> GHz the background is <!--v:th_b-->7.8 × 10⁻⁵<!--/v--> per atom, <!--v:th_share-->2.7<!--/v--> percent of the red peak after 10 ms. It is then comparable with a residual of 10⁻⁴ in F = 2 after step 2. A larger detuning therefore lowers the total background little. This background is that of an atom on the axis, where the beams are most intense. Averaged over the atoms of the cloud the intensity is <!--v:th_mean_profile-->67<!--/v--> percent of that on the axis. The page keeps the value on the axis as a conservative estimate. In the model both beams follow the Blackman envelope, and at its peak they carry <!--v:th_P1-->122<!--/v--> and <!--v:th_P2-->125<!--/v--> µW. The beams lower both ground states by <!--v:th_shift_common-->151<!--/v--> kHz, <!--v:th_shift_depth-->1.3<!--/v--> percent of the depth of the lattice.

The table lists the light of the design and the reason for each choice.

| Element | Design | Reason |
|---|---|---|
| Laser | One 780 nm laser at <!--v:th_lambda-->781.25<!--/v--> nm for beam 1, <!--v:th_detuning-->500<!--/v--> GHz below the D2 line. The design stabilizes its temperature to a few millikelvin | A drift of 1 GHz changes the pulse area by about <!--v:th_drift-->0.2<!--/v--> percent at fixed powers. The laser needs no lock to an atomic line. Its tuning with temperature and current and its mode hops remain to be measured |
| Two frequencies | Beam 1 drives F = 1 and has the higher frequency. Beam 2 is the first lower sideband of a fiber electro-optic modulator, below beam 1 by the frequency of the carrier plus δ. A filter keeps this sideband alone | At the field B of step 3 the carrier lies at 6834.683 MHz − (1.40 MHz/G) B to first order, before the light shifts. The carrier measured at that field sets the microwave frequency. The frequency noise of the laser cancels, up to that accumulated over the difference of the two optical paths |
| Guiding | The hollow-core fiber guides 780 nm as well as 795 nm | The model gives both beams the guided mode of the cooling light |

Beams 300 GHz below the D1 line and beams from the 1064 nm lattice laser are the alternatives.

The transition moves with the axial field by <!--v:th_field-->1.40<!--/v--> kHz/mG. A static shift of every line toward lower δ changes the reading of ⟨n⟩ by <!--v:th_bias_limit-->5<!--/v--> percent at <!--v:th_tol_three-->19, 23 and 25<!--/v--> kHz for the three clouds of the table below. It brings the inner red points toward the carrier, which the strong pulse broadens. A shift of the same size toward higher δ changes the reading by less than <!--v:th_tol_other-->0.2<!--/v--> percent. The field must therefore stay within about <!--v:th_tol_mG-->14<!--/v--> mG of its calibrated value. The carrier measured between the scans tracks a slow drift of the field.

## Optical layout and timing

Fig. 22 shows the light that the measurement adds to the optics of the cooling, and the order of one run.

![The optical layout of the Raman beams and the timing of one run](../images/thermometry_setup.png)

*__Fig. 22. The optics and the timing of the thermometry.__ (a) The Raman beams (wine), the cooling light (blue), the lattice light (red) and the detection light (olive) around the fiber. (b) The order of the light and of the axial field in one run, not to scale.*

| Element | Requirement | Reason |
|---|---|---|
| Beam 1 | enters with the cooling light, linear along an axis of the λ/4 plate | the plate leaves it linear while it makes the cooling light circular |
| Beam 2 | enters from the other end, linear and crossed with beam 1, through a beam splitter before the double pass of the cooling light | a splitter that reflects a tenth of the light costs the back-reflection two passes, a fifth of its power |
| Switches | an AOM in each beam, with the Blackman envelope on its drive | the beams must be dark during the cooling, and the envelope keeps the wings of the carrier low |
| Filter | a cavity that passes the lower sideband of the EOM | with the carrier, beam 2 alone would drive the transition by two photons of one direction, which do not see the motion |
| Order of the end of the cooling | the pump stays on for a few tens of microseconds after the cooling tones | it moves the last atoms out of \|1,0⟩ and \|1,+1⟩, mostly to F = 2, which the next pulse removes |
| Removal of F = 2 | a resonant pulse of about 20 µs | it takes out the few atoms that the cooling leaves in F = 2 |
| Field | a rise to a few gauss within about 1 ms, stable to <!--v:th_tol_mG-->14<!--/v--> mG | it separates the lines of the three sublevels of F = 1 |

## Counting statistics and occupation sensitivity

Each sideband is sampled at <!--v:th_n_side-->9<!--/v--> points from <!--v:th_from-->80<!--/v--> to <!--v:th_to-->320<!--/v--> kHz, <!--v:th_spacing-->30<!--/v--> kHz apart. Two points far from every line measure the background. The sum over the points of a sideband less the background gives its area. A point with N atoms in |1,−1⟩ carries the binomial uncertainty of its count. The atoms of a point are summed over its shots. The table gives the atoms per point for a statistical uncertainty of ±<!--v:th_precision-->20<!--/v--> percent on ⟨n⟩_R at <!--v:th_detuning-->500<!--/v--> GHz.

<!-- begin thermometry_reach -->
| Cloud | ⟨n⟩ | ⟨n⟩_R read | No atoms left in F = 2 | Residual 10⁻⁴ | Residual 10⁻³ |
|---|---|---|---|---|---|
| prediction after 10 ms | 0.018 | 0.016 | 4.0 × 10³ | 5.5 × 10³ | 1.9 × 10⁴ |
| a cloud at ⟨n⟩ = 0.05 | 0.050 | 0.046 | 1.3 × 10³ | 1.5 × 10³ | 3.2 × 10³ |
| a cloud at ⟨n⟩ = 0.1 | 0.100 | 0.092 | 6.8 × 10² | 7.3 × 10² | 1.2 × 10³ |
<!-- end thermometry_reach -->

A cloud at ⟨n⟩ = 0.05 is read as 0.05 ± 0.01 with <!--v:th_atoms_mid-->1.5 × 10³<!--/v--> atoms per point at a residual of 10⁻⁴. The <!--v:th_points-->20<!--/v--> points of one spectrum then hold <!--v:th_total_mid-->2.9 × 10⁴<!--/v--> atoms. The prediction after 10 ms needs <!--v:th_atoms_pred-->5.5 × 10³<!--/v--> atoms per point. A residual of 10⁻³ multiplies these numbers by <!--v:th_res_mid-->2.2<!--/v--> and <!--v:th_res_pred-->3.4<!--/v-->. Fig. 17b gives the atoms per point against ⟨n⟩. The ±<!--v:th_precision-->20<!--/v--> percent is one standard deviation of ⟨n⟩_R under ideal binomial counting, propagated to first order. The numbers hold for atoms spread equally over the points and for a known number of atoms in |1,−1⟩ at every shot. For the cloud at ⟨n⟩ = 0.05 the two background points count <!--v:th_bg_counts_mid-->0.52<!--/v--> atoms on average. They count none in <!--v:th_bg_zero_mid-->59<!--/v--> percent of the spectra. A joint binomial likelihood of all the points then gives the interval of ⟨n⟩. Interleaved shots without the Raman pulse measure the count in F = 2 that the removal leaves. Shots that count all the atoms calibrate their number.

The count of the atoms in F = 2 adds its own noise. With 10³ atoms per shot the red points of a cloud at ⟨n⟩ = 0.05 transfer <!--v:th_red_atoms_mid-->3.0<!--/v--> atoms on average, background included. A count noise of about <!--v:th_detect_mid-->1.7<!--/v--> atoms per shot equals their binomial noise. The table gives the atoms per point with a noisy count, at 10³ atoms per shot.

<!-- begin thermometry_detection -->
| Noise of the count per shot | prediction after 10 ms | a cloud at ⟨n⟩ = 0.05 | a cloud at ⟨n⟩ = 0.1 |
|---|---|---|---|
| none | 5.5 × 10³ | 1.5 × 10³ | 7.3 × 10² |
| 1 atom | 2.0 × 10⁴ | 3.4 × 10³ | 1.3 × 10³ |
| 2 atoms | 6.5 × 10⁴ | 9.3 × 10³ | 2.8 × 10³ |
<!-- end thermometry_detection -->

A noise of 1 atom per shot already multiplies the atoms per point after 10 ms by <!--v:th_count1_factor-->3.7<!--/v-->. The detector is therefore part of the design. Its additive noise is measured on shots without atoms.

## Systematic uncertainties in sideband thermometry

| Effect | Size in this design | Mitigation |
|---|---|---|
| The spread of ω_z across the core | Sidebands from <!--v:th_wz_cut-->93<!--/v--> to <!--v:th_wz-->301<!--/v--> kHz | The sum over the points approximates the area. The computed reading uses the same points, so that a line shape near the computed one enters both alike |
| The radial motion during the pulse | Radial periods of <!--v:th_period-->0.16 to 0.25<!--/v--> ms for the central 80 percent of the atoms, against a pulse of <!--v:th_tau-->50<!--/v--> µs | For these atoms the pulse lasts less than a third of a radial period. The propagation holds each atom at one radius. Atoms that move during the pulse change the readings of the final clouds by at most <!--v:th_moving-->0.5<!--/v--> percent |
| The wings of the carrier | \|F\|² = <!--v:th_leak-->7.5 × 10⁻⁷<!--/v--> at the inner edge of the sidebands, for a weak pulse | The Blackman envelope, whose side lobes fall below 10⁻⁵. The propagated pulse includes the carrier at the full area |
| Scattering of the Raman beams | A background of <!--v:th_b-->7.8 × 10⁻⁵<!--/v--> per atom, <!--v:th_share-->2.7<!--/v--> percent of the red peak | The detuning of <!--v:th_detuning-->500<!--/v--> GHz, and the background measured far from every line |
| The end of the cooling | The dark state holds <!--v:th_dark2-->1.3<!--/v--> percent of its atom in \|2,+1⟩ at the optimum of chapter 10 | A probe that fades before the control returns this part to \|1,−1⟩. After a sudden end the removal pulse takes it out |
| Atoms left in F = 2 after step 2 | A residual of 10⁻⁴ adds <!--v:th_res4_pred-->37<!--/v--> percent to the atoms per point after 10 ms | The removal pulse, checked with the Raman beams off |
| The axial field | The lines move by <!--v:th_field-->1.40<!--/v--> kHz/mG | A field within about <!--v:th_tol_mG-->14<!--/v--> mG of its calibrated value, and the carrier measured between the scans |
| The light shifts of the Raman beams | <!--v:th_shift_diff-->2.1<!--/v--> kHz on the transition and <!--v:th_shift_common-->151<!--/v--> kHz on both ground states | The shift of the transition lies far below the <!--v:th_tol_min-->19<!--/v--> kHz that biases the reading by 5 percent |
| Saturation | The pulse transfers <!--v:th_axis01-->0.76<!--/v--> on the axis from n = 0 | The transfers come from the propagated pulse. Near the ground state M₁₀ = M₀₁, so that both sidebands saturate alike. ⟨n⟩_R changes by <!--v:th_sat-->2.0<!--/v--> percent between A = <!--v:th_scan_lo-->4<!--/v--> and <!--v:th_scan_hi-->12<!--/v--> |
| Shot noise | <!--v:th_atoms_pred-->5.5 × 10³<!--/v--> atoms per point after 10 ms under ideal counting | Repeated shots at each point |

## Spectral observables and model predictions

| Observable | Prediction | Experimental constraint |
|---|---|---|
| The outer edge of the blue sideband | The spacing of the two lowest levels on the axis is <!--v:th_w01-->299<!--/v--> kHz. The harmonic site gives ω_z/2π = <!--v:th_wz-->301<!--/v--> kHz, which grows as the square root of the lattice power | Whether the guided mode of the model holds. A weaker or smaller mode moves the edge. A displaced mode need not, and the near-field images test its position |
| The shape of the sidebands | The spread of p(r) over the atoms | It constrains the intensity profile across the core, together with the near-field images of the mode. A flatter mode, as measured ([README, Fig. 6](../README.md#apparatus)), sharpens the edge |
| R_sb against the cooling time | The table above | The cooling rate, and the level at which ⟨n⟩ settles |
| The survival after 10 ms | <!--v:th_lost-->2.1<!--/v--> percent of the atoms lost | With the initial occupations, a bound on how much the loss of hot atoms lowers R_sb |
| R_sb against the two-photon detuning of the cooling | The narrow resonance of the Fano figure of each chapter | Whether the measured optimum and width are those of this resonance |
| R_sb against the axial field | The [two optima of the field](MEASUREMENT.md#low-field-and-high-field-operating-points) | The shielding that the optimum near zero field needs |

## Alternative measurements of axial motion

Four methods read the axial motion without Raman beams. The table lists what each one gives.

| Method | What it reads |
|---|---|
| A microwave transition with Δm = 0, such as \|1,−1⟩ → \|2,−1⟩ | The carrier alone, since its Lamb–Dicke parameter is <!--v:th_eta_mw-->2 × 10⁻⁶<!--/v-->. It calibrates the axial field. The clock pair itself differs by Δm = 2 and needs a microwave and a radio-frequency photon. |
| A microwave transition in a slightly state-dependent lattice | Its motional sidebands, since the two states then see different lattices. In a standing wave this method read the axial ground-state population of Cs atoms after EIT cooling [6]. Here it would need a circular component of the lattice light, which shifts the sublevels as a field would ([Sect. T.19](../theory/d1_line.md#t19-the-light-shifts-of-the-lattice)) |
| [Modulation of the lattice power](#lattice-noise-and-parametric-heating) near 2ω_z | ω_z and its spread across the core, through the loss of atoms |
| Lowering the lattice until the upper axial levels spill | The population of the lowest levels, mixed with the radial energy that also sets the spilling |

Only the state-dependent lattice gives ⟨n⟩ of a cloud near the ground state, and it changes the lattice that the cooling uses. The modulation of the lattice gives a first value of ω_z before the Raman beams are installed. Near the ground state it drives the transition n = 0 → 2, at <!--v:th_nu02_cut-->184<!--/v--> kHz at the edge of the trapped population and <!--v:th_nu02-->596<!--/v--> kHz on the axis. The sites are anharmonic, so these lie a few kHz below twice the spacing of n = 0 → 1. They are spacings of the levels. The loss spectrum also depends on the depth and the duration of the modulation. The Raman spectrum then refines the value and adds ⟨n⟩.

## Lattice noise and parametric heating

The depth of the lattice sets every trap frequency. Its fluctuations reach the motion in two ways [5]. Let S(f) be the one-sided spectral density of the fractional fluctuation of the depth. It equals that of the power when both beams carry the same noise. A fluctuation of the depth changes the spring constant of a motion of frequency ν and drives n → n ± 2. A displacement of the sites with the density S_x(f) drives n → n ± 1. Both densities are per hertz, and the mean occupation grows as

```math
\frac{d\langle n\rangle}{dt} = \pi^{2}\nu^{2} S(2\nu)\left(\langle n\rangle + \frac{1}{2}\right) + \frac{m (2\pi\nu)^{3}}{4\hbar} S_x(\nu), \qquad S_x = \frac{S_\varphi}{4k_{\rm L}^{2}}. \qquad (3)
```

The sites move by φ/2k_L when the relative phase φ of the two lattice beams changes, with k_L = 2π/(1064 nm) and S_φ the density of φ. The cooling relaxes ⟨n⟩ toward its stationary value n_ss. On the axis n_ss = <!--v:th_par_nss-->4.5 × 10⁻³<!--/v-->, and the decay of ⟨n⟩ − n_ss slows from <!--v:th_par_Wearly-->1400<!--/v--> s⁻¹ between 1 and 2 ms to W = <!--v:th_par_W-->260<!--/v--> s⁻¹ over the last 5 ms of [chapter 7](../chapters/07_f1_interference/README.md). Each term of Eq. (3) divided by W is the rise of the stationary ⟨n⟩. The slower rate gives the larger rise and therefore the stricter levels. Over the last 3 ms the rate is <!--v:th_par_Wlate-->210<!--/v--> s⁻¹, so the decay has not settled to one rate. The levels are therefore estimates with one rate and one source of noise at a time. The chapters leave the noise of the lattice out ([Conventions](../START_HERE.md#conventions)). The table gives the levels below which that holds and the uses of a deliberate modulation.

| Modulation or noise of the lattice | What it gives |
|---|---|
| A weak modulation of the depth swept near 2ω_z/2π | The transition n = 0 → 2, at <!--v:th_nu02-->596<!--/v--> kHz on the axis and down to <!--v:th_nu02_cut-->184<!--/v--> kHz at the cut. At resonance the atoms heat or leave the lattice. |
| A modulation of the depth near 2ω_r/2π | The radial frequency, 2 × <!--v:th_par_nur-->3.3<!--/v--> kHz on the axis. It is lower for the atoms that reach the anharmonic edge of the core. |
| A calibrated white noise of the depth across the transitions n = 0 → 2 of the cloud | A test of the cooling near the stationary state, through the change of the ratio of the sidebands. On the axis <!--v:th_par_Sprobe-->−116<!--/v--> dB/Hz doubles the stationary ⟨n⟩ at the rate W. Across the core the response is a mean over the sites. |
| Noise of the depth near 2ω_z/2π = <!--v:th_par_2nuz-->602<!--/v--> kHz | At most <!--v:th_par_Sz-->−126<!--/v--> dB/Hz, which raises the stationary ⟨n⟩ on the axis by <!--v:th_par_rise-->10<!--/v--> percent. |
| Noise of the relative phase of the two beams near ω_z/2π = <!--v:th_wz-->301<!--/v--> kHz | At most <!--v:th_par_Lphi-->−145<!--/v--> dBc/Hz of single-sideband phase noise for the same rise. The drives of the two acousto-optic modulators add their phase noise. The frequency noise of the laser adds across the difference ΔL of the two optical paths. It must stay below <!--v:th_par_nu1m-->4<!--/v--> Hz/√Hz × (1 m/ΔL). |
| Noise of the depth at <!--v:th_par_2nur-->6.7<!--/v--> kHz | At most <!--v:th_par_Sr-->−71<!--/v--> dB/Hz, which raises the radial energy by <!--v:th_par_rise-->10<!--/v--> percent in 10 ms. The light does not cool the radial motion. |
| The beat of two tones on the acousto-optic modulator | For traveling waves the beat of copropagating light modulates a light shift that is uniform along the fiber. It then drives no axial motion. Light that is back-reflected adds a standing wave along the fiber, and its modulation can drive the axial motion. The radial gradient of the modulated light shift drives the radial motion when the beat or its double lies near 2ω_r/2π. |

The fall of ω_z across the core constrains the profile p(r) of the guided light, together with the near-field images of the mode. The same profile sets how far the narrow resonance moves from the red sideband across the cloud ([chapter 8](../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). Two tones on the acousto-optic modulator can cool at these offsets ([planned chapter on two tones](planned/37_two_aom_tones.md)). The loss spectrum therefore tests the spread that they address before the Raman beams are installed. The change of the ratio of the sidebands under a calibrated noise of the depth would then be compared with the response that the model predicts for the trapped cloud. The noise levels are specifications for the lattice laser, the stabilization of its power and the drives of its modulators.

## Reproduction

`.venv/bin/python tools/thermometry.py` computes the spectra, the background of the Raman beams and the reach into [`images/thermometry.json`](../images/thermometry.json). It draws Figs. 16 and 17. With `--clouds` it reads the final clouds of chapters 11 to 13 into [`images/thermometry_clouds.json`](../images/thermometry_clouds.json), and with `--draw` it draws Fig. 22. `.venv/bin/python tools/thermometry.py --self-test` checks the identities that this page rests on, the selection rules of the two Raman transitions and the variance of the reading.

## References

1. C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
2. A. M. Kaufman, B. J. Lester, and C. A. Regal, Phys. Rev. X **2**, 041014 (2012).
3. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
4. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
5. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
6. T. Kampschulte, W. Alt, S. Manz, M. Martinez-Dorantes, R. Reimann, S. Yoon, D. Meschede, M. Bienert, and G. Morigi, Phys. Rev. A **89**, 033404 (2014).
