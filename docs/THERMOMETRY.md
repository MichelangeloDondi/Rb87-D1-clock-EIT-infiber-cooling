# Sideband thermometry inside the fiber

[← README](../README.md) · [From prediction to measurement](MEASUREMENT.md) · [The apparatus](APPARATUS.md) · [Index](../INDEX.md)

The study predicts the mean axial occupation ⟨n⟩ of the atoms held in the lattice inside the fiber ([chapter 10](../10_trajectories/README.md)). Inside the core the cloud cannot be imaged after a free expansion. Raman sideband spectroscopy instead reads ⟨n⟩ from the trapped atoms [1, 2]. This page computes the spectrum that the apparatus should record before and after the cooling. It states how ⟨n⟩ is read from that spectrum, what limits the reading and which measurements test the model.

## The sequence

The measurement drives the transition |1,−1⟩ → |2,+1⟩ of the clock pair. Its two Raman beams travel along the fiber in opposite directions, far detuned from 5P₁/₂. They carry the polarizations of the probe and the control, so that they drive only transitions with Δm = +2. The table lists one run of the sequence.

| Step | Action | Purpose |
|---|---|---|
| 1 | Cool for a time t with the four tones of the optimum | Prepare the state that the study predicts |
| 2 | Remove the atoms in F = 2 with a resonant pulse along the fiber | Start the spectroscopy from F = 1 alone |
| 3 | Raise the axial field to a few gauss | Move \|1,0⟩ → \|2,+2⟩, the only other transition with Δm = +2 from F = 1, by 1.40 MHz/G |
| 4 | Apply a Raman pulse at the two-photon detuning δ | Transfer atoms on the carrier or on one sideband |
| 5 | Count the atoms in F = 2, then all the atoms | The transfer, and the survival of the cooling |
| 6 | Repeat across both sidebands, and once between them | The spectrum and its background |

The clock transition moves only by its small quadratic Zeeman shift in step 3. The atoms are counted by the absorption of a guided 780 nm probe on the cycling transition. They can also be imaged after the moving lattice carries them back out of the fiber.

## The ratio of the sidebands

A Raman pulse of envelope w(t) and area A transfers an atom at the distance r from the axis from the axial level n to the level m. For a weak pulse the probability is

```math
P_{n\to m}(\delta) = \frac{A^{2}}{4} p(r)^{2} M_{nm} \left|F(\delta-\delta_{nm})\right|^{2}, \qquad M_{nm} = \left|\langle m|e^{i\eta_R(a+a^{\dagger})}|n\rangle\right|^{2}. \qquad (1)
```

