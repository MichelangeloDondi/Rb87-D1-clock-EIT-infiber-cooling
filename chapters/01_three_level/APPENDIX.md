# Appendix 1. Model specification

<!-- begin nav -->
[← Theory](../../theory/README.md) · [1. Three-level model](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [2. Lattice-site motion →](../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Trap, recoil and branching ratio](#a-trap-recoil-and-branching-ratio) · [B. Rabi frequencies and powers](#b-rabi-frequencies-and-powers) · [C. Numerical method](#c-numerical-method) · [References](#references)
<!-- end contents -->

The closed forms of EIT cooling are derived in the [theory](../../theory/README.md). This appendix specifies what the model of chapter 1 adds to them. It covers the trap, the recoil and the branching ratio. It then gives the relation between Rabi frequencies and powers and the numerical method.

## A. Trap, recoil and branching ratio

Two counter-propagating trap beams of power P = <!--v:power-->500<!--/v--> mW each in the LP01 mode form a standing wave with the peak intensity 4P/[πa_c²J₁²(j₀₁)] at an antinode. Each beam has the intensity profile J₀²(j₀₁r/a_c) at the distance r < a_c from the axis. Here j₀₁ = 2.405 is the first zero of J₀. The radius a_c = <!--v:a_c-->26.08<!--/v--> µm is chosen so that the intensity falls to e⁻² of its on-axis value at the 1/e² radius w = <!--v:w-->19<!--/v--> µm. The polarizability is α(5S₁/₂) = <!--v:alpha-->687.3<!--/v--> a.u. at 1064 nm [1]. The <!--v:N-->37<!--/v--> harmonic levels with ħω_z(n + 1/2) < U are retained.

The depth is U = αI/2ε₀c [2], h × <!--v:U-->11.19<!--/v--> MHz or <!--v:U_uK-->536.9<!--/v--> µK. The axial frequency at the bottom of the site −U cos²(k_t z) and the Lamb–Dicke parameter of one 795 nm photon of wave number k are

```math
\omega_z = k_t\left(\frac{2U}{m}\right)^{1/2}, \qquad \eta = k\left(\frac{\hbar}{2m\omega_z}\right)^{1/2} = \left(\frac{\omega_R}{\omega_z}\right)^{1/2}, \qquad \omega_R = \frac{\hbar k^2}{2m}.
```

They are ω_z/2π = <!--v:omega_z-->301.24<!--/v--> kHz, η = <!--v:eta-->0.110<!--/v--> and ω_R/2π = <!--v:omega_R-->3.632<!--/v--> kHz.

The photon emitted in either decay changes $`m_F`$ by one unit. Its direction therefore follows the σ dipole pattern $`(3/16\pi)(1 + \cos^2\vartheta)`$ about the quantization axis, which is the fiber axis. The projection $`u = \cos\vartheta`$ of this direction on the axis is distributed as $`\mathcal{N}(u) = 3(1 + u^2)/8`$ on $`[-1, 1]`$ with $`\langle u^2\rangle = 2/5`$. The recoil is $`e^{-i\eta u(a + a^\dagger)}`$. The master equation integrates over $`u`$ with eight Gauss–Legendre nodes.

The decay rates of $`|e\rangle`$ into $`|g_1\rangle`$ and $`|g_2\rangle`$ are $`\Gamma|d_1|^2`$ and $`\Gamma|d_2|^2`$. Here $`d_{1,2}`$ are the dipole matrix elements of the two legs in units of the reduced matrix element $`\langle J\|er\|J'\rangle`$. Without field and trap light, $`|d_1|^2 = 1/12`$ and $`|d_2|^2 = 1/4`$ [3]. The remaining two thirds of the decays leave the Λ system. Chapter 3 includes them through the sixteen sublevels of the D1 line. The closed model distributes the decay between the two ground states in this ratio, $`b_1 = 1/4`$ and $`b_2 = 3/4`$.

## B. Rabi frequencies and powers

A guided beam of power $`P`$ has the field amplitude on the axis

```math
E_0 = \sqrt{2I_0/\epsilon_0 c}, \qquad I_0 = \frac{P}{\pi a_c^2 J_1^2(j_{01})},
```

and drives a leg at

```math
\Omega = \frac{|d|\langle J\|er\|J'\rangle E_0}{\hbar},
```

with $`\langle J\|er\|J'\rangle = 2.537 \times 10^{-29}`$ C m [3]. The 795 nm light is assumed to occupy an LP01 mode with the radius of the trap mode.

## C. Numerical method

The density matrix of the three internal states and the $`N`$ axial levels has dimension (3N)² = <!--v:dimension-->12321<!--/v--> for N = <!--v:N-->37<!--/v-->. The master equation is solved without forming its generator as a matrix. The time evolution uses the shift-and-invert Krylov method of van den Eshof and Hochbruck [4], and the stationary state is computed directly with N = <!--v:N_stationary-->20<!--/v--> levels. Both are described in [`core/lindblad.py`](../../core/lindblad.py), and the [validation](VALIDATION.md) checks them against dense solutions. The recoil operator $`e^{i\eta(a + a^\dagger)}`$ is computed exactly in the harmonic basis from its Laguerre form [5]. A recoil that would take the atom above the kept levels removes it from the trace, which is counted as loss.

## References

1. Y.-J. Chen, L. F. Gonçalves, and G. Raithel, Phys. Rev. A **92**, 060501(R) (2015).
2. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
3. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
4. J. van den Eshof and M. Hochbruck, SIAM J. Sci. Comput. **27**, 1438 (2006).
5. K. E. Cahill and R. J. Glauber, Phys. Rev. **177**, 1857 (1969).
