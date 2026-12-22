# Appendix 13. A modulator with two drives

<!-- begin nav -->
[← 12. Optical pumping with an additional laser](../12_pump_laser/README.md) · [13. Optical pumping by a second tone on the EOM](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [14. Polarization purity →](../14_polarization/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The index of the second drive](#a-the-index-of-the-second-drive) · [B. Lines near a two-photon resonance](#b-lines-near-a-two-photon-resonance)
<!-- end contents -->

## A. The index of the second drive

The pump is the line with n = 0 and m = +1 of Eq. (13.1), and the control is the carrier. The ratio of their amplitudes therefore fixes the index of the second drive,

```math
\frac{\Omega_\mathrm{pump}}{\Omega_c} = \frac{J_1(\beta_2)}{J_0(\beta_2)}, \qquad f_2 = \nu_\mathrm{pump} - \nu_c. \qquad (13.2)
```

Both Rabi frequencies are the reduced ones, which the dipole factor of a transition multiplies. The probe and the F = 2 repumper fix β and f_EOM as before ([chapter 4](../04_eom_aom/README.md)). The amplitude A of the laser follows from the control, which keeps the factor J₀(β)J₀(β₂).

The code keeps every line whose power exceeds a set fraction of that of the control, forward and returned ([`core/optics.py`](../../core/optics.py)). Each enters the model as one more incoherent tone.

## B. Lines near a two-photon resonance

Two lines whose frequencies differ by nearly the interval of two ground sublevels can drive a Raman transition between them. The model leaves out that coherence. For each such pair the code computes the Raman coupling

```math
\Omega_R = \sum_e \frac{\Omega_{1e} \Omega_{2e}}{D_{1e} + D_{2e}} \qquad (13.3)
```

through every excited sublevel e, with the Rabi frequencies and the detunings of the two lines there, and compares it with that of the probe and the control. A setting is refused when a pair within 5 MHz of a two-photon resonance has more than <!--v:raman_max-->1<!--/v--> percent of the coupling of the clock pair. Table 13.1 gives the largest ratio at the settings of the final clouds.