Both beams are guided, so that the two-photon Rabi frequency follows the profile p(r) of the guided mode ([the apparatus](APPARATUS.md#the-guided-mode)). The frequency δ_nm is that of the transition between the levels n and m of the local site. F is the Fourier transform of w, with F(0) = 1. The beams counter-propagate. The Lamb–Dicke parameter is therefore η_R = 2η p(r)^(−1/4), twice that of one 795 nm photon. On the axis η_R = <!--v:th_eta-->0.22<!--/v-->.

The area of a sideband is its integral over δ. By Parseval's theorem the envelope enters it only through a factor common to all lines. The motion of the resonance during the pulse does not enter it at all. The ratio of the red area (m = n − 1) to the blue area (m = n + 1) is

```math
R = \frac{\sum_n p_n M_{n,n-1}}{\sum_n p_n M_{n,n+1}} = \frac{\langle n\rangle}{\langle n\rangle+1}. \qquad (2)
```

For a thermal distribution Eq. (2) is exact at any η_R. Detailed balance gives $`p_{n+1} = q p_n`$. The matrix elements are symmetric, $`M_{n,n+1} = M_{n+1,n}`$. Hence R = q. For any other distribution Eq. (2) holds to order η_R². The self-test of [`tools/thermometry.py`](../tools/thermometry.py) checks both statements and the theorem of Parseval.

## The predicted spectrum

![The Raman spectrum of the trapped cloud before and after the cooling, and the ratio of its sidebands against the cooling time](../images/thermometry.png)

*__Fig. 16. The Raman spectrum of the trapped cloud.__ (a) The transfer per atom against the two-photon detuning δ for a Blackman pulse of <!--v:th_tau-->50<!--/v--> µs. The dashed line is the cloud before the cooling and the solid line the cloud after 10 ms. The dotted lines mark ±ω_z on the axis. (b) The ratio of the red to the blue area against the cooling time. The line is Eq. (2) with ⟨n⟩(t) of chapter 10. The circles are the ratios of the areas of the spectra of panel (a). They fall below the line because the areas favor the colder sites near the axis.*

The axial frequency of a site follows the local depth as p(r)^(1/2). It falls from <!--v:th_wz-->301<!--/v--> kHz on the axis to <!--v:th_wz_cut-->93<!--/v--> kHz at the edge of the trapped population. Each sideband therefore spreads over this range, and its outer edge comes from the atoms on the axis. The carrier stays narrow, since the lattice shifts the two clock states nearly alike. Before the cooling the red sideband is nearly as strong as the blue one. After 10 ms its area is <!--v:th_r10-->1.6<!--/v--> percent of the blue area. The table gives the ratio that Eq. (2) predicts along the cooling, the line of Fig. 16b.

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

## What limits the reading

| Effect | Size in this design | What keeps it small |
|---|---|---|
| The spread of ω_z across the core | Sidebands from <!--v:th_wz_cut-->93<!--/v--> to <!--v:th_wz-->301<!--/v--> kHz | Reading areas, which do not depend on the line shape |
| The radial motion during the pulse | Radial periods of <!--v:th_period-->0.16 to 0.23<!--/v--> ms, against a pulse of <!--v:th_tau-->50<!--/v--> µs | Reading areas, which do not depend on how the resonance moves |
| The wings of the carrier | \|F\|² = <!--v:th_leak-->7.5 × 10⁻⁷<!--/v--> at the inner edge of the sidebands | The Blackman envelope, whose side lobes fall below 10⁻⁵ |
| Scattering of the Raman beams | A background of <!--v:th_share-->10<!--/v--> percent of the red transfer at Δ_R/2π = <!--v:th_detuning-->68<!--/v--> GHz | A larger detuning, and the background measured between the sidebands |
| Atoms left in F = 2 after step 2 | They add to the background | A check of the removal with the Raman beams off |
| Saturation | Eq. (1) holds for a weak pulse | A transfer of <!--v:th_blue-->0.2<!--/v--> at the blue peak. Near the ground state M₁₀ = M₀₁, so that both sidebands saturate alike |
| Shot noise | About <!--v:th_atoms-->9.7 × 10³<!--/v--> atoms per point of the red peak | Repeated shots at each point |

The pulse that transfers <!--v:th_blue-->0.2<!--/v--> at the blue peak after the cooling transfers <!--v:th_red-->3.1 × 10⁻³<!--/v--> at the red peak. Each atom then scatters Γ A/Δ_R photons from the two beams, and about half of them leave it in F = 2. At Δ_R/2π = <!--v:th_detuning-->68<!--/v--> GHz this background is <!--v:th_share-->10<!--/v--> percent of the red transfer. Such a detuning needs a Raman laser apart from the cooling one. The red point then needs about <!--v:th_atoms-->9.7 × 10³<!--/v--> atoms in |1,−1⟩ for a relative error of <!--v:th_precision-->20<!--/v--> percent. Without background it would need <!--v:th_atoms_clean-->8.1 × 10³<!--/v-->. These atoms are summed over the shots of one point.

## What the spectrum tests

| Reading | Prediction | What it decides |
|---|---|---|
| The outer edge of the blue sideband | ω_z/2π = <!--v:th_wz-->301<!--/v--> kHz on the axis, as the square root of the lattice power | Whether the guided mode of the model holds. A smaller or off-center mode moves the edge |
| The shape of the sidebands | The spread of p(r) over the atoms | The intensity profile across the core. A flatter mode, as measured ([README, Fig. 6](../README.md#apparatus)), sharpens the edge |
| R against the cooling time | The table above | The cooling rate, and the level at which ⟨n⟩ settles |
| The survival after 10 ms | <!--v:th_lost-->2.1<!--/v--> percent of the atoms lost | Cooling against the loss of hot atoms, which also lowers R |
| R against the two-photon detuning of the cooling | The narrow resonance of the Fano figure of each chapter | Whether the measured optimum and width are those of this resonance |
| R against the axial field | The [two optima of the field](MEASUREMENT.md#the-two-optima-of-the-field) | The shielding that the optimum near zero field needs |

A first value of ω_z needs no Raman beams. Modulating the lattice power near 2ω_z heats the atoms and expels them from the lattice. The loss spectrum spans twice the range of the sidebands, from 2 × <!--v:th_wz_cut-->93<!--/v--> to 2 × <!--v:th_wz-->301<!--/v--> kHz. The Raman spectrum then refines the value and adds ⟨n⟩.

## Reproduction

`.venv/bin/python tools/thermometry.py` computes the spectra and the budget into [`images/thermometry.json`](../images/thermometry.json) and draws Fig. 16. `.venv/bin/python tools/thermometry.py --self-test` checks the identities that this page rests on.

## References

1. C. Monroe, D. M. Meekhof, B. E. King, S. R. Jefferts, W. M. Itano, D. J. Wineland, and P. Gould, Phys. Rev. Lett. **75**, 4011 (1995).
2. A. M. Kaufman, B. J. Lester, and C. A. Regal, Phys. Rev. X **2**, 041014 (2012).
