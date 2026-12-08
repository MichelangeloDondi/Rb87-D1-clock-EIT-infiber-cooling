# Appendix 9. Radial motion

## A. The quasi-static equation

At each of sixteen distances r_j from the axis, uniform from the axis to the cut, the master equation of chapter 8 is solved for an atom at rest, on the 20 lowest axial levels of the local site (fewer where the site keeps fewer), from the start of chapter 8: the sublevel |1,−1⟩ with the thermal axial distribution of the site. One shift-and-invert Krylov space of the generator gives the relaxation curve ⟨n⟩_j(t), the fraction of atoms still trapped and the axial and internal populations at 241 times from 1 µs to 100 ms, and the stationary state, whose ⟨n⟩ is n_s(r_j).

Along the curve the excess e = ⟨n⟩ − n_s falls through every value between its start and zero, so that the time t_j(e) at which the atom at rest has the excess e defines, for a step Δt,

```math
w_j(e) = \frac{1}{\Delta t} \ln\frac{e}{e_j\left(t_j(e) + \Delta t\right)}, \qquad (A1)
```

with e_j(t) the excess along the curve. Integrated with steps Δt, Eq. (1) then reproduces the relaxation of the atom at rest at every step, including its departures from a single exponential. The table begins where ⟨n⟩ falls for good, after the coherent transient of the first tens of microseconds, during which each atom follows the curve of the site where it starts, and ends where the excess falls to 10⁻⁴ of its initial value; below that, and for an atom below n_s(r), the rate is that of the last part of the curve, the slowest relaxation of the site. The fraction of atoms lost, recoiled above the bound levels, decays in the same way at the rate that the curve gives at the same excess. Between the distances r_j, n_s and the rates are interpolated linearly.

An atom with ⟨n⟩ = n at the distance r is given the axial populations of the atom at rest there with the same ⟨n⟩: between n_s and the start, those along the relaxation curve; below n_s, a mixture of the stationary populations with the ground level; above the start of the site, which an atom from the edge of the cloud reaches when it passes the axis, the thermal populations of that ⟨n⟩. Each interpolation is linear in ⟨n⟩, so that Σ_n n P_n = ⟨n⟩. The internal populations, which vary little across the core, are those of the atom at rest at the same distance at the same time.

## B. Thermal orbits

In the plane of the core an atom of radial energy E and angular momentum L moves in the radial potential V(r) = U(1 − p(r)) of the lattice, with p(r) = J₀²(j₀₁r/a) the intensity profile of chapter 8. Its distance from the axis oscillates between the turning points of V(r) + L²/2mr², with the period T_r(E, L). The phase-space volume of the orbits between E and E + dE and between L and L + dL is 2π T_r(E, L) dE dL, so that a thermal cloud at the radial temperature T has the density

```math
P(E, L) \propto e^{-E/k_B T} T_r(E, L), \qquad P(E) \propto \pi r_E^2 e^{-E/k_B T}, \qquad (A2)
```

with r_E the radius where V(r_E) = E; P(E) follows because at fixed E the atoms fill the area V(r) < E uniformly. The cloud is a Gauss–Legendre quadrature of 8 energies, up to the energy V(r_cut) of the cut, where the local depth falls to a tenth of its value on the axis, and of 4 angular momenta per energy, from zero to that of the circular orbit. The bound atoms of higher energy, whose orbits cross the cut, and the atoms above the depth of the trap are left out, and their fractions are reported. Each orbit is integrated in the plane, where an orbit through the axis is regular, and each atom starts at one of 16 phases uniform in time, with the thermal axial distribution of the site there; Eq. (1) is then integrated along the orbit with exponential steps of 2.5 µs at the midpoint of each step. ⟨n⟩ of the cloud is the mean over the atoms still trapped.

## C. Search

The search for the default start begins at the optimum of chapter 8, with steps four times smaller, and holds the acousto-optic shift and the back-reflection at their values there. It stops at tolerances four times those of chapters 3 to 7, which locate the optimum well within the changes that the radial motion makes.
