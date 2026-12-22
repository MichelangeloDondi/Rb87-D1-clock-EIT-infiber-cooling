# Sideband thermometry inside the fiber

[← README](../README.md) · [Measurements](MEASUREMENT.md) · [The apparatus](APPARATUS.md) · [Index](INDEX.md)

The study predicts the mean axial occupation ⟨n⟩ of the atoms held in the lattice inside the fiber ([chapters 10 to 13](../README.md#chapters)). Inside the core the cloud cannot be imaged after a free expansion. Raman sideband spectroscopy reads ⟨n⟩ in the trap instead [1, 2]. Inside a hollow-core fiber it has read ⟨n⟩ = 0.25 after Raman sideband cooling [3]. This page designs the measurement for the present apparatus and computes the spectrum that it should record.

## Raman pulse sequence

![The optical layout of the Raman beams and the timing of one run](../images/thermometry_setup.png)

*__Fig. 1. The optics and the timing of the thermometry.__ (a) The Raman beams (wine), the cooling light (blue), the lattice light (red) and the detection light (olive) around the fiber. (b) The order of the light and of the axial field in one run, not to scale.*

Two Raman beams travel along the fiber in opposite directions and drive the transition |1,−1⟩ → |2,−1⟩ (Fig. 1a). One 780 nm laser at <!--v:th_lambda-->781.25<!--/v--> nm supplies both, <!--v:th_detuning-->500<!--/v--> GHz below the D2 line. Beam 1 drives F = 1 and enters with the cooling light. Beam 2 is the lower sideband of an electro-optic modulator and enters from the other end. A cavity filters out its carrier, since carrier and sideband together would drive the transition by two photons of one direction, which do not see the motion. The two linear polarizations are crossed.

One run follows Fig. 1b. After the cooling the pump stays on a little longer and moves the last atoms out of |1,0⟩ and |1,+1⟩, mostly to F = 2. A resonant pulse then removes the atoms in F = 2. The axial field rises to a few gauss within about 1 ms, which separates the lines of the three sublevels of F = 1 by 1.40 MHz/G. The Raman pulse transfers atoms on the carrier or on one sideband. The detection counts the atoms in F = 2 and then those in F = 1. Runs without the removal and the Raman pulse give the survival.

The laser needs a temperature stable to a few millikelvin and no lock to an atomic line. A drift of 1 GHz changes the area of the pulse by about <!--v:th_drift-->0.2<!--/v--> percent. The frequency noise of the laser cancels between the two beams, up to that accumulated over the difference of their paths.

## Red-to-blue sideband ratio

A weak Raman pulse of envelope w(t) and area A transfers an atom at the distance r from the axis from the axial level n to the level m with the probability

```math
P_{n\to m}(\delta) = \frac{A^{2}}{4} p(r)^{2} M_{nm} \left|F(\delta-\delta_{nm})\right|^{2}, \qquad M_{nm} = \left|\langle m|e^{i\eta_R(a+a^{\dagger})}|n\rangle\right|^{2}. \qquad (1)
```

Here p(r) is the profile of the [guided mode](APPARATUS.md#the-guided-mode), δ_nm the frequency of the transition in the local site and F the Fourier transform of w, with F(0) = 1. The beams counter-propagate, so that the Lamb–Dicke parameter η_R is twice that of one photon, <!--v:th_eta-->0.22<!--/v--> on the axis. The area of a sideband is its integral over δ. The ratio R_sb of the red area (m = n − 1) to the blue area (m = n + 1) gives the occupation,

```math
R_\mathrm{sb} = \frac{\sum_n p_n M_{n,n-1}}{\sum_n p_n M_{n,n+1}} = \frac{\langle n\rangle}{\langle n\rangle+1}, \qquad \langle n\rangle_R = \frac{R_\mathrm{sb}}{1-R_\mathrm{sb}}. \qquad (2)
```

For a thermal distribution Eq. (2) is exact at any η_R, through $`p_{n+1} = q p_n`$ and the symmetry of M. For any other distribution it holds at leading order in η_R.

## Predicted Raman spectrum

![The Raman spectrum of the trapped cloud before and after the cooling, and the ratio of its sidebands against the cooling time](../images/thermometry.png)

*__Fig. 2. The Raman spectrum of the trapped cloud of chapter 10.__ (a) The transfer per atom of a weak Blackman pulse of <!--v:th_tau-->50<!--/v--> µs against the two-photon detuning δ, before the cooling (dashed) and after 10 ms (solid). The dotted lines mark ±ω_z on the axis. (b) The ratio of the red to the blue area against the cooling time: Eq. (2) with ⟨n⟩(t) of chapter 10 (line) and the ratio of the areas of the spectra of (a) (circles).*

Each sideband spreads from <!--v:th_wz-->301<!--/v--> kHz on the axis to <!--v:th_wz_cut-->93<!--/v--> kHz at the edge of the trapped population, since the axial frequency follows the local depth. Its outer edge comes from the atoms on the axis and tests the guided mode of the model. The carrier stays narrow, because the lattice shifts the two ground states nearly alike. Before the cooling the red sideband is nearly as strong as the blue one. After 10 ms its area is <!--v:th_r10-->1.6<!--/v--> percent of the blue area.

The areas weight each site by p(r)²M, which is largest near the axis. For the cloud of chapter 10 the pulse of the design reads ⟨n⟩_R = <!--v:th_nR10-->1.63 × 10⁻²<!--/v-->, <!--v:th_bias10-->7<!--/v--> percent below ⟨n⟩ = <!--v:th_n10c3-->1.75 × 10⁻²<!--/v-->. The reading depends on where the hot atoms are. With the same ⟨n⟩ at every radius it is exact within <!--v:th_spread_even-->0.1<!--/v--> percent. It is <!--v:th_spread_low-->22<!--/v--> percent low if ⟨n⟩ rises as 1/p(r) toward the edge, and <!--v:th_spread_high-->14<!--/v--> percent high if ⟨n⟩ falls as p(r).

## Thermometry of the final clouds

![The mean occupation of all the atoms, of the atoms in 1,−1 and the reading of the pulse for the eight final clouds, with the share of the atoms in 1,−1 and the atoms per point](../images/thermometry_clouds.png)

*__Fig. 3. The reading of the final clouds of [chapters 11 to 13](../chapters/11_d2_line/README.md).__ (a) ⟨n⟩ after 10 ms of all the atoms and of the atoms in |1,−1⟩, and the value that the pulse of the design reads. (b) The share of the atoms in |1,−1⟩, the sublevel that the pulse addresses. (c) The atoms per point that read ⟨n⟩ to ±<!--v:th_precision-->20<!--/v--> percent.*

With a pump nearly every atom is in |1,−1⟩, and the reading is <!--v:th_clouds_pump-->0.6 to 0.8<!--/v--> times ⟨n⟩ of all the atoms (Fig. 3). The few atoms in the other sublevels are hot and make most of the difference. For the D2 line with the second tone the pulse reads <!--v:th_clouds_now-->0.7<!--/v--> times ⟨n⟩ and needs <!--v:th_atoms_now-->2.6 × 10³<!--/v--> atoms per point.

Without a pump and near zero field more of the atoms are in other sublevels. On the D1 line these hold about half of ⟨n⟩, and the pulse reads <!--v:th_clouds_d1-->0.5<!--/v--> times ⟨n⟩. On the D2 line <!--v:th_clouds_d2_share-->48<!--/v--> percent of the atoms are in |1,−1⟩, and the pulse reads <!--v:th_clouds_d2-->0.7<!--/v--> times ⟨n⟩. A second pulse on |1,0⟩ → |2,0⟩ reads the atoms in |1,0⟩.

A test of the model therefore compares the measured areas with the computed ones.

## Raman transition and optical detuning

![The background of the Raman beams and the light shift of the transition against their detuning](../images/thermometry_background.png)

*__Fig. 4. The choice of the Raman transition.__ For the pulse that transfers <!--v:th_blue-->0.2<!--/v--> at the highest blue point after 10 ms: (a) the share of the atoms that the Raman beams scatter into F = 2, and (b) the light shift of the transition. The circles mark the design at <!--v:th_detuning-->500<!--/v--> GHz.*

The transition |1,−1⟩ → |2,−1⟩ is driven by the vector part of the two-photon coupling. Its Rabi frequency falls as 1/Δ_R, and at a fixed pulse the background falls as 1/Δ_R as well (Fig. 4a). At <!--v:th_detuning-->500<!--/v--> GHz the background is <!--v:th_b-->7.8 × 10⁻⁵<!--/v--> per atom, <!--v:th_share-->2.7<!--/v--> percent of the red peak. It is then comparable with a residual of 10⁻⁴ in F = 2, so that a larger detuning gains little. At the peak of the pulse the two beams carry <!--v:th_P1-->122<!--/v--> and <!--v:th_P2-->125<!--/v--> µW. They lower both ground states by <!--v:th_shift_common-->151<!--/v--> kHz, <!--v:th_shift_depth-->1.3<!--/v--> percent of the depth of the lattice, and shift the transition by <!--v:th_shift_diff-->2.1<!--/v--> kHz. Beams of σ⁺ polarization would shift it by <!--v:th_shift_sigma-->83<!--/v--> kHz through the vector light shift.

The clock transition |1,−1⟩ → |2,+1⟩ needs Δm = 2, which the coupling reaches through the hyperfine splitting of the excited states alone. Its Rabi frequency falls as fast as the scattering, and its background is <!--v:th_clock_ratio-->174<!--/v--> times the red peak. Its two beams would need <!--v:th_clock_P1-->1292<!--/v--> and <!--v:th_clock_P2-->589<!--/v--> mW.

The pulse of the design has the area A = <!--v:th_area-->9.7<!--/v--> and a two-photon Rabi frequency of at most <!--v:th_rabi-->73<!--/v--> kHz on the axis. It transfers an atom in n = 0 on the axis with the probability <!--v:th_axis01-->0.76<!--/v-->, so that it is far from weak. The transfers of Figs. 3 to 5 therefore come from propagating the pulse at each site, over both internal states and the lowest <!--v:th_levels-->10<!--/v--> axial levels.

## Counting statistics and occupation sensitivity

![The atoms per point against the mean occupation and against the noise of the count](../images/thermometry_reach.png)

*__Fig. 5. The atoms that the measurement needs.__ The atoms per point of the spectrum that read ⟨n⟩ to ±<!--v:th_precision-->20<!--/v--> percent. (a) Against ⟨n⟩, for three fractions of the atoms left in F = 2 by the removal pulse. The circles mark the cloud after 10 ms and a cloud at ⟨n⟩ = 0.05. (b) Against the noise of the count, with 10³ atoms per shot and 10⁻⁴ left in F = 2.*

Each sideband is sampled at <!--v:th_n_side-->9<!--/v--> points from <!--v:th_from-->80<!--/v--> to <!--v:th_to-->320<!--/v--> kHz, and two points far from every line measure the background. The cloud after 10 ms needs <!--v:th_atoms_pred-->5.5 × 10³<!--/v--> atoms per point for ±<!--v:th_precision-->20<!--/v--> percent on ⟨n⟩_R (Fig. 5a). A cloud at ⟨n⟩ = 0.05 needs <!--v:th_atoms_mid-->1.5 × 10³<!--/v-->, and the <!--v:th_points-->20<!--/v--> points of its spectrum <!--v:th_total_mid-->2.9 × 10⁴<!--/v--> atoms in all. With 10⁻³ instead of 10⁻⁴ left in F = 2 the first number grows <!--v:th_res_pred-->3.4<!--/v--> times.

The noise of the count is part of the design. With 10³ atoms per shot the red points of a cloud at ⟨n⟩ = 0.05 transfer <!--v:th_red_atoms_mid-->3.0<!--/v--> atoms on average. A noise of one atom per shot multiplies the atoms per point after 10 ms by <!--v:th_count1_factor-->3.7<!--/v--> (Fig. 5b). These numbers assume binomial counts and a known number of atoms at every shot. Where the background counts are few, a joint likelihood of all the points gives the interval of ⟨n⟩.

## Systematic uncertainties in sideband thermometry

<img src="../images/thermometry_budget.png" alt="The change of the reading by each systematic effect" width="430">

*__Fig. 6. The systematic effects in the reading after 10 ms.__ Filled circles: the bias from atoms that are hotter away from the axis, which the model computes. Open squares: the largest change by each other effect. The dashed line is the statistical goal of ±<!--v:th_precision-->20<!--/v--> percent.*

The largest effect is the distribution of the hot atoms (Fig. 6). In chapter 10 the population outside n = 0 is <!--v:th_tail-->15<!--/v--> percent below ⟨n⟩, against <!--v:th_tail_thermal-->2<!--/v--> percent for a thermal distribution. A few hot atoms thus carry part of ⟨n⟩. A cloud with such hot atoms is read <!--v:th_tail_lo-->17<!--/v--> to <!--v:th_tail_hi-->19<!--/v--> percent low.

The axial field moves every line by <!--v:th_field-->1.40<!--/v--> kHz/mG. A shift toward lower δ brings the inner red points toward the carrier, which the strong pulse broadens. The field must stay within about <!--v:th_tol_mG-->14<!--/v--> mG of its calibrated value. The carrier measured between the scans tracks a slow drift.

The atoms move across the core during the pulse, with radial periods of <!--v:th_period-->0.16 to 0.25<!--/v--> ms against <!--v:th_tau-->50<!--/v--> µs. This changes the reading by at most <!--v:th_moving-->0.5<!--/v--> percent against atoms held at their distance. In the 1 ms between the cooling and the pulse, while the field rises, the atoms move on and keep their axial levels. This raises the reading by at most <!--v:th_delayed-->6<!--/v--> percent, and changes that of the design to build now by <!--v:th_delayed_now-->less than 1<!--/v--> percent.

## Alternative measurements of axial motion

A modulation of the lattice power near 2ω_z gives a first value of ω_z before the Raman beams are installed. It drives the transition n = 0 → 2, at <!--v:th_nu02-->596<!--/v--> kHz on the axis and <!--v:th_nu02_cut-->184<!--/v--> kHz at the edge of the trapped population, and the atoms leave the trap. The loss spectrum also shows the spread of ω_z across the core.

A microwave pulse on |1,−1⟩ → |2,−1⟩ sees the carrier alone, since its Lamb–Dicke parameter is <!--v:th_eta_mw-->2 × 10⁻⁶<!--/v-->. It calibrates the axial field. In a lattice that depends on the internal state such a pulse has motional sidebands, which read the axial ground level of Cs atoms after EIT cooling [6]. Here this would need a circular component of the lattice light ([Sect. T.19](../theory/d1_line.md#t19-the-light-shifts-of-the-lattice)).

## Lattice noise and parametric heating

The depth of the lattice sets every trap frequency, and its fluctuations heat the atoms [5]. Let S(f) be the one-sided spectral density of the fractional fluctuation of the depth and S_x(f) that of the position of the sites. A motion of frequency ν gains

```math
\frac{d\langle n\rangle}{dt} = \pi^{2}\nu^{2} S(2\nu)\left(\langle n\rangle + \frac{1}{2}\right) + \frac{m (2\pi\nu)^{3}}{4\hbar} S_x(\nu), \qquad S_x = \frac{S_\varphi}{4k_{\rm L}^{2}}. \qquad (3)
```

The sites move when the relative phase φ of the two lattice beams changes, with the density S_φ and k_L = 2π/(1064 nm). The cooling relaxes ⟨n⟩ toward its stationary value n_ss at the rate W. On the axis n_ss = <!--v:th_par_nss-->4.5 × 10⁻³<!--/v--> and W = <!--v:th_par_W-->260<!--/v--> s⁻¹ over the last 5 ms of [chapter 7](../chapters/07_f1_interference/README.md). Each term of Eq. (3) divided by W is the rise of the stationary ⟨n⟩.

The chapters leave this noise out. This holds, within <!--v:th_par_rise-->10<!--/v--> percent of the stationary ⟨n⟩, below three levels. Near 2ω_z/2π = <!--v:th_par_2nuz-->602<!--/v--> kHz the depth may carry <!--v:th_par_Sz-->−126<!--/v--> dB/Hz. Near ω_z the relative phase may carry <!--v:th_par_Lphi-->−145<!--/v--> dBc/Hz of single-sideband noise. The frequency noise of the laser must stay below <!--v:th_par_nu1m-->4<!--/v--> Hz/√Hz × (1 m/ΔL) for a difference ΔL of the two paths. At twice the radial frequency, <!--v:th_par_2nur-->6.7<!--/v--> kHz, <!--v:th_par_Sr-->−71<!--/v--> dB/Hz raise the radial energy by <!--v:th_par_rise-->10<!--/v--> percent in 10 ms. The light does not cool this motion. The levels are estimates with one rate and one source of noise at a time.

A calibrated noise of the depth also tests the cooling. On the axis <!--v:th_par_Sprobe-->−116<!--/v--> dB/Hz near 2ω_z doubles the stationary ⟨n⟩, and the change of the sideband ratio then gives the cooling rate.

## Reproduction

`.venv/bin/python tools/thermometry.py` computes the spectra, the background and the reach into [`images/thermometry.json`](../images/thermometry.json) and draws the figures. With `--clouds` it reads the final clouds of chapters 11 to 13 into [`images/thermometry_clouds.json`](../images/thermometry_clouds.json). With `--self-test` it checks the identities that this page rests on, the selection rules of the two Raman transitions and the variance of the reading.

## References

1. C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
2. A. M. Kaufman, B. J. Lester, and C. A. Regal, Phys. Rev. X **2**, 041014 (2012).
3. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
4. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
5. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
6. T. Kampschulte, W. Alt, S. Manz, M. Martinez-Dorantes, R. Reimann, S. Yoon, D. Meschede, M. Bienert, and G. Morigi, Phys. Rev. A **89**, 033404 (2014).
