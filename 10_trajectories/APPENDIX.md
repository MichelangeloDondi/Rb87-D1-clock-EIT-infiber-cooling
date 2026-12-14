# Appendix 10. Quantum trajectories

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [10. Quantum trajectories](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Unraveling of the block generator](#a-unraveling-of-the-block-generator) · [B. Radial motion and transverse recoil](#b-radial-motion-and-transverse-recoil) · [C. Losses](#c-losses) · [D. Statistics](#d-statistics) · [References](#references)
<!-- end contents -->

## A. Unraveling of the block generator

The master equation of chapter 8 at the radius r has a generator that is block diagonal in the internal sublevels ([`core/lindblad.py`](../core/lindblad.py), `BlockLindblad`). Each block b has a Hamiltonian H_b and a decay operator K_b. The operator K_b is the sum of the products L†L of the jump operators that leave the block. The jump terms have a target block, an internal operator A and a recoil kernel. A kernel is a quadrature over the cosine u of the emitted photon with weights w_k and axial recoil operators M_k ([`core/d1.py`](../core/d1.py), `_kernels`). The generators are computed at radii equally spaced from the axis to the wall of the core. Within a step of the radial motion an atom uses the generator of the radius nearest to its position at the middle of the step. The state ψ of the atom in one block evolves between jumps as

```math
\psi(t) = e^{-i(H_b - iK_b/2)t} \psi(0),
```

which [`core/trajectories.py`](../core/trajectories.py) evaluates through the eigendecomposition of H_b − iK_b/2. The squared norm of ψ decays at the rate ⟨ψ|K_b|ψ⟩. A jump occurs when the squared norm falls to a uniform random number drawn at the previous jump, and its time is found by Brent's method to 10⁻⁷ µs. The jump term (t, A, kernel) and the node k are then chosen with the probability

```math
p_k = \frac{w_k \lVert (A \otimes M_k)\psi \rVert^2}{\langle\psi|K_b|\psi\rangle},
```

and the state becomes the normalized (A ⊗ M_k)ψ in the target block t. The probabilities sum to one less the probability of a recoil above the kept axial levels, which removes the atom. At a fixed radius the mean over the trajectories of the normalized projector |ψ⟩⟨ψ|/⟨ψ|ψ⟩ obeys the master equation [1, 2]. The mean of ⟨n⟩ therefore converges to the value of the master equation as the inverse square root of the number of trajectories. Fig. 10.2a tests it for two atoms at rest ([Validation of the quasi-static approximation](README.md#validation-of-the-quasi-static-approximation)).

Each trajectory starts in |1,−1⟩ with an axial level drawn from the thermal distribution of its starting site at the initial axial temperature. The mean over these pure initial states is the thermal density matrix of chapters 8 and 9.

## B. Radial motion and transverse recoil

The atoms start at the positions and velocities of the orbits and starting phases of chapter 9. They move in the plane of the core under the force of Eq. (3) of chapter 9,

```math
F(r) = -V'(r)\left[1 - \langle\psi|\sin^2(k_t z)|\psi\rangle\right], \qquad V(r) = U\left[1 - p(r)\right].
```

The expectation is taken in the axial state ψ of the trajectory, its coherences between axial levels included. This is the Hellmann–Feynman theorem, with the state held fixed over a step. The equations are integrated by the velocity Verlet method [3]. A photon replaces the axial state, and the force follows the new state from the next step on. The radial velocity is not adjusted. The energy a cooling photon takes from the axial motion is therefore not returned to the radial motion. A photon emitted with the cosine u on the fiber axis carries the transverse momentum ħk√(1 − u²). The emission pattern of every channel is symmetric about the axis, which is the direction of the magnetic field. The azimuth φ of the photon is therefore uniform, and the atom recoils by the velocity

```math
\Delta\mathbf{v} = -v_R \sqrt{1 - u^2} (\cos\varphi, \sin\varphi), \qquad v_R = \frac{h}{m\lambda}.
```

The kinetic energy of the atom changes by m**v**·Δ**v** + m|Δ**v**|²/2. The first term vanishes on average over φ. The second is E_R(1 − u²), with E_R = mv_R²/2 = h²/(2mλ²). The table gives the emission pattern of a σ and a π photon and the mean transverse recoil that follows from it.

| emitted photon | emission pattern | mean transverse recoil |
|---|---|---|
| σ | 3(1 + u²)/8 | 3E_R/5 |
| π | 3(1 − u²)/4 | 4E_R/5 |

The eight Gauss–Legendre nodes of the kernels give both exactly, and [`checks.py`](checks.py) verifies it. The absorbed photons of the guided beams travel along the axis and add no transverse momentum.

The radial energy is the kinetic energy plus V(r). Between photons it changes only by the work of the axial term V′(r)⟨ψ|sin²(k_t z)|ψ⟩ of the force ([Model](README.md#model-and-parameters)). The integration accumulates this work. The error of this integration is of the order of (ω_r Δt)², with ω_r the radial frequency and Δt the step. Over every trajectory the radial energy gained less the sum of E_R(1 − u²) over its photons and less that work therefore averages to zero. The validation tests this ([Validation](VALIDATION.md)).

## C. Losses

An atom is lost in three ways, each counted with its cause. It reaches the wall of the core and sticks to it. The wall is the circle inscribed in the contour of the core. It enters a site that binds fewer axial levels than it occupies. The atom then leaves the trap with the population of the levels above the bound ones as its probability. Otherwise it stays with these levels removed and its state normalized again. Or a recoil takes it above the bound levels of its site, as in the master equation.

## D. Statistics

The atoms of the cloud are the orbits and starting phases of chapter 9, with the weights w_a. Atom a receives N_a trajectories in proportion to w_a and at least two. The ⟨n⟩ of the cloud at the time t is the stratified mean over the trajectories still trapped,

```math
\bar n(t) = \frac{\sum_a w_a f_a \bar n_a}{\sum_a w_a f_a}, \qquad \sigma^2(t) = \frac{\sum_a w_a^2 f_a^2 s_a^2 / k_a}{\left(\sum_a w_a f_a\right)^2},
```

Here n̄_a is the mean and s_a² the variance of the trajectories of atom a still trapped at t, and k_a is their number. The fraction f_a equals k_a/N_a. The random numbers of each trajectory come from a seed fixed by the run and the index of the trajectory. Each trajectory draws the thresholds of its jumps, the channel of each jump, the azimuth of each transverse kick and its other random numbers from four generators of its own. A change that alters the number of draws of one kind leaves the others in step, as a shorter step does. A run repeated with the same seeds does not give identical results, even on one machine. The last digits of the sums of the linear algebra differ from one run to the next. They move the times of some jumps. This changes the results within their standard errors.

## References

1. J. Dalibard, Y. Castin, and K. Mølmer, Phys. Rev. Lett. **68**, 580 (1992).
2. M. B. Plenio and P. L. Knight, Rev. Mod. Phys. **70**, 101 (1998).
3. W. C. Swope, H. C. Andersen, P. H. Berens, and K. R. Wilson, J. Chem. Phys. **76**, 637 (1982).
