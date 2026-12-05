# Appendix to chapter 1: derivations

## A. The dark state and the narrow resonance

At $`\delta = 0`$ both ground states sit at the energy $`\hbar\Delta`$ of the rotating frame. The fields couple $`|e\rangle`$ only to the bright combination

```math
|B\rangle = \frac{\Omega_p|g_1\rangle + \Omega_c|g_2\rangle}{\Omega}, \qquad \Omega^2 = \Omega_c^2 + \Omega_p^2, \qquad (A1)
```

with the Rabi frequency $`\Omega`$, while

```math
|D\rangle = \frac{\Omega_c|g_1\rangle - \Omega_p|g_2\rangle}{\Omega} \qquad (A2)
```

is dark. In the subspace $`\{|e\rangle, |B\rangle\}`$ the Hamiltonian is $`\hbar\begin{pmatrix} 0 & \Omega/2 \\ \Omega/2 & \Delta \end{pmatrix}`$. For $`\Delta > 0`$ its upper eigenstate, the narrow state $`|+\rangle = \cos\theta|B\rangle + \sin\theta|e\rangle`$ with $`\tan 2\theta = \Omega/\Delta`$, lies above $`|D\rangle`$ by

```math
\delta_+ = \frac{\sqrt{\Delta^2 + \Omega^2} - \Delta}{2} \qquad (A3)
```

and decays at

```math
\gamma_+ = \Gamma\sin^2\theta = \frac{\Gamma}{2}\left(1 - \frac{\Delta}{\sqrt{\Delta^2 + \Omega^2}}\right). \qquad (A4)
```

For $`\Omega \ll \Delta`$, $`\delta_+ \simeq \Omega^2/4\Delta`$ and $`\gamma_+ \simeq \Gamma\delta_+/\Delta`$: the narrow resonance is narrower than $`\Gamma`$ by the ratio of its light shift to the detuning.

## B. The cooling and heating rates

To first order in $`\eta`$, $`e^{\pm i\eta(a + a^\dagger)} \simeq 1 \pm i\eta(a + a^\dagger)`$, and the motion couples to the atom through $`(a + a^\dagger)F`$ with

```math
F = -\frac{i\eta\Omega_p}{2}|e\rangle\langle g_1| + \frac{i\eta\Omega_c}{2}|e\rangle\langle g_2| + \mathrm{h.c.}, \qquad (B1)
```

the two signs being those of the probe, traveling along $`-z`$, and of the control, traveling along $`+z`$. On the dark state, $`F|D\rangle = -i(\eta\Omega_p\Omega_c/\Omega)|e\rangle`$: the two fields add, because the dark state depends on position through the difference of their wave vectors, $`2k`$ for counter-propagating beams. The transition $`|D, n\rangle \to |e, n-1\rangle`$ therefore has the amplitude $`\sqrt{n}V`$, with

```math
V^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2}. \qquad (B2)
```

After the transition, the atom evolves in $`\{|e\rangle, |B\rangle\}`$ at the energy of the initial state, $`\hbar(\Delta + \omega_z)`$ when a phonon is removed and $`\hbar(\Delta - \omega_z)`$ when one is added, and it leaves by decay. The rate of each process is $`nV^2\Gamma|G(E)|^2`$ or $`(n+1)V^2\Gamma|G(E)|^2`$, with the resolvent element

```math
G(E) = \left[E + \frac{i\Gamma}{2} - \frac{\Omega^2/4}{E - \Delta}\right]^{-1} \qquad (B3)
```

evaluated at $`E = \Delta \pm \omega_z`$. This gives the rates of the chapter [1, 2],

```math
A_\mp = \frac{V^2 \Gamma}{\left(\Delta \pm \omega_z \mp \Omega^2/4\omega_z\right)^2 + \Gamma^2/4}, \qquad (B4)
```

and the rate equation for the populations $`P_n`$ of the axial levels,

```math
\dot P_n = A_-\left[(n+1)P_{n+1} - nP_n\right] + A_+\left[nP_{n-1} - (n+1)P_n\right]. \qquad (B5)
```

Its mean obeys $`\langle\dot n\rangle = -W\langle n\rangle + A_+`$ with $`W = A_- - A_+`$, so $`\langle n\rangle`$ relaxes exponentially to $`A_+/W`$ from any start, and the eigenvalues of Eq. (B5) are $`-kW`$, $`k = 0, 1, 2, \ldots`$ At $`\delta = 0`$ the dark state does not scatter, so the diffusion from the recoil of spontaneous emission, a term of the same order in $`\eta`$ for a scattering atom, vanishes here. The expansion holds when $`\eta^2(2\langle n\rangle + 1) \ll 1`$ and when the rates are small against the narrow width, $`A_- \ll \gamma_+`$.

## C. The cooling condition and the floor

