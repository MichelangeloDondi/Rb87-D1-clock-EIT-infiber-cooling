# Appendix 11. The D2 line

<!-- begin nav -->
[← 10. Quantum trajectories](../10_trajectories/README.md) · [11. The D2 line](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [12. Optical pumping with an additional laser →](../12_pump_laser/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The Hamiltonian of 5P₃/₂](#a-the-hamiltonian-of-5p₃₂) · [B. The two models](#b-the-two-models) · [C. The evolution in few solves](#c-the-evolution-in-few-solves) · [D. Trajectories with the whole tensor light shift](#d-trajectories-with-the-whole-tensor-light-shift) · [References](#references)
<!-- end contents -->

## A. The Hamiltonian of 5P₃/₂

The excited level has J = 3/2 and I = 3/2, so 16 sublevels. Its Hamiltonian in the product basis |m_J⟩|m_I⟩ is

```math
H = A \mathbf{I}\cdot\mathbf{J} + B_\mathrm{hfs} Q + \mu_B B (g_J J_z + g_I I_z) - \frac{U}{\alpha_g}\left[\alpha_0 + \alpha_2\frac{3J_x^2 - J(J+1)}{J(2J-1)}\right]. \qquad (11.1)
```

Here A and B_hfs are the magnetic-dipole and electric-quadrupole constants, Q is the quadrupole operator of [1], and B is the field along the fiber axis z. U is the depth of the lattice at the atom and α_g the polarizability of the ground state. The lattice light is linearly polarized along x, across the fiber. The atomic data are those of [`core/constants.py`](../../core/constants.py). The code diagonalizes Eq. (11.1) at every field and depth ([`core/structure.py`](../../core/structure.py)).

The tensor term holds J_x², which couples m_J to m_J ± 2. Near zero field the excited eigenstates therefore mix sublevels whose m_F differ by two. At <!--v:low_B-->60<!--/v--> mG an eigenstate of the whole Hamiltonian overlaps its counterpart with the diagonal term by as little as <!--v:overlap_low-->32<!--/v--> percent. At <!--v:high_B-->23<!--/v--> G the Zeeman splitting is the larger one, and the overlap is at least <!--v:overlap_high-->97<!--/v--> percent.

## B. The two models

**Block model.** The part of the tensor term that is diagonal in m_J shifts the sublevels and leaves m_F a good quantum number. The two Λ systems of the probe and the control then stay separate coherent blocks, as in chapter 7. Each holds its two ground sublevels, its sublevel of F′ = 2 and that of F′ = 1. Every other coupling, those to F′ = 0 and F′ = 3 included, is eliminated into a light shift and a scattering rate.

**Coherent model.** With the whole tensor term one excited eigenstate decays into, and is reached from, ground sublevels of the two Λ systems. No block separates them. The model then holds the 8 ground and the 16 excited sublevels in one density matrix with the axial motion. The spontaneous emission sums the dipole elements over all these eigenstates, so that an emitted photon carries the coherence between ground sublevels. The amplitudes of the paths through different F′ then add, where the block model adds their rates. [Chapter 13](../13_second_drive/README.md#interference-of-the-scattering-paths) shows what this changes.

With the tensor term kept diagonal and the paths of each F′ apart the two models must agree, and they do ([validation](VALIDATION.md)).

## C. The evolution in few solves

Each point of Fig. 11.2 is the end of a search with tens of evaluations. An evaluation needs the density matrix ρ(t) = exp(𝓛t)ρ(0) after t = 10 ms, with 𝓛 the generator of the master equation. The searches approximate the exponential by a rational function on the negative real axis [2],

```math
e^{z} \approx \sum_{k=1}^{6} \frac{c_k}{z - z_k}, \qquad \rho(t) \approx \sum_{k=1}^{6} c_k (\mathcal{L}t - z_k)^{-1}\rho(0). \qquad (11.2)
```

The poles z_k come in conjugate pairs, and the density matrix is Hermitian, so three linear systems give the whole sum. The error on the axis is 2 × 10⁻⁶. The coherences between axial levels turn thousands of times in 10 ms and are damped by Eq. (11.2), but they do not enter the populations. Twelve to sixteen axial levels and four nodes of the emission pattern suffice near the optima.

An evaluation takes <!--v:t_block-->0.2<!--/v--> s of one core in the block model and about <!--v:t_full-->5<!--/v--> s in the coherent model. The evolution of chapter 7 on all <!--v:N_all-->46<!--/v--> levels takes about 40 s and 40 min. Every search therefore runs on one core, and all fields run side by side.

The search itself is a compass search whose rounds also try a joint step. The values at the two neighbors of each setting and at the center give a parabola, whose minimum is the share of that setting in the joint step ([`core/search.py`](../../core/search.py)).

## D. Trajectories with the whole tensor light shift

A trajectory of the coherent model holds 24 sublevels times the axial levels, and a cloud needs tens of millions of steps. The excited sublevels decay within tens of nanoseconds, far faster than a step of 2 µs. After a short transient the state therefore lies in the span of the slow eigenvectors R of the effective Hamiltonian, one for each ground state,

```math
\psi_e = S \psi_g, \qquad S = R_e R_g^{-1}, \qquad \phi = (1 + S^\dagger S)^{1/2} \psi_g. \qquad (11.3)
```

The trajectories step φ, whose norm is that of the whole state. Its propagator has a third of the dimension and holds every coupling, so that no term is eliminated. The transient after a photon is followed with every eigenvector. Trajectory by trajectory this agrees with the whole state ([`core/trajectories.py`](../../core/trajectories.py), [validation](VALIDATION.md#d-the-cloud)).

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
2. L. N. Trefethen, J. A. C. Weideman and T. Schmelzer, "Talbot quadratures and rational approximations", *BIT Numer. Math.* **46**, 653 (2006).
