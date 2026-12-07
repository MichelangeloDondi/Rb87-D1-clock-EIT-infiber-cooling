# Appendix 8. Frozen cloud

## A. Local parameters

An atom at the distance r from the fiber axis sees the intensity profile p(r) = J₀²(j₀₁r/a) of the LP01 mode in the lattice and in every cooling beam, with a the core radius of chapter 2 ([`core/trap.py`](../core/trap.py)). Its lattice site is that of a lattice of p(r) times the power, with the depth U p(r), the axial frequency ω_z p(r)^{1/2} and the Lamb–Dicke parameter η p(r)^{−1/4}; the bound levels of this site are computed as in chapter 2. The Stark shifts of the lattice scale with p(r), and the sublevels at the atom are diagonalized at the local depth as in chapter 5. The 795 nm mode has the profile of the lattice mode, so the Rabi frequency of every cooling tone scales with p(r)^{1/2}. The frequencies of the tones are those set on the axis: the local detunings follow the local Stark shifts.

## B. Thermal distribution and quadrature

In thermal equilibrium at the radial temperature T_r, the atoms are distributed in r as

```math
P(r) dr \propto r \exp\left[-\frac{U\left(1 - p(r)\right)}{k_B T_r}\right] dr, \qquad r < a. \qquad (A1)
```

The cloud is cut at the radius r_cut where p(r) = 0.1, since a site a tenth as deep holds only a few axial levels; the weight of Eq. (A1) beyond the cut is reported in the chapter and left out of the average. The average over r ≤ r_cut is a Gauss–Legendre quadrature of six points, and ⟨n⟩ of the cloud is the mean over the atoms still trapped, Σ_k w_k(1 − l_k)n_k / Σ_k w_k(1 − l_k), with n_k and l_k the occupation and the lost fraction at the point k. Each start has its own radial temperature, and so its own weights.

## C. Search

Each evaluation of the cloud costs six evaluations of the model of chapter 7. The search for the default start therefore begins at the optimum of chapter 7 with steps four times smaller, as those for the colder and hotter starts do from the default optimum; a step still doubles while the search keeps moving along its coordinate.
