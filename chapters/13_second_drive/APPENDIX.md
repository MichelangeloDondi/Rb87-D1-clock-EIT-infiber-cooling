# Appendix 13. A modulator with two drives

<!-- begin nav -->
[← 12. Optical pumping with an additional laser](../12_pump_laser/README.md) · [13. Optical pumping by a second tone on the EOM](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [14. Polarization purity →](../14_polarization/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The index of the second drive](#a-the-index-of-the-second-drive) · [B. Lines near a two-photon resonance](#b-lines-near-a-two-photon-resonance) · [C. The amplitudes of the paths](#c-the-amplitudes-of-the-paths)
<!-- end contents -->

## A. The index of the second drive

The pump is the line with n = 0 and m = +1 of Eq. (13.1), and the control is the carrier. The ratio of their amplitudes therefore fixes the index of the second drive,

```math
\frac{\Omega_\mathrm{pump}}{\Omega_c} = \frac{J_1(\beta_2)}{J_0(\beta_2)}, \qquad f_2 = \nu_\mathrm{pump} - \nu_c. \qquad (A13.1)
```

Both Rabi frequencies are the reduced ones, which the dipole factor of a transition multiplies. The probe and the F = 2 repumper fix β and f_EOM as before ([chapter 4](../04_eom_aom/README.md)). The amplitude A of the laser follows from the control, which keeps the factor J₀(β)J₀(β₂).

The code keeps every line whose power exceeds a set fraction of that of the control, forward and returned ([`core/optics.py`](../../core/optics.py)). Each enters the model as one more incoherent tone.

## B. Lines near a two-photon resonance

Two lines whose frequencies differ by nearly the interval of two ground sublevels can drive a Raman transition between them. The model leaves out that coherence. For each such pair the code computes the Raman coupling

```math
\Omega_R = \sum_e \frac{\Omega_{1e} \Omega_{2e}}{D_{1e} + D_{2e}} \qquad (A13.2)
```

through every excited sublevel e, with the Rabi frequencies and the detunings of the two lines there, and compares it with that of the probe and the control. A setting is refused when a pair within 5 MHz of a two-photon resonance has more than <!--v:raman_max-->1<!--/v--> percent of the coupling of the clock pair. Table 13.1 gives the largest ratio at the settings of the final clouds.

## C. The amplitudes of the paths

A photon of one tone leaves the atom in a superposition of the excited sublevels,

```math
|\psi_e\rangle = \sum_{e,g} \frac{\Omega_{eg}}{2\Delta_{eg} + i\Gamma} |e\rangle\langle g|\psi\rangle. \qquad (A13.3)
```

Its parts keep their relative phases, since one tone drives them all. A spontaneous photon of the polarization q then takes this state to d_q|ψ_e⟩. The quantum jump holds the sum over the excited sublevels,

```math
L_{q,F} = \sqrt{\Gamma} P_F d_q \sum_{e,g} \frac{\Omega_{eg}}{2\Delta_{eg} + i\Gamma} |e\rangle\langle g|, \qquad (A13.4)
```

with P_F the projector on the ground hyperfine level in which the atom ends. The photons that leave the atom in F = 1 and in F = 2 differ by 6.8 GHz, and their amplitudes do not interfere. Each jump also carries the recoil of both photons. For the probe and the control the model keeps the excited sublevels in the state, and the jump of Eq. (A13.4) acts on them as √Γ P_F d_q.

The weights of a path are the products of its two dipole matrix elements. With all the excited levels at one energy their sum is ⟨g′|d_q d_p†|g⟩, where p is the polarization absorbed. This operator acts on the electron alone. For p = σ⁺ and q = σ⁻ it would change m_J by two, so that it vanishes in 5S₁/₂. The weights of |1,−1⟩ → |1,+1⟩ are +4, −5 and +1 for F′ = 0, 1 and 2 on the D2 line, in units of 1/12, and −1 and +1 for F′ = 1 and 2 on the D1 line. At detunings far above the hyperfine splitting the leak falls as the fourth power of the detuning, and the sum of the rates as its square.
