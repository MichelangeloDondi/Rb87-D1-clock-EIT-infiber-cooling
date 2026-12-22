# Appendix 9. Radial motion

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../08_cloud/README.md) · [9. Radial motion](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [10. Quantum trajectories →](../10_trajectories/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The quasi-static equation](#a-the-quasi-static-equation) · [B. Thermal orbits](#b-thermal-orbits) · [C. Search](#c-search)
<!-- end contents -->

## A. The quasi-static equation

At each of nineteen distances r_j from the axis the master equation of chapter 8 is solved for an atom at rest. The distances are uniform from the axis to the wall of the core and 1.36 µm apart. The atom has the 32 lowest axial levels of the local site (fewer where the site binds fewer). It starts from the initial state of chapter 8, the sublevel |1,−1⟩ with the thermal axial distribution of the site. The density operator is marched in time through 241 times from 1 µs to 100 ms. It gives the relaxation curve ⟨n⟩_j(t), the fraction of atoms still trapped and the axial and internal populations. Each span of the march has a shift-and-invert Krylov space of its own. The span keeps the times at which six fewer vectors change the populations by at most 10⁻⁵ of the trace. Where no time meets this with four times as many vectors, the span keeps a single time within 10⁻⁴. The fraction lost is the time integral of the flux out of the kept levels, which is never negative. A span therefore also ends where this fraction would fall by more than 10⁻³ of itself and 10⁻⁵. This fraction is one minus the trace, so it is resolved only to the tolerance of the populations. A further Krylov space gives the stationary state, whose ⟨n⟩ is n_s(r_j).

Along the curve the excess e = ⟨n⟩ − n_s falls through every value between its initial value and zero. The time t_j(e) at which the atom at rest has the excess e therefore defines for a step Δt

```math
w_j(e) = \frac{1}{\Delta t} \ln\frac{e}{e_j\left(t_j(e) + \Delta t\right)}, \qquad (A1)
```

with e_j(t) the excess along the curve. Integrated with steps Δt, Eq. (1) then reproduces the relaxation of the atom at rest at every step. This includes its departures from a single exponential. The table begins where ⟨n⟩ falls for good, after the coherent transient of the first tens of microseconds. During this transient each atom follows the curve of the site where it starts. The table ends where the excess falls to 10⁻⁴ of its initial value. Below that value the rate is that of the last part of the curve, the slowest relaxation of the site. The same rate holds for an atom below n_s(r). The fraction of atoms lost decays in the same way at the rate that the curve gives at the same excess. These atoms are recoiled above the bound levels. Between the distances r_j, n_s and the rates are interpolated linearly.

An atom with ⟨n⟩ = n at the distance r is given the axial populations of the atom at rest there with the same ⟨n⟩. Between n_s and the initial ⟨n⟩ of the site, these are the populations along the relaxation curve. Below n_s they are a mixture of the stationary populations with the ground level. Above the initial ⟨n⟩ of the site they are the thermal populations of that ⟨n⟩. An atom from the edge of the cloud reaches this range when it passes the axis. Each interpolation is linear in ⟨n⟩, so that Σ_n n P_n = ⟨n⟩. The internal populations vary little across the core. They are those of the atom at rest at the same distance at the same time.

## B. Thermal orbits

The cloud is thermal in the radial potential V(r) = U[1 − p(r)] of the lattice, as in chapter 8. Here p(r) = J₀²(j₀₁r/a_c) is the intensity profile of chapter 8. In V(r) an atom of radial energy E and angular momentum L oscillates between the turning points of V(r) + L²/2mr² with the period T_r(E, L). The phase-space volume of the orbits between E and E + dE and between L and L + dL is 2π T_r(E, L) dE dL. A thermal cloud at the radial temperature T therefore has the density

```math
P(E, L) \propto e^{-E/k_B T} T_r(E, L), \qquad P(E) \propto \pi r_E^2 e^{-E/k_B T}, \qquad (A2)
```

with r_E the radius where V(r_E) = E. The form of P(E) follows because at fixed E the atoms fill the area V(r) < E uniformly. The atoms are those of the population of [chapter 8](../08_cloud/APPENDIX.md#b-thermal-distribution-and-quadrature). This is every orbit below the depth of the trap that stays inside the cut, where the local depth falls to a tenth of its value on the axis. Below the energy V(r_cut) every orbit does. Above that energy and up to the depth, the orbits that do are those whose angular momentum keeps the effective potential at the cut above their energy. The cloud is a Gauss–Legendre quadrature of 8 energies below V(r_cut) and 4 above it, with 4 angular momenta at each energy. The fractions of the thermal distribution that the population leaves out are reported. Each atom starts at one of 16 phases of its orbit, uniform in time. It has the thermal axial distribution of the site there. It carries the weight of its orbit times the axial weight A(r) of Eq. (A2) of chapter 8 at its starting radius. The cloud therefore starts with the distribution of chapter 8. From its starting position and velocity each atom then moves under the force of Eq. (3) of the [model](README.md#the-dressed-states-along-an-orbit). The motion is integrated by the velocity Verlet method in steps of 0.2 µs, in the plane where an orbit through the axis is regular. Eq. (1) is integrated along its own orbit with exponential steps of 2.5 µs at the midpoint of each step. ⟨n⟩ of the cloud is the mean over the atoms still trapped.

## C. Search

The stored search for the initial temperature of 200/30 µK begins at x0 with steps four times smaller. Here x0 is an earlier optimum of this chapter stored with the results (`results/optimum.json`). The command `python run.py refine` repeats the search from there. The command `python run.py optimum` begins at the optimum of chapter 8 instead. Every setting is free, the frequency shift f_A of the acousto-optic modulator included. The back-reflection may sit at its bound R = 0.5. The search stops at tolerances four times those of chapters 3 to 7, which locate the optimum well within the changes that the radial motion makes.
