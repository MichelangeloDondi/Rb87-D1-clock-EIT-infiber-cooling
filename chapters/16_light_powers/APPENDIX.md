# Appendix 16. Returned light and lattice power

<!-- begin nav -->
[← 15. Raman thermometry](../15_raman_thermometry/README.md) · [16. Returned light and lattice power](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [17. Stretched pair in a tilted field →](../17_stretched_pair/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The powers behind the returned fraction](#a-the-powers-behind-the-returned-fraction) · [B. The settings of the clouds](#b-the-settings-of-the-clouds)
<!-- end contents -->

## A. The powers behind the returned fraction

For the same probe at the atoms the electro-optic modulator must put the ratio

```math
\frac{J_1(\beta)}{J_0(\beta)} = \frac{1}{\sqrt{R}}\frac{\Omega_p^{(0)}}{\Omega_c^{(0)}} \qquad (A16.1)
```

between the amplitudes of its sideband and of its carrier. Here Ω⁽⁰⁾ are the reduced Rabi frequencies of the probe and of the control on their transitions. The forward sideband, the F = 1 repumper, then carries 1/R times the power of the probe. The returned carrier, the F = 2 repumper, carries R times the power of the control.

## B. The settings of the clouds

<!-- begin settings -->
| Setting | design of chapter 13 | R = 0.5 | R = 0.35 | R = 0.25 | R = 0.15 | R = 0.08 | 0.125 W | 0.25 W | 1 W | 2 W |
|---|---|---|---|---|---|---|---|---|---|---|
| Δ/2π (MHz) | 52 | 84 | 85 | 102 | 103 | 103 | 61 | 70 | 97 | 100 |
| Ω_p/Ω_c | 0.086 | 0.073 | 0.083 | 0.081 | 0.085 | 0.087 | 0.076 | 0.079 | 0.080 | 0.106 |
| ε/2π (kHz) | +25 | −15 | −10 | −21 | −14 | −14 | −4 | −10 | −26 | −22 |
| δ_eff/2π (kHz) | +4 | +89 | +45 | +85 | +75 | +71 | +84 | +75 | −1 | −353 |
| AOM, two passes (MHz) | −198 | −267 | −266 | −265 | −264 | −264 | −233 | −247 | −272 | −300 |
| field (G) | 3.2 | 4.4 | 4.1 | 6.3 | 6.3 | 6.4 | 4.2 | 4.2 | 10.1 | 10.8 |
| detuning of the pump (MHz) | −4 | −9 | −8 | −15 | −13 | −12 | −2 | −3 | −11 | −11 |
| Ω⁽⁰⁾/2π of the pump (MHz) | 0.82 | 0.87 | 0.89 | 1.42 | 1.52 | 1.52 | 0.69 | 0.78 | 0.99 | 0.79 |
<!-- end settings -->

*Table 16.1. The settings of the clock pair of the D2 line in the light of one EOM, optimized at each returned fraction and at each power of the lattice. The first column is the design of [chapter 13](../13_second_drive/README.md), and the second one is the design to build now.*

The index of the EOM follows from Eq. (A16.1). The pump is the second tone of the EOM on |1,−1⟩ → |0′,0⟩, and its detuning counts from this transition on the axis.
