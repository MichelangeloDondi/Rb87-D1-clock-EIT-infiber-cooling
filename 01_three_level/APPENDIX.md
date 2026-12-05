# Appendix to chapter 1: the specification of the model

The closed forms of EIT cooling are derived in [chapter 0](../00_theory/README.md). This appendix specifies the quantities that the model of chapter 1 adds to them: the trap, the recoil and the branching ratio, the relation between Rabi frequencies and powers, and the numerical method.

## A. The trap, the recoil and the branching ratio

Two counter-propagating trap beams of 500 mW each in the LP01 mode, $`I(r) \propto J_0^2(u_{01}r/a)`$ with the 1/e² radius $`a = 19`$ µm, form a standing wave with the peak intensity $`4P/(\pi a^2 J_1^2(u_{01}))`$ at an antinode, where $`u_{01}`$ is the first zero of $`J_0`$. With the polarizability $`\alpha(5S_{1/2}) = 687.3`$ a.u. at 1064 nm [1], the depth is $`U = \alpha I/2\epsilon_0 c = h \times 11.19`$ MHz (536.9 µK) [2], and the axial frequency at the bottom of $`-U\cos^2(k_t z)`$ is $`\omega_z = k_t\sqrt{2U/m} = 2\pi \times 301.24`$ kHz. The 37 harmonic levels with $`\hbar\omega_z(n + 1/2) < U`$ are retained. The Lamb–Dicke parameter of one 795 nm photon along the axis is $`\eta = k\sqrt{\hbar/2m\omega_z} = \sqrt{\omega_R/\omega_z} = 0.110`$, with the recoil frequency $`\omega_R/2\pi = 3.632`$ kHz.

The photon emitted in either decay changes $`m_F`$ by one unit, so that its direction follows the σ dipole pattern $`(3/16\pi)(1 + \cos^2\vartheta)`$ about the quantization axis, which is the fiber axis. Its projection $`u = \cos\vartheta`$ on the axis is distributed as $`\mathcal{N}(u) = 3(1 + u^2)/8`$ on $`[-1, 1]`$, with $`\langle u^2\rangle = 2/5`$, and the recoil is $`e^{-i\eta u(a + a^\dagger)}`$. The master equation integrates over $`u`$ with eight Gauss–Legendre nodes.

The decay rates of $`|e\rangle`$ into $`|g_1\rangle`$ and $`|g_2\rangle`$ are $`\Gamma|d_1|^2`$ and $`\Gamma|d_2|^2`$, where $`d_{1,2}`$ are the dipole matrix elements of the two legs in units of the reduced matrix element $`\langle J\|er\|J'\rangle`$; without field and trap light, $`|d_1|^2 = 1/12`$ and $`|d_2|^2 = 1/4`$ [3]. The remaining two thirds of the decays leave the Λ system; chapter 2 includes them with the sixteen sublevels of the D1 line. The closed model distributes the decay between the two ground states in this ratio, $`b_1 = 1/4`$ and $`b_2 = 3/4`$.

## B. The Rabi frequencies and the powers

A guided beam of power $`P`$ has the field amplitude $`E_0 = \sqrt{2I_0/\epsilon_0 c}`$ on the axis, with $`I_0 = P/(\pi a^2 J_1^2(u_{01}))`$, and drives a leg at $`\Omega = |d|\langle J\|er\|J'\rangle E_0/\hbar`$, with $`\langle J\|er\|J'\rangle = 2.537 \times 10^{-29}`$ C m [3]. The 795 nm light is assumed to occupy an LP01 mode with the radius of the trap mode; chapter 10 revises this assumption.

## C. The numerical method

The density matrix of the three internal states and the $`N`$ axial levels has dimension $`(3N)^2 = 12321`$ for $`N = 37`$. The master equation is solved without forming its generator as a matrix. The time evolution uses the shift-and-invert Krylov method of van den Eshof and Hochbruck [4], and the stationary state is computed directly with $`N = 20`$ levels; [`core/lindblad.py`](../core/lindblad.py) describes both, and the [validation](VALIDATION.md) checks them against dense solutions. The recoil operator $`e^{i\eta(a + a^\dagger)}`$ is computed exactly in the harmonic basis from its Laguerre form [5]; a recoil that would take the atom above the kept levels removes it from the trace, which is counted as loss.

## References

1. Y.-J. Chen, L. F. Gonçalves, and G. Raithel, Phys. Rev. A **92**, 060501(R) (2015).
2. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
3. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.3.
4. J. van den Eshof and M. Hochbruck, SIAM J. Sci. Comput. **27**, 1438 (2006).
5. K. E. Cahill and R. J. Glauber, Phys. Rev. **177**, 1857 (1969).
