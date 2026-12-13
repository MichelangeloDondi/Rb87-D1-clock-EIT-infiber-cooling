# Sideband thermometry inside the fiber

[← README](../README.md) · [From prediction to measurement](MEASUREMENT.md) · [The apparatus](APPARATUS.md) · [Index](../INDEX.md)

The study predicts the mean axial occupation ⟨n⟩ of the atoms held in the lattice inside the fiber ([chapter 10](../10_trajectories/README.md)). Inside the core the cloud cannot be imaged after a free expansion. Raman sideband spectroscopy reads ⟨n⟩ from the trapped atoms [1, 2]. This page computes the spectrum that the apparatus should record before and after the cooling. It chooses the Raman transition and its detuning. It then states the coldest cloud that the measurement can read, the atoms that the reading needs and the requirements on the apparatus.

## The sequence

The measurement drives the transition |1,−1⟩ → |2,−1⟩, with Δm = 0. Two Raman beams travel along the fiber in opposite directions, <!--v:th_detuning-->300<!--/v--> GHz below the D1 line. Their linear polarizations are crossed, and both lie across the fiber. [The Raman transition](#the-raman-transition-and-its-detuning) gives the reasons for these choices. The table lists one run of the sequence.

| Step | Action | Purpose |
|---|---|---|
| 1 | Cool for a time t with the four tones of the optimum | Prepare the state that the study predicts |
| 2 | Remove the atoms in F = 2 with a resonant pulse along the fiber | Start the spectroscopy from F = 1 alone |
| 3 | Raise the axial field to a few gauss | Separate the transitions with Δm = 0 from \|1,0⟩ and \|1,+1⟩, which lie 1.40 and 2.80 MHz/G away |
| 4 | Apply a Raman pulse at the two-photon detuning δ | Transfer atoms on the carrier or on one sideband |
| 5 | Count the atoms in F = 2, then all the atoms | The transfer, and the survival of the cooling |
| 6 | Repeat across both sidebands, and twice far from every line | The spectrum and its background |

The atoms are counted by the absorption of a guided 780 nm probe on the cycling transition. They can also be imaged after the moving lattice carries them back out of the fiber.

## The ratio of the sidebands

A Raman pulse of envelope w(t) and area A transfers an atom at the distance r from the axis from the axial level n to the level m. For a weak pulse the probability is

```math
P_{n\to m}(\delta) = \frac{A^{2}}{4} p(r)^{2} M_{nm} \left|F(\delta-\delta_{nm})\right|^{2}, \qquad M_{nm} = \left|\langle m|e^{i\eta_R(a+a^{\dagger})}|n\rangle\right|^{2}. \qquad (1)
```

Both beams are guided, so that the two-photon Rabi frequency follows the profile p(r) of the guided mode ([the apparatus](APPARATUS.md#the-guided-mode)). The frequency δ_nm is that of the transition between the levels n and m of the local site. F is the Fourier transform of w, with F(0) = 1. The beams counter-propagate. The Lamb–Dicke parameter is therefore η_R = 2η p(r)^(−1/4), twice that of one 795 nm photon. On the axis η_R = <!--v:th_eta-->0.22<!--/v-->.

The area of a sideband is its integral over δ. By Parseval's theorem the envelope enters it through a factor common to all lines. The motion of the resonance during the pulse does not enter it at all. The ratio of the red area (m = n − 1) to the blue area (m = n + 1) is

```math
R = \frac{\sum_n p_n M_{n,n-1}}{\sum_n p_n M_{n,n+1}} = \frac{\langle n\rangle}{\langle n\rangle+1}. \qquad (2)
```

For a thermal distribution Eq. (2) is exact at any η_R. Detailed balance gives $`p_{n+1} = q p_n`$. The matrix elements are symmetric, $`M_{n,n+1} = M_{n+1,n}`$. Hence R = q. For any other distribution Eq. (2) holds to order η_R². The self-test of [`tools/thermometry.py`](../tools/thermometry.py) checks both statements and the theorem of Parseval.

## The predicted spectrum

![The Raman spectrum of the trapped cloud before and after the cooling, and the ratio of its sidebands against the cooling time](../images/thermometry.png)

*__Fig. 16. The Raman spectrum of the trapped cloud.__ (a) The transfer per atom against the two-photon detuning δ for a Blackman pulse of <!--v:th_tau-->50<!--/v--> µs. The dashed line is the cloud before the cooling and the solid line the cloud after 10 ms. The dotted lines mark ±ω_z on the axis. (b) The ratio of the red to the blue area against the cooling time. The line is Eq. (2) with ⟨n⟩(t) of chapter 10. The circles are the ratios of the areas of the spectra of panel (a). They fall below the line because the areas favor the colder sites near the axis.*

The axial frequency of a site follows the local depth as p(r)^(1/2). It falls from <!--v:th_wz-->301<!--/v--> kHz on the axis to <!--v:th_wz_cut-->93<!--/v--> kHz at the edge of the trapped population. Each sideband therefore spreads over this range, and its outer edge comes from the atoms on the axis. The carrier stays narrow, since the lattice shifts the two ground states nearly alike. Before the cooling the red sideband is nearly as strong as the blue one. After 10 ms its area is <!--v:th_r10-->1.6<!--/v--> percent of the blue area. The table gives the ratio that Eq. (2) predicts along the cooling, the line of Fig. 16b.

<!-- begin thermometry -->
| Cooling time | ⟨n⟩ of chapter 10 | R = ⟨n⟩/(⟨n⟩ + 1) |
|---|---|---|
| 0 | 2.50 | 0.71 |
| 0.1 ms | 1.91 | 0.66 |
| 0.3 ms | 1.23 | 0.55 |
| 1 ms | 0.44 | 0.31 |
| 3 ms | 6.9 × 10⁻² | 6.5 × 10⁻² |
| 10 ms | 1.8 × 10⁻² | 1.8 × 10⁻² |
<!-- end thermometry -->

The areas weight each site by p(r)² M, which is largest near the axis. The sites off the axis are hotter, so that ⟨n⟩_R = R/(1 − R) falls below the mean over the atoms. Before the cooling it reads <!--v:th_nR0-->2.03<!--/v--> against <!--v:th_n0-->2.50<!--/v-->, which is <!--v:th_bias0-->19<!--/v--> percent low. After 10 ms it reads <!--v:th_nR10-->1.6 × 10⁻²<!--/v--> against <!--v:th_n10-->1.8 × 10⁻²<!--/v-->, which is <!--v:th_bias10-->7<!--/v--> percent low. A test of the model therefore compares the measured areas with the computed ones. After the cooling each orbit of chapter 10 is taken as thermal at its own ⟨n⟩.

## The Raman transition and its detuning

The pulse that transfers <!--v:th_blue-->0.2<!--/v--> at the blue peak after the cooling has the area A = <!--v:th_area-->7.3<!--/v-->. Its two-photon Rabi frequency peaks at <!--v:th_rabi-->55<!--/v--> kHz on the axis. It transfers <!--v:th_red-->3.1 × 10⁻³<!--/v--> at the red peak. Each Raman beam also scatters photons, and an atom scattered into F = 2 adds to the transfer. This background b per atom is computed over every hyperfine sublevel of 5P₁/₂ and 5P₃/₂, with the dipole matrix elements and hyperfine constants of [3].

![The background of the Raman beams against their detuning, and the atoms per point that read the mean occupation to 20 percent](../images/thermometry_reach.png)

*__Fig. 17. The background of the Raman beams and the reach of the measurement.__ (a) The background per atom against the detuning below the D1 line, for the pulse that transfers <!--v:th_blue-->0.2<!--/v--> at the blue peak after 10 ms. The circle marks the design at <!--v:th_detuning-->300<!--/v--> GHz. (b) The atoms per point of the spectrum that read ⟨n⟩ to ±<!--v:th_precision-->20<!--/v--> percent, against ⟨n⟩ of the cloud. The circles mark a residual of 10⁻⁴ in F = 2.*

Far from resonance the two-photon coupling between ground sublevels of J = 1/2 is a scalar plus a vector in the electron spin. Neither part changes m_F by two. The clock transition |1,−1⟩ → |2,+1⟩ is therefore driven through the hyperfine splitting of the excited states alone. Its Rabi frequency falls as 1/Δ_R², as fast as the scattering. At <!--v:th_detuning-->300<!--/v--> GHz its background is <!--v:th_b_clock-->5.8 × 10⁻²<!--/v--> per atom, <!--v:th_clock_ratio-->19<!--/v--> times the red peak. It stays near this level up to 3 THz (Fig. 17a). Each beam would also need <!--v:th_clock_P-->53<!--/v--> mW. Their light shift of <!--v:th_clock_common-->47<!--/v--> MHz would exceed the depth of the lattice, <!--v:th_depth_MHz-->11<!--/v--> MHz.

The vector part drives the transition |1,−1⟩ → |2,−1⟩. It arises through the fine-structure splitting, so that its Rabi frequency falls as 1/Δ_R. At a fixed pulse the background then falls as 1/Δ_R as well. Beams of σ⁺ polarization and crossed linear beams drive this transition with nearly the same Rabi frequency. The σ⁺ beams shift the transition by <!--v:th_shift_sigma-->65<!--/v--> kHz through the vector light shift. Linear beams carry no vector light shift, and their differential light shift is <!--v:th_shift_diff-->1.6<!--/v--> kHz.

At a fixed pulse the power of each beam grows as Δ_R. The table lists the background and the powers against the detuning. The differential light shift is that of the crossed linear beams.

<!-- begin thermometry_detuning -->
| Δ_R/2π (GHz) | b, crossed linear | b / red peak (%) | Power per beam (µW) | Differential light shift (kHz) | b, clock transition |
|---|---|---|---|---|---|
| 10 | 1.5 × 10⁻³ | 50 | 1.6 and 2.6 | 73 | 3.5 × 10⁻² |
| 30 | 7.1 × 10⁻⁴ | 23 | 5.5 and 6.7 | 16 | 4.8 × 10⁻² |
| 100 | 2.5 × 10⁻⁴ | 8 | 20 and 21 | 4.6 | 5.5 × 10⁻² |
| 300 | 8.9 × 10⁻⁵ | 2.9 | 62 and 63 | 1.6 | 5.8 × 10⁻² |
| 1000 | 3.0 × 10⁻⁵ | 0.98 | 230 and 230 | 0.53 | 6.0 × 10⁻² |
<!-- end thermometry_detuning -->

At <!--v:th_detuning-->300<!--/v--> GHz the background is <!--v:th_b-->8.9 × 10⁻⁵<!--/v--> per atom, <!--v:th_share-->2.9<!--/v--> percent of the red peak after 10 ms. It is then comparable with a residual of 10⁻⁴ in F = 2 after step 2. A larger detuning therefore lowers the total background little. The two beams carry <!--v:th_P1-->62<!--/v--> and <!--v:th_P2-->63<!--/v--> µW. The light shift of the ground states is <!--v:th_shift_common-->71<!--/v--> kHz, <!--v:th_shift_depth-->0.6<!--/v--> percent of the depth of the lattice. A Raman laser apart from the cooling laser provides this detuning.

The transition moves with the axial field by <!--v:th_field-->1.40<!--/v--> kHz/mG. A shift of every line by <!--v:th_tol_kHz-->29<!--/v--> kHz changes the reading of ⟨n⟩ by <!--v:th_bias_limit-->5<!--/v--> percent. The field must therefore stay within about <!--v:th_tol_mG-->20<!--/v--> mG from shot to shot. Each beam carries one of the two frequencies, which differ by the ground splitting of 6.835 GHz plus δ. Two lasers locked in phase at this offset provide them.

## The coldest cloud the measurement reads

Each sideband is sampled at <!--v:th_n_side-->9<!--/v--> points from <!--v:th_from-->80<!--/v--> to <!--v:th_to-->320<!--/v--> kHz, <!--v:th_spacing-->30<!--/v--> kHz apart. Two points far from every line measure the background. The sum over the points of a sideband less the background gives its area. A point with N atoms in |1,−1⟩ carries the binomial uncertainty of its count. The atoms of a point are summed over its shots. The table gives the atoms per point that read ⟨n⟩ to ±<!--v:th_precision-->20<!--/v--> percent at <!--v:th_detuning-->300<!--/v--> GHz. Its last column gives the clock transition at the same detuning and without residual.

<!-- begin thermometry_reach -->
| Cloud | ⟨n⟩ | ⟨n⟩_R read | No atoms left in F = 2 | Residual 10⁻⁴ | Residual 10⁻³ | Clock transition, no residual |
|---|---|---|---|---|---|---|
| prediction after 10 ms | 0.018 | 0.016 | 6.0 × 10³ | 8.5 × 10³ | 3.1 × 10⁴ | 1.4 × 10⁶ |
| a cloud at ⟨n⟩ = 0.05 | 0.050 | 0.046 | 1.7 × 10³ | 2.0 × 10³ | 4.9 × 10³ | 1.8 × 10⁵ |
| a cloud at ⟨n⟩ = 0.1 | 0.100 | 0.093 | 8.8 × 10² | 9.6 × 10² | 1.7 × 10³ | 4.6 × 10⁴ |
<!-- end thermometry_reach -->

A cloud at ⟨n⟩ = 0.05 is read as 0.05 ± 0.01 with <!--v:th_atoms_mid-->2.0 × 10³<!--/v--> atoms per point at a residual of 10⁻⁴. The <!--v:th_points-->20<!--/v--> points of one spectrum then hold <!--v:th_total_mid-->4.1 × 10⁴<!--/v--> atoms. The prediction after 10 ms needs <!--v:th_atoms_pred-->8.5 × 10³<!--/v--> atoms per point. A residual of 10⁻³ multiplies these numbers by <!--v:th_res_mid-->2.4<!--/v--> and <!--v:th_res_pred-->3.7<!--/v-->. The clock transition would need <!--v:th_clock_factor_mid-->100<!--/v--> and <!--v:th_clock_factor_pred-->230<!--/v--> times more atoms than the design without residual. Fig. 17b gives the atoms per point against ⟨n⟩.

The counting of the atoms in F = 2 must add less noise than the binomial counts. With 10³ atoms per shot the red points of a cloud at ⟨n⟩ = 0.05 transfer <!--v:th_red_atoms_mid-->2.4<!--/v--> atoms on average, background included. The noise of the count must then stay below about <!--v:th_detect_mid-->1.5<!--/v--> atoms per shot. This limit grows as the square root of the atoms per shot.

## What limits the reading

| Effect | Size in this design | What keeps it small |
|---|---|---|
| The spread of ω_z across the core | Sidebands from <!--v:th_wz_cut-->93<!--/v--> to <!--v:th_wz-->301<!--/v--> kHz | Reading areas, which do not depend on the line shape |
| The radial motion during the pulse | Radial periods of <!--v:th_period-->0.16 to 0.23<!--/v--> ms, against a pulse of <!--v:th_tau-->50<!--/v--> µs | Reading areas, which do not depend on how the resonance moves |
| The wings of the carrier | \|F\|² = <!--v:th_leak-->7.5 × 10⁻⁷<!--/v--> at the inner edge of the sidebands | The Blackman envelope, whose side lobes fall below 10⁻⁵ |
| Scattering of the Raman beams | A background of <!--v:th_b-->8.9 × 10⁻⁵<!--/v--> per atom, <!--v:th_share-->2.9<!--/v--> percent of the red peak | The detuning of <!--v:th_detuning-->300<!--/v--> GHz, and the background measured far from every line |
| Atoms left in F = 2 after step 2 | A residual of 10⁻⁴ adds <!--v:th_res4_pred-->42<!--/v--> percent to the atoms per point after 10 ms | The removal pulse, checked with the Raman beams off |
| The axial field | The lines move by <!--v:th_field-->1.40<!--/v--> kHz/mG | A field stable to about <!--v:th_tol_mG-->20<!--/v--> mG |
| The light shifts of the Raman beams | <!--v:th_shift_diff-->1.6<!--/v--> kHz on the transition and <!--v:th_shift_common-->71<!--/v--> kHz on both ground states | Reading areas, which do not depend on the position of a line |
| Saturation | Eq. (1) holds for a weak pulse | A transfer of <!--v:th_blue-->0.2<!--/v--> at the blue peak. Near the ground state M₁₀ = M₀₁, so that both sidebands saturate alike |
| Shot noise | <!--v:th_atoms_pred-->8.5 × 10³<!--/v--> atoms per point after 10 ms | Repeated shots at each point |

## What the spectrum tests

| Reading | Prediction | What it decides |
|---|---|---|
| The outer edge of the blue sideband | ω_z/2π = <!--v:th_wz-->301<!--/v--> kHz on the axis, as the square root of the lattice power | Whether the guided mode of the model holds. A smaller or off-center mode moves the edge |
| The shape of the sidebands | The spread of p(r) over the atoms | The intensity profile across the core. A flatter mode, as measured ([README, Fig. 6](../README.md#apparatus)), sharpens the edge |
| R against the cooling time | The table above | The cooling rate, and the level at which ⟨n⟩ settles |
| The survival after 10 ms | <!--v:th_lost-->2.1<!--/v--> percent of the atoms lost | Cooling against the loss of hot atoms, which also lowers R |
| R against the two-photon detuning of the cooling | The narrow resonance of the Fano figure of each chapter | Whether the measured optimum and width are those of this resonance |
| R against the axial field | The [two optima of the field](MEASUREMENT.md#the-two-optima-of-the-field) | The shielding that the optimum near zero field needs |

## Other readings of the axial motion

Three methods read the axial motion without Raman beams. The table lists what each one gives.

| Method | What it reads |
|---|---|
| A microwave transition between the clock states | The carrier, since its Lamb–Dicke parameter is <!--v:th_eta_mw-->2 × 10⁻⁶<!--/v--> |
| [Modulation of the lattice power](#noise-and-modulation-of-the-lattice) near 2ω_z | ω_z and its spread across the core, through the loss of atoms |
| Lowering the lattice until the upper axial levels spill | The population of the lowest levels, mixed with the radial energy that also sets the spilling |

None of them gives ⟨n⟩ of a cloud near the ground state. The modulation of the lattice gives a first value of ω_z before the Raman beams are installed. Its loss spectrum spans twice the range of the sidebands, from 2 × <!--v:th_wz_cut-->93<!--/v--> to 2 × <!--v:th_wz-->301<!--/v--> kHz. The Raman spectrum then refines the value and adds ⟨n⟩.

## Noise and modulation of the lattice

The depth of the lattice sets every trap frequency. Its fluctuations reach the motion in two ways [4]. Let S(f) be the one-sided spectral density of the fractional fluctuation of the depth. It equals that of the power when both beams carry the same noise. A fluctuation of the depth changes the spring constant of a motion of frequency ν and drives n → n ± 2. A displacement of the sites with the density S_x(f) drives n → n ± 1. Both densities are per hertz, and the mean occupation grows as

```math
\frac{d\langle n\rangle}{dt} = \pi^{2}\nu^{2} S(2\nu)\left(\langle n\rangle + \frac{1}{2}\right) + \frac{m (2\pi\nu)^{3}}{4\hbar} S_x(\nu), \qquad S_x = \frac{S_\varphi}{4k_{\rm L}^{2}}. \qquad (3)
```

The sites move by φ/2k_L when the relative phase φ of the two lattice beams changes, with k_L = 2π/(1064 nm) and S_φ the density of φ. The cooling relaxes ⟨n⟩ toward its stationary value n_ss. On the axis n_ss = <!--v:th_par_nss-->4.5 × 10⁻³<!--/v-->, and the decay of ⟨n⟩ − n_ss slows from <!--v:th_par_Wearly-->1400<!--/v--> s⁻¹ between 1 and 2 ms to W = <!--v:th_par_W-->260<!--/v--> s⁻¹ over the last 5 ms of [chapter 7](../07_f1_interference/README.md). Each term of Eq. (3) divided by W is the rise of the stationary ⟨n⟩. The slower rate gives the larger rise and therefore the stricter levels. The chapters leave the noise of the lattice out ([Conventions](../START_HERE.md#conventions)). The table gives the levels below which that holds and the uses of a deliberate modulation.

| Modulation or noise of the lattice | What it gives |
|---|---|
| A weak modulation of the depth swept across 2ω_z/2π | The axial frequency on the axis, 2 × <!--v:th_wz-->301<!--/v--> kHz, and its fall across the core down to 2 × <!--v:th_wz_cut-->93<!--/v--> kHz at the cut. At resonance the atoms heat or leave the lattice. |
| A modulation of the depth near 2ω_r/2π | The radial frequency, 2 × <!--v:th_par_nur-->3.3<!--/v--> kHz on the axis. It is lower for the atoms that reach the anharmonic edge of the core. |
| A calibrated white noise of the depth from 2 × <!--v:th_wz_cut-->93<!--/v--> to 2 × <!--v:th_wz-->301<!--/v--> kHz | The cooling rate near the stationary state at every site, from the rise of ⟨n⟩ that the Raman spectrum reads. On the axis <!--v:th_par_Sprobe-->−116<!--/v--> dB/Hz doubles ⟨n⟩ at the rate W. |
| Noise of the depth at <!--v:th_par_2nuz-->602<!--/v--> kHz | At most <!--v:th_par_Sz-->−126<!--/v--> dB/Hz, which raises the stationary ⟨n⟩ on the axis by <!--v:th_par_rise-->10<!--/v--> percent. |
| Noise of the relative phase of the two beams at <!--v:th_wz-->301<!--/v--> kHz | At most <!--v:th_par_Lphi-->−145<!--/v--> dBc/Hz of single-sideband phase noise for the same rise. The drives of the two acousto-optic modulators add their phase noise. The frequency noise of the laser adds across the difference ΔL of the two optical paths. It must stay below <!--v:th_par_nu1m-->4<!--/v--> Hz/√Hz × (1 m/ΔL). |
| Noise of the depth at <!--v:th_par_2nur-->6.7<!--/v--> kHz | At most <!--v:th_par_Sr-->−71<!--/v--> dB/Hz, which raises the radial energy by <!--v:th_par_rise-->10<!--/v--> percent in 10 ms. The light does not cool the radial motion. |
| The beat of two tones on the acousto-optic modulator | No axial drive, since the light shifts it modulates are uniform along the fiber. Their radial gradient drives the radial motion when the beat or its double lies near 2ω_r/2π. |

The fall of ω_z across the core measures the profile p(r) of the guided light. The same profile sets how far the narrow resonance moves from the red sideband across the cloud ([chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core)). Two tones on the acousto-optic modulator can cool at these offsets ([planned chapter on two tones](../planned/11_two_aom_tones.md)). The loss spectrum therefore tests the spread that they address before the Raman beams are installed. The calibrated noise then measures the cooling rate near the stationary state, which the model predicts at every site. The noise levels are specifications for the lattice laser, the stabilization of its power and the drives of its modulators.

## Reproduction

`.venv/bin/python tools/thermometry.py` computes the spectra, the background of the Raman beams and the reach into [`images/thermometry.json`](../images/thermometry.json). It draws Figs. 16 and 17. `.venv/bin/python tools/thermometry.py --self-test` checks the identities that this page rests on, the selection rules of the two Raman transitions and the variance of the reading.

## References

1. C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
2. A. M. Kaufman, B. J. Lester, and C. A. Regal, Phys. Rev. X **2**, 041014 (2012).
3. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
4. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
