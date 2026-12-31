# 15. Raman thermometry

<!-- begin nav -->
[← 14. Polarization purity](../14_polarization/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [16. Returned light and lattice power →](../16_light_powers/README.md)
<!-- end nav -->

The earlier chapters predict the mean axial occupation ⟨n⟩ of the atoms in the lattice inside the fiber. Inside the core the cloud cannot be imaged after a free expansion. Raman sideband spectroscopy therefore measures ⟨n⟩ in the trap [1, 2]. Inside a hollow-core fiber it has given ⟨n⟩ = 0.25 after Raman sideband cooling [3]. This chapter designs the measurement for the apparatus. It computes the spectra that both lines should give, and the value that the pulse gives for every final cloud.

## Optics and timing

![The optical layout of the Raman beams and the timing of one run](images/fig1_setup.png)

*__Fig. 15.1. The optics and the timing of the thermometry.__ (a) The Raman beams (wine), the cooling light (blue), the lattice light (red) and the detection light (olive) around the fiber. (b) The order of the light and of the axial field in one run, not to scale.*

Two Raman beams travel along the fiber in opposite directions and drive the transition |1,−1⟩ → |2,−1⟩ (Fig. 15.1a). One 780 nm laser at <!--v:th_lambda-->781.25<!--/v--> nm supplies both, <!--v:th_detuning-->500<!--/v--> GHz below the D2 line. Beam 1 drives F = 1 and enters with the cooling light. Beam 2 is the lower sideband of an electro-optic modulator and enters from the other end. A cavity filters out its carrier, since carrier and sideband together would drive the transition by two photons of one direction, which do not depend on the motion. The two linear polarizations are crossed.

One run follows Fig. 15.1b. After the cooling the pump stays on a little longer and moves the last atoms out of |1,0⟩ and |1,+1⟩, mostly to F = 2. A resonant pulse then removes the atoms in F = 2. The axial field rises to a few gauss within about 1 ms, which separates the lines of the three sublevels of F = 1 by 1.40 MHz/G. The Raman pulse transfers atoms on the carrier or on one sideband. The detection counts the atoms in F = 2 and then those in F = 1. Runs without the removal and the Raman pulse give the survival.

The laser needs a temperature stable to a few millikelvin and no lock to an atomic line. A drift of 1 GHz changes the area of the pulse by about <!--v:th_drift-->0.2<!--/v--> percent. The frequency noise of the laser cancels between the two beams, up to that accumulated over the difference of their paths.

## Red-to-blue sideband ratio

A weak Raman pulse of envelope w(t) and area A transfers an atom at the distance r from the axis from the axial level n to the level m with the probability

```math
P_{n\to m}(\delta) = \frac{A^{2}}{4} p(r)^{2} M_{nm} \left|F(\delta-\delta_{nm})\right|^{2}, \qquad M_{nm} = \left|\langle m|e^{i\eta_R(a+a^{\dagger})}|n\rangle\right|^{2}. \qquad (15.1)
```

Here p(r) is the profile of the [guided mode](../../docs/APPARATUS.md#the-guided-mode), δ_nm the frequency of the transition in the local site and F the Fourier transform of w, with F(0) = 1. The beams counter-propagate, so that the Lamb–Dicke parameter η_R is twice that of one photon, <!--v:th_eta-->0.22<!--/v--> on the axis. The area of a sideband is its integral over δ. The ratio R_sb of the red area (m = n − 1) to the blue area (m = n + 1) gives the occupation,

```math
R_\mathrm{sb} = \frac{\sum_n p_n M_{n,n-1}}{\sum_n p_n M_{n,n+1}} = \frac{\langle n\rangle}{\langle n\rangle+1}, \qquad \langle n\rangle_R = \frac{R_\mathrm{sb}}{1-R_\mathrm{sb}}. \qquad (15.2)
```

For a thermal distribution Eq. (15.2) is exact at any η_R, through $`p_{n+1} = q p_n`$ and the symmetry of M. For any other distribution it holds at leading order in η_R.

## The spectra of both lines

![The transfer of the Raman pulse against its detuning before and after the cooling, for the design on the D2 line and for the cloud of the D1 line](images/fig2_spectra.png)

*__Fig. 15.2. The Raman spectra of the two lines.__ The transfer per atom of the pulse of the design, <!--v:th_tau-->50<!--/v--> µs long, against the two-photon detuning δ. The dashed line holds before the cooling. The solid lines are the atoms in |1,−1⟩ after 10 ms. (a) The D2 line with the second tone on the EOM ([chapter 13](../13_second_drive/README.md)). (b) The D1 line without a pump ([chapter 10](../10_trajectories/README.md)). Circles mark the sampled points, and the gray band is the background of the Raman beams and of the atoms left in F = 2.*

Before the cooling the red sideband is nearly as strong as the blue one. After 10 ms its highest point falls from <!--v:sp_red_start-->0.16<!--/v--> to <!--v:sp_red_d2-->5.5 × 10⁻³<!--/v--> for the design of [chapter 13](../13_second_drive/README.md) and to <!--v:sp_red_d1-->1.8 × 10⁻³<!--/v--> for the cloud of the D1 line. The two clouds also differ in the pump, so that these numbers do not compare the lines. The blue sideband keeps <!--v:sp_blue_d2-->0.24<!--/v--> and <!--v:sp_blue_d1-->0.25<!--/v-->. The red peak of the design of chapter 13 therefore lies far above the background, and that of the D1 line about ten times above it.

Each sideband spreads from <!--v:th_wz-->301<!--/v--> kHz on the axis to <!--v:th_wz_cut-->93<!--/v--> kHz at the edge of the trapped population, since the axial frequency follows the local depth. Its outer edge comes from the atoms on the axis and tests the guided mode of the model. The carrier stays narrow, because the lattice shifts the two ground states nearly alike.

The areas weight each site by p(r)²M, which is largest near the axis. With all the atoms of the cloud of chapter 10 taken in |1,−1⟩ the pulse gives ⟨n⟩_R = <!--v:th_nR10-->1.63 × 10⁻²<!--/v-->, <!--v:th_bias10-->7<!--/v--> percent below ⟨n⟩ = <!--v:th_n10c3-->1.75 × 10⁻²<!--/v-->. The reading depends on where the hot atoms are. With the same ⟨n⟩ at every radius it is exact within <!--v:th_spread_even-->0.1<!--/v--> percent. It is <!--v:th_spread_low-->22<!--/v--> percent low if ⟨n⟩ rises as 1/p(r) toward the edge, and <!--v:th_spread_high-->14<!--/v--> percent high if ⟨n⟩ falls as p(r).

## The reading of the final clouds

![The mean occupation of all the atoms, of the atoms in 1,−1 and the reading of the pulse for the eight final clouds, with the share of the atoms in 1,−1 and the atoms per point](images/fig3_clouds.png)

*__Fig. 15.3. The reading of the final clouds of [chapters 11 to 13](../11_d2_line/README.md).__ (a) ⟨n⟩ after 10 ms of all the atoms and of the atoms in |1,−1⟩, and the value that the pulse of the design gives. (b) The share of the atoms in |1,−1⟩, the sublevel that the pulse addresses. (c) The atoms per point that give ⟨n⟩ to ±<!--v:th_precision-->20<!--/v--> percent.*

With a pump nearly every atom is in |1,−1⟩, and the reading is <!--v:th_clouds_pump-->0.6 to 0.8<!--/v--> times ⟨n⟩ of all the atoms (Fig. 15.3). The few atoms in the other sublevels have a high ⟨n⟩ and cause most of the difference. For the D2 line with the second tone the pulse gives <!--v:th_clouds_now-->0.8<!--/v--> times ⟨n⟩ and needs <!--v:th_atoms_now-->3.6 × 10³<!--/v--> atoms per point.

Without a pump and near zero field more of the atoms are in other sublevels. On the D1 line these hold about half of ⟨n⟩, and the pulse gives <!--v:th_clouds_d1-->0.5<!--/v--> times ⟨n⟩. On the D2 line <!--v:th_clouds_d2_share-->51<!--/v--> percent of the atoms are in |1,−1⟩, and the pulse gives <!--v:th_clouds_d2-->0.8<!--/v--> times ⟨n⟩. A second pulse on |1,0⟩ → |2,0⟩ measures the atoms in |1,0⟩.

A test of the model therefore compares the measured areas with the computed ones.

Impure light moves atoms out of |1,−1⟩ ([chapter 14](../14_polarization/README.md)). At an extinction ratio of 20 dB <!--v:im_share_d2-->92<!--/v--> percent of the atoms of the D2 design stay in it, and their ⟨n⟩ is <!--v:im_over_d2-->1.0<!--/v--> times that of the cloud. On the D1 line without a pump only <!--v:im_share_d1-->31<!--/v--> percent stay, and their ⟨n⟩ is <!--v:im_over_d1-->1.4<!--/v--> times higher than the mean. The populations of the sublevels must then be measured as well.

With other powers of the light and of the lattice, or from another initial temperature, the reading keeps its meaning. The atoms in |1,−1⟩ have <!--v:ad_lo_d2-->0.8<!--/v--> to <!--v:ad_hi_d2-->0.9<!--/v--> times the ⟨n⟩ of the cloud of the D2 design ([appendix](APPENDIX.md#c-the-addressed-atoms-against-the-conditions-of-the-apparatus)).

## Raman transition and optical detuning

![The background of the Raman beams and the light shift of the transition against their detuning](images/fig4_background.png)

*__Fig. 15.4. The choice of the Raman transition.__ For the pulse that transfers <!--v:th_blue-->0.2<!--/v--> at the highest blue point after 10 ms: (a) the share of the atoms that the Raman beams scatter into F = 2, and (b) the light shift of the transition. The circles mark the design at <!--v:th_detuning-->500<!--/v--> GHz.*

The transition |1,−1⟩ → |2,−1⟩ is driven by the vector part of the two-photon coupling. Its Rabi frequency falls as 1/Δ_R, and at a fixed pulse the background falls as 1/Δ_R as well (Fig. 15.4a). At <!--v:th_detuning-->500<!--/v--> GHz the background is <!--v:th_b-->7.8 × 10⁻⁵<!--/v--> per atom, <!--v:th_share-->2.7<!--/v--> percent of the red peak. It is then comparable with a residual of 10⁻⁴ in F = 2, so that a larger detuning has little effect. At the peak of the pulse the two beams carry <!--v:th_P1-->122<!--/v--> and <!--v:th_P2-->125<!--/v--> µW. They lower both ground states by <!--v:th_shift_common-->151<!--/v--> kHz, <!--v:th_shift_depth-->1.3<!--/v--> percent of the depth of the lattice, and shift the transition by <!--v:th_shift_diff-->2.1<!--/v--> kHz. Beams of σ⁺ polarization would shift it by <!--v:th_shift_sigma-->83<!--/v--> kHz through the vector light shift.

The clock transition |1,−1⟩ → |2,+1⟩ needs Δm = 2, which the coupling reaches through the hyperfine splitting of the excited states alone. Its Rabi frequency falls as fast as the scattering, and its background is <!--v:th_clock_ratio-->174<!--/v--> times the red peak. Its two beams would need <!--v:th_clock_P1-->1292<!--/v--> and <!--v:th_clock_P2-->589<!--/v--> mW.

The pulse of the design has the area A = <!--v:th_area-->9.7<!--/v--> and a two-photon Rabi frequency of at most <!--v:th_rabi-->73<!--/v--> kHz on the axis. It transfers an atom in n = 0 on the axis with the probability <!--v:th_axis01-->0.76<!--/v-->, so that it is far from weak. The transfers of Figs. 15.2, 15.3 and 15.5 therefore come from propagating the pulse at each site, over both internal states and the lowest <!--v:th_levels-->10<!--/v--> axial levels.

## Counting statistics and occupation sensitivity

![The atoms per point against the mean occupation and against the noise of the count](images/fig5_reach.png)

*__Fig. 15.5. Number of atoms for the measurement.__ The atoms per point of the spectrum that give ⟨n⟩ to ±<!--v:th_precision-->20<!--/v--> percent. (a) Against ⟨n⟩, for three fractions of the atoms left in F = 2 by the removal pulse. The circles mark the cloud after 10 ms and a cloud at ⟨n⟩ = 0.05. (b) Against the noise of the count, with 10³ atoms per shot and 10⁻⁴ left in F = 2. The vertical line marks the noise of a count by absorption.*

Each sideband is sampled at <!--v:th_n_side-->9<!--/v--> points from <!--v:th_from-->80<!--/v--> to <!--v:th_to-->320<!--/v--> kHz, and two points far from every line measure the background. The cloud after 10 ms needs <!--v:th_atoms_pred-->5.5 × 10³<!--/v--> atoms per point for ±<!--v:th_precision-->20<!--/v--> percent on ⟨n⟩_R (Fig. 15.5a). A cloud at ⟨n⟩ = 0.05 needs <!--v:th_atoms_mid-->1.5 × 10³<!--/v-->, and the <!--v:th_points-->20<!--/v--> points of its spectrum <!--v:th_total_mid-->2.9 × 10⁴<!--/v--> atoms in all. With 10⁻³ of the atoms left in F = 2, compared with 10⁻⁴, the first number grows <!--v:th_res_pred-->3.4<!--/v--> times.

The noise of the count is part of the design. With 10³ atoms per shot the red points of a cloud at ⟨n⟩ = 0.05 transfer <!--v:th_red_atoms_mid-->3.0<!--/v--> atoms on average. A noise of one atom per shot multiplies the atoms per point after 10 ms by <!--v:th_count1_factor-->3.7<!--/v--> (Fig. 15.5b).

The atoms are counted by the light that they absorb on |2,+2⟩ → |3′,+3⟩, after a pulse that pumps them to |2,+2⟩. An atom on the axis takes the share κ₁ of a weak resonant probe. It scatters N_ph photons, and the share η_d of the light is detected. The shot noise of the light then gives the count the noise

```math
\sigma_\mathrm{atoms} = \frac{1}{\sqrt{\kappa_1 \eta_d N_\mathrm{ph}}}, \qquad \kappa_1 = \frac{3\lambda^2}{2\pi} \frac{I(0)}{P}. \qquad (15.3)
```

Here κ₁ is <!--v:th_od-->5.0 × 10⁻⁴<!--/v-->. With <!--v:th_photons-->500<!--/v--> photons per atom and η_d = 0.5 the noise is <!--v:th_count_noise-->2.8<!--/v--> atoms per shot, and the recoil of the photons adds <!--v:th_count_heat-->34<!--/v--> percent of the depth of the trap. The spectrum of a cloud at ⟨n⟩ = 0.05 then takes about <!--v:th_shots-->340<!--/v--> shots at 10³ atoms per shot. With 10⁴ atoms per shot one shot per point is enough. The number of atoms in the core therefore sets the time of the measurement.

These numbers assume binomial counts and a known number of atoms at every shot. Where the background counts are few, a joint likelihood of all the points gives the interval of ⟨n⟩.

## Systematic uncertainties in sideband thermometry

![The change of the reading by each systematic effect](images/fig6_budget.png)

*__Fig. 15.6. The systematic effects in the reading after 10 ms.__ Filled circles: the bias from atoms that are hotter away from the axis, which the model computes. Open squares: the largest change by each other effect. The dashed line is the statistical goal of ±<!--v:th_precision-->20<!--/v--> percent.*

The largest effect is the distribution of the hot atoms (Fig. 15.6). In chapter 10 the population outside n = 0 is <!--v:th_tail-->15<!--/v--> percent below ⟨n⟩, against <!--v:th_tail_thermal-->2<!--/v--> percent for a thermal distribution. A few hot atoms thus carry part of ⟨n⟩. The reading of a cloud with such atoms is <!--v:th_tail_lo-->17<!--/v--> to <!--v:th_tail_hi-->19<!--/v--> percent too low.

The axial field moves every line by <!--v:th_field-->1.40<!--/v--> kHz/mG. A shift toward lower δ brings the inner red points toward the carrier, which the strong pulse broadens. The field must stay within about <!--v:th_tol_mG-->14<!--/v--> mG of its calibrated value. The carrier measured between the scans tracks a slow drift.

The atoms move across the core during the pulse, with radial periods of <!--v:th_period-->0.16 to 0.25<!--/v--> ms against <!--v:th_tau-->50<!--/v--> µs. This changes the reading by at most <!--v:th_moving-->0.5<!--/v--> percent against atoms held at their distance. In the 1 ms between the cooling and the pulse, while the field rises, the atoms move on and keep their axial levels. This raises the reading by at most <!--v:th_delayed-->6<!--/v--> percent, and changes that of the design of chapter 13 by <!--v:th_delayed_now-->2<!--/v--> percent.

The noise of the lattice and two further measurements are in the [appendix](APPENDIX.md), and the numerical checks in the [validation](VALIDATION.md).

## References

1. C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
2. A. M. Kaufman, B. J. Lester, and C. A. Regal, Phys. Rev. X **2**, 041014 (2012).
3. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
4. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
