# Appendix 10. Quantum trajectories

## A. Unraveling of the block generator

The generator of chapter 9 is block diagonal in the internal sublevels ([`core/lindblad.py`](../core/lindblad.py), `BlockLindblad`): each block b has a Hamiltonian H_b, a decay operator K_b, the sum of the products L†L of the jump operators that leave it, and jump terms (target block, internal operator A, recoil kernel). A kernel is a quadrature over the cosine u of the emitted photon, with weights w_k and axial recoil operators M_k ([`core/d1.py`](../core/d1.py), `_kernels`). The state ψ of one atom lies in one block and evolves between jumps as

```math
\psi(t) = e^{-i(H_b - iK_b/2)t} \psi(0),
```

which [`core/trajectories.py`](../core/trajectories.py) evaluates through the eigendecomposition of H_b − iK_b/2. Its squared norm decays at the rate ⟨ψ|K_b|ψ⟩. A jump occurs when the squared norm falls to a uniform random number r; its time is found by bisection. The jump term (t, A, kernel) and the node k are then chosen with the probability

```math
p_k = \frac{w_k \lVert (A \otimes M_k)\psi \rVert^2}{\langle\psi|K_b|\psi\rangle},
```

and the state becomes (A ⊗ M_k)ψ, normalized, in the target block t. The probabilities sum to one less the probability of a recoil above the kept axial levels, which removes the atom. The mean over trajectories of |ψ⟩⟨ψ| obeys the master equation [1, 2], so that the mean of ⟨n⟩ converges to the master-equation value as one over the square root of the number of trajectories.

Each trajectory starts in |1,−1⟩ with an axial level drawn from the thermal distribution of its orbit at the axial temperature of its start. The mean over a pure-state ensemble of these starts is the thermal density matrix of chapter 9.

## B. Transverse recoil

A photon emitted with the cosine u on the fiber axis carries the transverse momentum ħk√(1 − u²). The radial motion of the atom has a phase unrelated to the direction of the kick, so that, averaged over that phase, the kick adds (ħk)²(1 − u²)/2m = E_R(1 − u²) to the radial energy. The emission pattern of a σ photon is 3(1 + u²)/8 and that of a π photon 3(1 − u²)/4, so that the mean transverse recoil is 3E_R/5 and 4E_R/5; the eight Gauss–Legendre nodes of the kernels give both exactly, and [`checks.py`](checks.py) verifies it. The absorbed photons of the guided beams travel along the axis and add no transverse momentum. The radial energy gained by a trajectory is the sum of E_R(1 − u²) over its jumps.

The effect on the axial cooling is estimated from the orbits of chapter 9, whose ⟨n⟩ after 10 ms depends on the radial energy E: an atom whose radial energy rises by ΔE changes ⟨n⟩ by about (d⟨n⟩/dE)ΔE, which [`core/pages.py`](../core/pages.py) (`trajectories_block`) sums over the orbits with their weights.

## C. Statistics

Each orbit of each start runs the same number of trajectories (Sect. 10.3), in ten chunks with fixed seeds, in parallel. The mean of each orbit carries its standard error; the cloud combines the orbits with the weights of chapter 9 and their standard errors in quadrature.

## References

1. J. Dalibard, Y. Castin, and K. Mølmer, Phys. Rev. Lett. **68**, 580 (1992).
2. M. B. Plenio and P. L. Knight, Rev. Mod. Phys. **70**, 101 (1998).
