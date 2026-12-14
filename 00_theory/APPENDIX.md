# Appendix 0. EIT cooling theory

<!-- begin nav -->
[0. EIT cooling theory](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [1. Three-level model →](../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The two-level atom in the rotating frame](#a-the-two-level-atom-in-the-rotating-frame) · [B. The excitation spectrum of the Λ system](#b-the-excitation-spectrum-of-the-λ-system) · [C. The cooling and heating rates](#c-the-cooling-and-heating-rates) · [D. The Breit–Rabi formula and the clock field](#d-the-breitrabi-formula-and-the-clock-field) · [E. Two excited states](#e-two-excited-states)
<!-- end contents -->

This appendix derives the results that the sections of the chapter state. Each derivation starts from a Hamiltonian of the chapter and uses only algebra, so that a reader can repeat it line by line.

## A. The two-level atom in the rotating frame

In the laboratory frame the atom of Sect. 0.2 has the Hamiltonian ħω₀|e⟩⟨e| − d·E(t). The field is E(t) = ℰ ε cos ωt, of amplitude ℰ and polarization ε. With Ω = −⟨e|d·ε|g⟩ℰ/ħ taken real, the coupling is ħΩ cos ωt (|e⟩⟨g| + |g⟩⟨e|). The frame that rotates with the field is defined by the unitary transformation exp(iωt|e⟩⟨e|). In it the coupling becomes (ħΩ/2)(1 + e^{2iωt})|e⟩⟨g| + h.c. The state |e⟩ acquires the energy −ħ(ω − ω₀) = −ħD. The rotating-wave approximation drops the terms at 2ω, which average out over times long compared with 1/ω. Adding ħD to every energy changes no dynamics and gives Eq. (0.1). Its eigenvalues solve (D − E/ħ)(−E/ħ) − Ω²/4 = 0, which is Eq. (0.2).

The decay of |e⟩ at the rate Γ enters the master equation through the jump operator √Γ|g⟩⟨e|. For the density matrix ρ in the basis |g⟩, |e⟩ it gives the optical Bloch equations

```math
\dot\rho_{ee} = -\Gamma\rho_{ee} - \frac{i\Omega}{2}\left(\rho_{ge} - \rho_{eg}\right), \qquad \dot\rho_{eg} = \left(iD - \frac{\Gamma}{2}\right)\rho_{eg} - \frac{i\Omega}{2}\left(\rho_{gg} - \rho_{ee}\right). \qquad (A1)
```

In the stationary state the second equation gives ρ_eg = (Ω/2)(ρ_gg − ρ_ee)/(D + iΓ/2), and the first then gives Γρ_ee = Γ(Ω²/4)(ρ_gg − ρ_ee)/(D² + Γ²/4). With ρ_gg + ρ_ee = 1,

```math
\rho_{ee} = \frac{\Omega^2/4}{D^2 + \Gamma^2/4 + \Omega^2/2} = \frac{1}{2}\frac{s}{1 + s}, \qquad s = \frac{2\Omega^2}{\Gamma^2 + 4D^2}, \qquad (A2)
```

and Γρ_ee is the scattering rate of Eq. (0.3). The same physics appears in the non-Hermitian Hamiltonian H − iħΓ|e⟩⟨e|/2. To second order in Ω, its eigenvalue that continues |g⟩ is

```math
\lambda_g \simeq D + \frac{\Omega^2/4}{D + i\Gamma/2} = D + \frac{\Omega^2 D/4}{D^2 + \Gamma^2/4} - \frac{i}{2}\frac{\Gamma\Omega^2/4}{D^2 + \Gamma^2/4}: \qquad (A3)
```

its real part is the light shift of Eq. (0.2), and its width −2 Im λ_g is the weak-drive scattering rate of Eq. (0.3). The width of the light-shifted ground state is the rate at which it scatters photons. Section 0.5 uses this identity for the narrow dressed state.

## B. The excitation spectrum of the Λ system

A weak probe drives the atom out of |g₁⟩, which stays populated to lowest order in Ω_p. In the frame of Eq. (0.4) |g₁⟩ has the energy E = Δ + δ. The amplitudes c_e and c₂ that the probe builds in |e⟩ and |g₂⟩ follow it at this energy. They obey the Schrödinger equation of the non-Hermitian Hamiltonian of |e⟩ and |g₂⟩ with the probe as a source,

```math
\left(E + \frac{i\Gamma}{2}\right)c_e - \frac{\Omega_c}{2}c_2 = \frac{\Omega_p}{2}, \qquad (E - \Delta)c_2 - \frac{\Omega_c}{2}c_e = 0. \qquad (A4)
```

The second equation gives c₂ = (Ω_c/2)c_e/(E − Δ), the round trip to |g₂⟩. The first then gives c_e = (Ω_p/2)G_{Ω_c}(E) with the propagator of Eq. (0.12). The atom leaves through the decay of |e⟩ at the rate Γ|c_e|², which is Eq. (0.13). Only |e⟩ decays, so the same rate is −2 Im[(Ω_p/2)c_e] = −2 Im A. This is the optical theorem. Multiplying Eq. (A4) by the conjugate amplitudes and taking the imaginary part gives −2 Im[(Ω_p/2)c_e] = Γ|c_e|². Multiplying out G with E = Δ + δ gives the last form of Eq. (0.13).

**The pole decomposition.** The denominator of G_Ω(E) = (E − Δ)/[(E + iΓ/2)(E − Δ) − Ω²/4] is the characteristic polynomial of the matrix with Δ and −iΓ/2 on its diagonal and Ω/2 off it. It therefore equals (E − λ₊)(E − λ₋). For λ₊ ≠ λ₋ the partial fractions of (E − Δ)/[(E − λ₊)(E − λ₋)] are Eq. (0.14), with r₊ + r₋ = 1. For Ω > 0 at E = Δ each term is r±/(Δ − λ±) = −1/(λ± − λ∓). This gives Eq. (0.15).

The squared pole separation is (λ₊ − λ₋)² = (Δ + iΓ/2)² + Ω². At Δ = 0 and Ω = Γ/2 the denominator becomes (E + iΓ/4)². The numerator E still vanishes at resonance. For Δ = 0 the rate away from δ = 0 is S₀ divided by 1 + 4(δ − Ω²/(4δ))²/Γ². It reaches S₀ at δ = ±Ω/2.

**The form of Fano.** By Eq. (0.10) Ω_c²/4 = δ₊(Δ + δ₊). Hence (Δ + δ)δ − Ω_c²/4 = (δ − δ₊)(Δ + δ + δ₊). Eq. (0.13) is therefore exactly

```math
S(\delta) = \frac{\Gamma\Omega_p^2}{4}\frac{\delta^2}{(\Delta + \delta + \delta_+)^2\left[(\delta - \delta_+)^2 + \gamma(\delta)^2/4\right]}, \qquad \gamma(\delta) = \frac{\Gamma\delta}{\Delta + \delta + \delta_+}, \qquad (A5)
```

with γ(δ₊) = Γδ₊/(Δ + 2δ₊) = Γ sin²θ = γ₊. For |δ| ≪ Δ the slowly varying factors take their values at δ₊. Then Δ + δ + δ₊ ≃ Δ + 2δ₊ and γ(δ) ≃ γ₊. With (Δ + 2δ₊)γ₊ = Γδ₊ Eq. (A5) becomes Eq. (0.16). The relative error is of order |δ|/Δ. It is of order Γ/Δ near the narrow peak, where γ(δ) varies. It is below <!--v:form_dev-->1<!--/v--> percent between the two sidebands at the settings of Table 0.1 ([validation](VALIDATION.md#the-excitation-spectrum)). At δ = δ₊ Eq. (A5) gives S = Ω_p²/Γ = S₀ exactly.

## C. The cooling and heating rates

The coupling H₁ of Eq. (0.21) takes |D, n⟩ to |e, n − 1⟩ with the amplitude √n V of Eq. (0.20). The energy of |D, n⟩ is Δ + nω_z. Measured from the motional energy (n − 1)ω_z of the final state, the atom therefore arrives at the energy E = Δ + ω_z. There the control and the probe dress |e, n − 1⟩ with |B, n − 1⟩ as in Eq. (A4), with the Rabi frequency Ω of the bright state. The atom decays from |e⟩. The rate is that of Appendix B with Ω_p/2 replaced by √n V and E by Δ + ω_z. It is nA₋ with A₋ of Eq. (0.22), and likewise (n + 1)A₊ at E = Δ − ω_z. With E = Δ ± ω_z the bracket of Eq. (0.12) is Δ ± ω_z + iΓ/2 ∓ Ω²/4ω_z. This gives the last form of Eq. (0.22). At the cooling condition of Eq. (0.26) the real part of this bracket vanishes for A₋ and equals 2Δ for A₊, so that

```math
A_- = \frac{4V^2}{\Gamma}, \qquad A_+ = \frac{V^2\Gamma}{4\Delta^2 + \Gamma^2/4}, \qquad \frac{A_+}{A_- - A_+} = \frac{\Gamma^2}{16\Delta^2}, \qquad (A6)
```

which are Eqs. (0.27) and (0.28). After a shift of the summation index in each term, the mean of the rate equation (0.24) obeys

```math
\frac{d\langle n\rangle}{dt} = \sum_n n\dot P_n = -(A_- - A_+)\langle n\rangle + A_+, \qquad (A7)
```

whose solution is Eq. (0.25).

## D. The Breit–Rabi formula and the clock field

For J = 1/2 the Hamiltonian of Eq. (0.30) conserves m_F and couples at most the two product states |m_J = +1/2, m_I = m_F − 1/2⟩ and |m_J = −1/2, m_I = m_F + 1/2⟩. With A_hfs = ħω_hfs/2 the hyperfine constant and I·J = I_zJ_z + (I₊J₋ + I₋J₊)/2, the block of m_F is

```math
\begin{pmatrix} \frac{A_\mathrm{hfs}}{2}\left(m_F - \frac{1}{2}\right) + \mu_B B\left[\frac{g_J}{2} + g_I\left(m_F - \frac{1}{2}\right)\right] & \frac{A_\mathrm{hfs}}{2}\sqrt{\left(I + \frac{1}{2}\right)^2 - m_F^2} \\ \frac{A_\mathrm{hfs}}{2}\sqrt{\left(I + \frac{1}{2}\right)^2 - m_F^2} & -\frac{A_\mathrm{hfs}}{2}\left(m_F + \frac{1}{2}\right) + \mu_B B\left[-\frac{g_J}{2} + g_I\left(m_F + \frac{1}{2}\right)\right] \end{pmatrix}. \qquad (A8)
```

Half its trace is −A_hfs/4 + g_Iμ_B m_F B, and its eigenvalues lie ±(1/2)[(A_hfs m_F + (g_J − g_I)μ_B B)² + A_hfs²((I + 1/2)² − m_F²)]^{1/2} from it. With A_hfs(2I + 1)/2 = ħω_hfs the root is (ħω_hfs/2)(1 + 4m_F x/(2I + 1) + x²)^{1/2}, which gives Eq. (0.31). Its expansion to first order in x gives Eq. (0.32).

The clock pair has m_F = +1 in F = 2 and m_F = −1 in F = 1, so that its frequency is

```math
\omega_\mathrm{clock} = \frac{2g_I\mu_B B}{\hbar} + \frac{\omega_\mathrm{hfs}}{2}\left[\sqrt{1 + x + x^2} + \sqrt{1 - x + x^2}\right] = \omega_\mathrm{hfs} + \frac{2g_I\mu_B B}{\hbar} + \frac{3}{8}\omega_\mathrm{hfs}x^2 + O(x^4), \qquad (A9)
```

This is Eq. (0.33), and its derivative vanishes at Eq. (0.34). The second pair has m_F = +2 in F = 2 and m_F = 0 in F = 1. The root is exactly 1 + x for m_F = +2. The same steps give δ_Z = (ω_hfs/2)(x − x²/4) + O(x⁴), whose first term is Eq. (0.36).

**Reversing the field.** Reversing the field is equivalent to exchanging σ⁺ and σ⁻ between the two beams. This holds because the energy of |F, m_F⟩ in the field −B equals that of |F, −m_F⟩ in the field B.

## E. Two excited states

The probe and the control reach two excited states with the couplings of Sect. 0.25. The state |F′ = 2⟩ is at the detuning Δ and |F′ = 1⟩ is at Δ + ω′_hfs. The equations of Appendix B then become

```math
\begin{aligned}
\left(E + \frac{i\Gamma}{2}\right)c_{2'} - \frac{\Omega_c}{2}c_2 &= \frac{\Omega_p}{2}, \qquad \left(E + \omega'_\mathrm{hfs} + \frac{i\Gamma}{2}\right)c_{1'} - \frac{\kappa_c\Omega_c}{2}c_2 = \frac{\kappa_p\Omega_p}{2}, \\
(E - \Delta)c_2 &= \frac{\Omega_c}{2}c_{2'} + \frac{\kappa_c\Omega_c}{2}c_{1'}, \qquad (A10)
\end{aligned}
```

with E = Δ + δ. For |δ| ≪ Δ the two excited states follow the ground states adiabatically. Then E + iΓ/2 ≃ 1/Π₂ and E + ω′_hfs + iΓ/2 ≃ 1/Π₁, with Π₂ and Π₁ of Eq. (0.43). Hence c₂′ = Π₂(Ω_p + Ω_c c₂)/2 and c₁′ = Π₁(κ_pΩ_p + κ_cΩ_c c₂)/2. Inserted in the last equation, they give δc₂ = χ_R + χ_c c₂. Hence c₂ = χ_R/(δ − χ_c). The amplitude of the probe is the sum of its two paths, A = (Ω_p/2)c₂′ + (κ_pΩ_p/2)c₁′ = χ_p + χ_R c₂. This is Eq. (0.42) with χ_p, χ_c and χ_R of Eq. (0.43). Its zero is δ₀ = χ_c − χ_R²/χ_p. Since (Π₂ + κ_c²Π₁)(Π₂ + κ_p²Π₁) − (Π₂ + κ_cκ_pΠ₁)² = (κ_c − κ_p)²Π₂Π₁, the zero is Eq. (0.44).

**The zeros of the paths.** The path through F′ = 2 vanishes for c₂ = −Ω_p/Ω_c, at δ = χ_c − χ_RΩ_c/Ω_p = (Ω_c²/4)κ_c(κ_c − κ_p)Π₁. The path through F′ = 1 vanishes for c₂ = −κ_pΩ_p/κ_cΩ_c, at δ = (Ω_c²/4)(1 − κ_c/κ_p)Π₂. For the clock system (κ_c = −1 and κ_p = 1) these are Ω_c²/2(Δ + ω′_hfs) and Ω_c²/2Δ.

**The height.** To first order in Γ, Im Π₂ = −ΓΠ₂²/2 and Im Π₁ = −ΓΠ₁²/2. Hence γ₊ = −2 Im χ_c = Γ(Ω_c²/4)(Π₂² + κ_c²Π₁²), with Π₂ and Π₁ real. At δ = Re χ_c the amplitude is A ≃ χ_p − 2iχ_R²/γ₊, and S = −2 Im A ≃ 4χ_R²/γ₊. With κ_cκ_p = −1 we have χ_R = (Ω_pΩ_c/4)(Π₂ − Π₁). Then S/S₀ = (Π₂ − Π₁)²/(Π₂² + κ_c²Π₁²), which is Eq. (0.45).

**The depth.** Near Re δ₀ and far from χ_c the amplitude is A ≃ χ_p(δ − δ₀)/(Re δ₀ − χ_c). Its modulus is smallest at δ = Re δ₀, where |A| = |χ_p||Im δ₀|/|χ_c − δ₀|. To first order in Γ,

```math
\mathrm{Im}(\delta_0) = -\frac{\Gamma}{2}\frac{\Omega_c^2}{4}(\kappa_c - \kappa_p)^2(1 + \kappa_p^2)\frac{\Pi_2^2\Pi_1^2}{(\Pi_2 + \kappa_p^2\Pi_1)^2}, \qquad \chi_c - \delta_0 = \frac{\chi_R^2}{\chi_p} = \frac{\Omega_c^2}{4}\frac{(\Pi_2 + \kappa_c\kappa_p\Pi_1)^2}{\Pi_2 + \kappa_p^2\Pi_1}, \qquad (A11)
```

and with |χ_p| = (Ω_p²/4)(Π₂ + κ_p²Π₁) and S₀ = Ω_p²/Γ,

```math
\frac{2|A|_\mathrm{min}}{S_0} = \frac{\Gamma^2}{4}(\kappa_c - \kappa_p)^2(1 + \kappa_p^2)\left(\frac{\Pi_2\Pi_1}{\Pi_2 + \kappa_c\kappa_p\Pi_1}\right)^2. \qquad (A12)
```

With κ_cκ_p = −1 we have Π₂Π₁/(Π₂ − Π₁) = 1/ω′_hfs for real Π₂ and Π₁. This gives Eq. (0.46). The depth does not depend on Δ, Ω_c or Ω_p.