$`A_-`$ is largest when its denominator in Eq. (B4) is smallest, at $`\Omega^2/4\omega_z = \Delta + \omega_z`$, which is Eq. (2) of the chapter, $`\delta_+ = \omega_z`$: the narrow state sits on the red sideband. There $`A_- = 4V^2/\Gamma`$, and the heating denominator is $`(2\Delta)^2 + \Gamma^2/4`$, so

```math
\frac{A_+}{A_- - A_+} = \left(\frac{\Gamma}{4\Delta}\right)^2 \qquad (C1)
```

exactly. With $`\Omega^2 = p\cdot 4\omega_z(\Delta + \omega_z)`$ the cooling denominator is $`(1 - p)^2(\Delta + \omega_z)^2 + \Gamma^2/4`$, so $`A_-`$ falls to half its maximum at $`|p - 1| = \Gamma/2(\Delta + \omega_z)`$. The chapter writes the placement as $`x = (p - 1)\Delta/\Gamma`$, whose half width is $`|x| \simeq 1/2`$ at every detuning.

## D. The trap, the recoil and the branching ratio

Two counter-propagating trap beams of 500 mW each in the LP01 mode, $`I(r) \propto J_0^2(u_{01}r/a)`$ with the 1/e² radius 19 µm, make a standing wave with the peak intensity $`4P/(\pi a^2 J_1^2(u_{01}))`$ at an antinode. With $`\alpha(5S_{1/2}) = 687.3`$ a.u. at 1064 nm [3] the depth is $`U = \alpha I/2\epsilon_0 c = h \times 11.19`$ MHz (536.9 µK) [4], and the axial frequency at the bottom of $`-U\cos^2(k_t z)`$ is $`\omega_z = k_t\sqrt{2U/m} = 2\pi \times 301.24`$ kHz. Its 37 harmonic levels with $`\hbar\omega_z(n + 1/2) < U`$ are kept. The Lamb–Dicke parameter of one 795 nm photon along the axis is $`\eta = k\sqrt{\hbar/2m\omega_z} = \sqrt{\omega_R/\omega_z} = 0.110`$, with $`\omega_R/2\pi = 3.632`$ kHz.

The emitted photon of either decay changes $`m`$ by one unit, so its direction follows the σ dipole pattern $`(3/16\pi)(1 + \cos^2\vartheta)`$ about the field axis, the fiber axis. Its projection $`u = \cos\vartheta`$ on the axis is distributed as $`3(1 + u^2)/8`$ on $`[-1, 1]`$, with $`\langle u^2\rangle = 2/5`$, and the kick is $`e^{-i\eta u(a + a^\dagger)}`$. The master equation integrates over $`u`$ with eight Gauss–Legendre nodes.

The decay rates of $`|e\rangle`$ into $`|g_1\rangle`$ and $`|g_2\rangle`$ are $`\Gamma|d_1|^2`$ and $`\Gamma|d_2|^2`$, where $`d_{1,2}`$ are the dipole matrix elements of the two legs in units of $`\langle J\|er\|J'\rangle`$; without field and trap light, $`|d_1|^2 = 1/12`$ and $`|d_2|^2 = 1/4`$ [5]. The remaining two thirds of the decays leave the Λ system, which chapter 6 treats; the closed model gives the decay to the two ground states in this ratio, $`b_1 = 1/4`$ and $`b_2 = 3/4`$.

## E. The Rabi frequencies and the powers

A guided beam of power $`P`$ has the field amplitude $`E_0 = \sqrt{2I_0/\epsilon_0 c}`$ on the axis, with $`I_0 = P/(\pi a^2 J_1^2(u_{01}))`$, and drives a leg at $`\Omega = |d|\langle J\|er\|J'\rangle E_0/\hbar`$, with $`\langle J\|er\|J'\rangle = 2.537 \times 10^{-29}`$ C m [5]. The 795 nm light is taken in the same LP01 mode as the trap.

## F. The numerical method

The density matrix of the three internal states and the $`N`$ axial levels has dimension $`(3N)^2 = 12321`$ for $`N = 37`$. The master equation is solved without forming its generator. The time evolution uses the shift-and-invert Krylov method of van den Eshof and Hochbruck [6], and the stationary state is computed directly with $`N = 20`$ levels; [`core/lindblad.py`](../core/lindblad.py) describes both, and the [validation](VALIDATION.md) checks them against dense solutions.

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
3. Y.-J. Chen, L. F. Gonçalves, and G. Raithel, Phys. Rev. A **92**, 060501(R) (2015).
4. R. Grimm, M. Weidemüller, and Y. B. Ovchinnikov, Adv. At. Mol. Opt. Phys. **42**, 95 (2000).
5. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.3.
6. J. van den Eshof and M. Hochbruck, SIAM J. Sci. Comput. **27**, 1438 (2006).
