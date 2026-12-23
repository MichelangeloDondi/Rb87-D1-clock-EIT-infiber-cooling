# 35. Double EIT in a tripod and a quadrupod

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

In double EIT a second dark resonance cancels the absorption on the blue sideband [1, 2]. Here a third tone couples |1,+1⟩ to the excited state of the clock scheme. A fourth tone couples |2,−1⟩. Can either leg or both lower ⟨n⟩ of the cloud below that of the clock scheme of Part IV? What do they cost in scattering, in field tolerance and in hardware? Each question is asked with the back-reflection and with the split beams.

## Physical model

The probe is the weak cooling beam of a tripod. The control and the third tone are its two strong couplings. The control places the narrow resonance on the red sideband, as in the clock scheme ([Sect. T.11](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). The third tone places its dark zero on the blue sideband. In terms of the offset ν of the probe the excitation spectrum S then obeys

```math
S(0) = 0, \qquad S(-\omega_z) = 0, \qquad S(+\omega_z) \simeq S_0. \qquad (P1)
```

In the analysis of double EIT both couplings travel in the same direction, opposite to the cooling beam [1]. The third leg is σ⁻ light in the forward beam on |1,+1⟩, with the dipole factor 1/12 of the probe. The fourth leg is σ⁺ light on |2,−1⟩, with the factor 1/4 of the control. Each leg reaches the excited state through F′ = 2 or through F′ = 1.

Through F′ = 2 the tone of the third leg also drives |1,−1⟩ → |2′,−2⟩ with a dipole factor of 1/2. This sublevel holds most of the dark state. Through F′ = 1 the transition has no partner, since F′ = 1 has no m′ = −2 ([Sect. T.17](../../theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules)). The third leg therefore suits a clock scheme tuned near F′ = 1. Its tone is a second radio-frequency tone on the EOM, as in [Optical pumping by a second tone on the EOM](../../chapters/13_second_drive/README.md). It also drives |1,0⟩ → |1′,−1⟩ and so empties |1,0⟩. The pair of |1,−1⟩ and |1,+1⟩ moves by 1.40 kHz/mG, like the second Λ system.

The fourth leg needs σ⁺ light. With the back-reflection it travels backward with the probe. The two then form a Raman pair with nearly equal wave vectors, which hardly couples to the motion. Whether the blue sideband still cancels is therefore open. With [split beams](../OPTICS.md#four-configurations-of-the-light) a polarizing beam splitter can combine the leg with the control, and the quarter-wave plate after it makes them σ⁺ and σ⁻. With both legs the scheme is a quadrupod with three dark resonances. Two of them could cancel the blue sideband at two trap frequencies of the cloud,

```math
S(-\omega_z) = S(-\omega_z') = 0. \qquad (P2)
```

## Numerical protocol

From the model of Part IV, each scheme is optimized in each optics with its own tones and settings. The tripod adds the third leg, through F′ = 2 or with the scheme tuned near F′ = 1. The quadrupod adds both legs, with the fourth one backward in both optics. A forward fourth leg needs split beams, since the forward tones of the back-reflection share one polarization.

Each scheme is searched in each optics for one atom on the axis and then for the cloud. The added legs form near-resonant Raman pairs with the clock states, so the model treats them coherently. Each search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the loss of atoms and the scattering from |1,−1⟩. Last come the populations of the added sublevels and the tolerance to the field. With the added tones off, each search must return the optimum of its optics. Reduced to four levels in the Lamb–Dicke limit, the tripod must reproduce the vanishing absorption on the blue sideband of [1].

## Experimental decision

Whether a second dark resonance lowers ⟨n⟩ enough to justify its tone, and in which optics. With the back-reflection the tripod through F′ = 1 needs only the second tone on the EOM of [chapter 13](../../chapters/13_second_drive/README.md). The scheme is then tuned near F′ = 1. A forward fourth leg needs the split beams. The test is ⟨n⟩ from the sideband asymmetry against the frequency of the added tone. Its minimum should fall where the dark zero meets the blue sideband.

## References

1. J. Evers and C. H. Keitel, Europhys. Lett. **68**, 370 (2004).
2. M. Qiao, Y. Wang, Z. Cai, B. Du, P. Wang, C. Luan, W. Chen, H.-R. Noh, and K. Kim, Phys. Rev. Lett. **126**, 023604 (2021).
