# Appendix 8. Frozen cloud

<!-- begin nav -->
[← 7. F′ = 1 interference](../07_f1_interference/README.md) · [8. Frozen three-dimensional cloud](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [9. Radial motion →](../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Local parameters](#a-local-parameters) · [B. Thermal distribution and quadrature](#b-thermal-distribution-and-quadrature) · [C. Search](#c-search)
<!-- end contents -->

## A. Local parameters

An atom at the distance r from the fiber axis sees the intensity profile p(r) = J₀²(j₀₁r/a_c) of the LP01 mode in the lattice and in every cooling beam. Here a_c is the radius of that profile, as in chapter 1 ([`core/trap.py`](../core/trap.py)). Its lattice site is that of a lattice of p(r) times the power, as Table A8.1 lists.

| quantity | local value |
|---|---|
| depth | U p(r) |
| axial frequency | ω_z p(r)^{1/2} |
| Lamb–Dicke parameter | η p(r)^{−1/4} |

*Table A8.1. The lattice site of an atom at the distance r from the fiber axis.*

The bound levels of this site are computed as in chapter 2. The Stark shifts of the lattice scale with p(r), and the sublevels at the atom are diagonalized at the local depth as in chapter 5. The 795 nm mode has the profile of the lattice mode, so the Rabi frequency of every cooling tone scales with p(r)^{1/2}. The frequencies of the tones are those set on the axis: the local detunings follow the local Stark shifts.

In the experiment the laser frequency sets Δ. The frequencies of the electro-optic and acousto-optic modulators (EOM and AOM) set the two-photon detuning and the repumpers. The powers set the Rabi frequencies. The coils set the field ([Table 8.1](README.md)). Eq. (1) of the chapter carries them to every radius. The axial sidebands of the cloud spread accordingly from ω_z(r_cut) to ω_z. Their asymmetry gives a mean of ⟨n⟩ in which each atom is weighted by its coupling to the probing light.

## B. Thermal distribution and quadrature

The atoms are thermal in the radial potential V(r) = U[1 − p(r)] of the lattice at the radial temperature T_r of the initial temperature. In the bound axial levels of the site where they are, they are thermal at its axial temperature T_ax. The cloud is the population of the radially bound atoms whose orbits in the plane of the core stay inside the radius r_cut. The radial energy E of these atoms is below the depth U. The radius r_cut is where p(r) = 0.1. At r_cut a site is a tenth as deep as on the axis and binds about a third as many axial levels. The cut defines the modeled population. An experiment would also detect the bound atoms of the shallow edge. The bound atoms whose orbits reach beyond it into the shallow edge of the core are left out with the atoms above the depth. With the angular momentum mL, the outer turning point of an orbit lies inside the cut when E ≤ V(r_cut) + mL²/2r_cut². The velocities of the atoms at the distance r in the plane have the two-dimensional Maxwell–Boltzmann distribution. Their radial and azimuthal components are v_r and v_φ. The population keeps the fraction

```math
K(r) = \mathrm{Prob}\left[v_r^2 + \left(1 - \frac{r^2}{r_\mathrm{cut}^2}\right)v_\varphi^2 \le \frac{2\left[V(r_\mathrm{cut}) - V(r)\right]}{m} \quad \mathrm{and} \quad v_r^2 + v_\varphi^2 < \frac{2\left[U - V(r)\right]}{m}\right], \qquad (A1)
```

and its atoms are distributed in r as

```math
P(r) dr \propto r \exp\left[-\frac{V(r)}{k_B T_r}\right] K(r) A(r) dr, \qquad A(r) = \sum_n \exp\left[-\frac{E_n(r)}{k_B T_\mathrm{ax}}\right], \qquad (A2)
```

with E_n(r) the energy of the bound axial level n of the local site above the bottom of the potential, its zero-point energy included. A(r) weights each radius by the axial levels its site binds. Off the axis the site is shallower and its levels lie closer. Therefore at 30 µK A(r) is about three times larger at the cut than on the axis. An orbit above the depth with a large angular momentum can also turn inside the cut. Only the exact conservation of the angular momentum holds it there. A core that is not exactly circular breaks this conservation. Such atoms are left out with the others above the depth. The highest bound levels of the shallow outer sites lie near the barrier of the site. The model has neither tunneling to the neighboring sites nor the continuum above the barrier there. The population thus leaves out every atom that can reach the wall of the core, and the bound atoms whose orbits reach beyond the cut. The fraction of the thermal distribution in the core that it leaves out is given with [Fig. 8.6](README.md#cooling-across-the-core).

The average over r ≤ r_cut is a Gauss–Legendre quadrature of six points. The ⟨n⟩ of the cloud is the mean over the atoms still trapped, Σ_k w_k(1 − l_k)n_k / Σ_k w_k(1 − l_k). Here n_k and l_k are the occupation and the lost fraction at the point k. The initial temperatures of 100/15, 200/30 and 400/60 µK differ in T_r and T_ax. Their weights differ accordingly. The same population is the cloud of chapters 9 and 10.

## C. Search

Each evaluation of the cloud costs six evaluations of the model of chapter 7. The search for the initial temperature of 200/30 µK therefore begins at the optimum of chapter 7 with steps four times smaller. The searches for 100/15 and 400/60 µK do so from the optimum for 200/30 µK. A step still doubles while the search keeps moving along its coordinate.
