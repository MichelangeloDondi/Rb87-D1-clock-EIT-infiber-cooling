# The model

[← README](../README.md) · [Testing the simulation](TESTING.md) · [Limitations](LIMITATIONS.md) · [Conventions and notation](NOTATION.md) · [Index](INDEX.md)

This page states the model that gives ⟨n⟩ of a moving cloud, from the light to the mean over the atoms. Every step names the chapter that derives it and the function that computes it. Chapters 1 to 10 build the model up one effect at a time, and the clouds from [chapter 14](../chapters/14_polarization/README.md) on use it as it stands here.

![The five steps of the model, from the light to the mean axial occupation of the cloud, each with its equation and its files](../images/model.png)

*__Fig. 1. The five steps of the model,__ each with its equation and its files in [`core/`](../core/README.md).*

## The light

One laser of frequency ν_L passes an electro-optic modulator (EOM) with the drive frequency f_EOM and the index β. The light leaves the fiber, passes an acousto-optic modulator (AOM) twice and returns with the shift f_A. The atoms see the lines of the modulator from both sides ([Appendix 4A](../chapters/04_eom_aom/APPENDIX.md#a-phase-modulator-sidebands)),

```math
\nu_n^\mathrm{f} = \nu_L + n f_\mathrm{EOM}, \quad P_n^\mathrm{f} = J_n^2(\beta)P, \qquad \nu_n^\mathrm{b} = \nu_L + f_A + n f_\mathrm{EOM}, \quad P_n^\mathrm{b} = R J_n^2(\beta)P, \qquad (1)
```

with P the forward power in the core and R the returned fraction. A second drive adds its own lines. The forward beam is σ⁻ light along +z and the returned beam σ⁺ light along −z. Every tone has the profile of the guided mode, so that its amplitude at the distance r from the axis is

```math
E_0(r) = \left[\frac{2P}{\varepsilon_0 c \pi a_c^2 J_1^2(j_{01})}\right]^{1/2} p(r)^{1/2}, \qquad p(r) = J_0^2\left(\frac{j_{01}r}{a_c}\right). \qquad (2)
```

A beam with the extinction ratio X also has the other circular component, with 10^{−X/10} of the power and a phase that the angle of its ellipse sets ([Appendix 14A](../chapters/14_polarization/APPENDIX.md#a-one-tone-with-two-circular-components)). The functions are `rabi_MHz` and `profile` in [`core/trap.py`](../core/trap.py). [`core/pumping.py`](../core/pumping.py) builds the tones of the modulators, and [`core/free.py`](../core/free.py) those with a frequency and a power of their own.

## The atom

The sublevels |g⟩ and |e⟩ are the eigenstates of the hyperfine, Zeeman and Stark terms together ([Sect. T.15](../theory/d1_line.md#t15-hyperfine-structure-and-zeeman-sublevels), [Appendix 11A](../chapters/11_d2_line/APPENDIX.md#a-the-hamiltonian-of-5p₃₂)),

```math
H_\mathrm{atom} = A \mathbf{I}\cdot\mathbf{J} + B_\mathrm{hfs}Q + \mu_B B\left(g_J J_z + g_I I_z\right) - \frac{U p(r)}{\alpha_g}\left[\alpha_0 + \alpha_2\frac{3J_x^2 - J(J + 1)}{J(2J - 1)}\right], \qquad (3)
```

with U the depth of the lattice on the axis, α_g the polarizability of the ground level and x the polarization of the lattice. The quadrupole term B_hfs and the tensor term α₂ exist for 5P₃/₂ alone. A tone of polarization q drives every transition g → e with

```math
\Omega_{ge} = \frac{\langle J\Vert er\Vert J'\rangle E_0}{\hbar}A_q[e, g], \qquad A_q[e, g] = \frac{\langle e|d_q|g\rangle}{\langle J\Vert er\Vert J'\rangle}. \qquad (4)
```

`hamiltonian` and `hamiltonian_d2` in [`core/structure.py`](../core/structure.py) hold Eq. (3), and `eigenstates` diagonalizes it. The polarizabilities are sums over states in [`core/polarizability.py`](../core/polarizability.py). A field tilted from the fiber mixes the polarizations of the tones ([chapter 17](../chapters/17_stretched_pair/README.md)).

## The lattice site

Along the fiber the atom moves in one site of the standing wave ([Appendix 2A](../chapters/02_lattice_motion/APPENDIX.md#a-site-spectrum)),

```math
H_z = \frac{p_z^2}{2m} + U p(r)\sin^2(k_t z), \qquad H_z|n\rangle = E_n(r)|n\rangle. \qquad (5)
```

A photon whose wave vector has the projection ku on the axis changes the level through ⟨n′|e^{ikuz}|n⟩. These matrix elements are computed on a grid, without an expansion in the Lamb–Dicke parameter. The function is `Lattice` in [`core/motion.py`](../core/motion.py).

## The master equation

The density matrix ρ holds the ground and the excited sublevels with the axial levels. It obeys

```math
\dot\rho = -\frac{i}{\hbar}[H, \rho] + \sum_j\left(L_j\rho L_j^\dagger - \tfrac{1}{2}\left\{L_j^\dagger L_j, \rho\right\}\right). \qquad (6)
```

The probe acts on every sublevel of its ground level and the control on every sublevel of the other one. Both stand in H with the recoil of the absorbed photon, in the frame that rotates with them. The other tones are weaker or far from resonance. They are eliminated, and each acts through a matrix S of light shifts and a matrix K of decay rates between the ground sublevels that it links ([Appendix 14C](../chapters/14_polarization/APPENDIX.md#c-the-coherent-model)),

```math
S_{gg'} = \tfrac{1}{4}\left(\Omega_g^* c_{g'} + c_g^*\Omega_{g'}\right), \qquad K_{gg'} = \Gamma c_g^* c_{g'}, \qquad c_g = \frac{\Omega_g/2}{D_g + i\Gamma_g/2}, \qquad (7)
```

with D_g the detuning of the transition out of g and Γ_g its saturated width. The jumps L_j are the decays into each ground sublevel by a photon of polarization q′. The photon leaves with the projection u of its direction on the axis and gives the recoil e^{−ikuz}. The distribution of u is 3(1 + u²)/8 for σ light and 3(1 − u²)/4 for π light. On the D2 line the paths through different excited levels interfere. `CoherentModel` in [`core/d1.py`](../core/d1.py) builds Eqs. (6) and (7). It refuses light in which two eliminated tones come near a two-photon resonance with a coupling that would matter.

## The moving atom

A cloud has too many atoms and distances for Eq. (6) as it stands. Each atom is therefore followed as a wave function ψ of its internal state and its axial motion ([Appendix 10A](../chapters/10_trajectories/APPENDIX.md#a-unraveling-of-the-block-generator)). Between two photons

```math
\psi(t) = e^{-i(H/\hbar - iK/2)t}\psi(0), \qquad K = \sum_j L_j^\dagger L_j, \qquad (8)
```

and a photon comes at the rate ⟨ψ|K|ψ⟩/⟨ψ|ψ⟩ and replaces ψ by L_jψ. The mean over many wave functions is the density matrix of Eq. (6). Across the core the atom moves on a classical orbit in the potential V(r) = U[1 − p(r)] ([Appendix 10B](../chapters/10_trajectories/APPENDIX.md#b-radial-motion-and-transverse-recoil)),

```math
m\ddot{\mathbf{r}} = -\nabla V(r)\left[1 - \langle\psi|\sin^2(k_t z)|\psi\rangle\right], \qquad \Delta v = \frac{\hbar k}{m}\left(1 - u^2\right)^{1/2} \text{ for each photon}, \qquad (9)
```

and in every step of 2 µs it has the light and the lattice of its present distance from the axis. An atom is lost at the wall of the core, or when a recoil lifts it above the bound levels. `follow` in [`core/trajectories.py`](../core/trajectories.py) solves Eqs. (8) and (9).

## The cloud

Every atom starts in one sublevel, |1,−1⟩ for the clock pair. Its axial level and its orbit follow from the two initial temperatures ([Appendix 9B](../chapters/09_radial_motion/APPENDIX.md#b-thermal-orbits)),

```math
P(n) \propto e^{-E_n/k_BT_z}, \qquad P(E, L) \propto e^{-E/k_BT_r}T_r(E, L), \qquad (10)
```

with E the radial energy, L the angular momentum and T_r(E, L) the period of the orbit. The orbits stay within the radius at which the depth has fallen to a tenth. ⟨n⟩ is the mean over the atoms still trapped, and its error follows from their scatter ([Appendix 10D](../chapters/10_trajectories/APPENDIX.md#d-statistics)). `thermal_orbits` in [`core/orbits.py`](../core/orbits.py) gives the orbits, and `evaluate` in [`core/ensemble.py`](../core/ensemble.py) follows the cloud.

## The settings of the light

A search looks for the lowest ⟨n⟩ between 7 and 10 ms. Its coordinates are the detuning Δ of the control, the ratio Ω_p/Ω_c and the two-photon detuning δ_eff. The power of the control follows from the offset ε of the narrow resonance from the red sideband,

```math
\frac{\left(\Delta^2 + \Omega^2\right)^{1/2} - \Delta}{2} = \omega_z + \delta_\mathrm{eff} + \varepsilon, \qquad (11)
```

with the settings of the other tones and the field beside them. Thousands of settings are compared with an estimate that takes a second. It solves a rate equation for the axial levels, with rates from Eq. (6) in second order of the recoil and averaged over the orbit of each atom ([Appendix 32A](../chapters/32_free_tones/APPENDIX.md#a-the-estimate)). The moving clouds then give the value at the settings found. `Estimate` in [`core/level_rates.py`](../core/level_rates.py) and `search` in [`core/optima.py`](../core/optima.py) do this for every configuration that the study compares.

## What the model leaves out

The motion across the core is classical and is not cooled. The excited atom moves in the potential of the ground state, and one atom does not absorb the light of another. The light, the field and the lattice have no noise unless a chapter adds it. [Limitations](LIMITATIONS.md) gives the weight of each approximation, and [the tests](TESTING.md#second-programs-and-published-experiments) compare the model with second programs and with experiments.
