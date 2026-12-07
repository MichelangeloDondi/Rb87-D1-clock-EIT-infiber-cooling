# Appendix 9. Radial motion

## A. Orbit average

The radial frequency, ω_r/2π ≈ 3 kHz on the axis, is a hundred times lower than the axial one, so that the axial levels follow the local site adiabatically, and an atom crosses the core about thirty times in 10 ms, much faster than the cooling, which takes milliseconds. Each atom therefore sees the cooling generator of chapter 8 averaged over its orbit. The generators of the points of an orbit are expressed on the axial levels that every one of these points keeps, level n on level n, and averaged with the weights of the orbit; the average of Lindblad generators is a Lindblad generator, with the Hamiltonians and decay operators averaged and every jump operator kept with its amplitude scaled by the square root of its weight ([`core/cloud.py`](../core/cloud.py), `averaged`).

## B. Energy shells

In the radial plane, the atoms of radial energy E occupy the area where V(r) = U(1 − p(r)) < E with a uniform density, since

```math
\int \delta\left(E - \frac{p^2}{2m} - V(r)\right) d^2p = 2\pi m \qquad (A1)
```

does not depend on r. An atom of one energy and one angular momentum does not fill this area by itself; replacing each atom's orbit by the mean of its energy shell is the approximation of the chapter. The energies are thermal, with a density of states proportional to the area πr_E², P(E) ∝ πr_E² exp(−E/k_BT_r). The average over the cloud is a Gauss–Legendre quadrature of four energies up to that of the cut of chapter 8, each shell averaged over three radii uniform in area; the atoms of higher energy are reported and left out.

## C. Search

The search for the default start begins at the optimum of chapter 8 with steps four times smaller, as those for the colder and hotter starts do from the default optimum.
