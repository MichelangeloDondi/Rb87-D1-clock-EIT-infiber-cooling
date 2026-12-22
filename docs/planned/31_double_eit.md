# 31. Double EIT in a tripod and a quadrupod

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** In double EIT a second dark resonance cancels the absorption on the blue sideband [1, 2]. Here a third tone couples |1,+1⟩ to the excited state of the clock scheme. A fourth tone couples |2,−1⟩. Can either leg or both lower ⟨n⟩ of the cloud below that of the clock scheme of Part IV? What do they cost in scattering, in field tolerance and in hardware? Each question is asked with the back-reflection and with the split optics.

**Physical model.** The probe is the weak cooling beam of a tripod. The control and the third tone are its two strong couplings. The control places the narrow resonance on the red sideband, as in the clock scheme ([Sect. T.11](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). The third tone places its dark zero on the blue sideband. In the analysis of double EIT both couplings travel in the same direction, opposite to the cooling beam [1]. Each leg reaches the excited state through F′ = 2 or through F′ = 1. The table gives each transition with its dipole factor.

| Leg | Light | Through F′ = 2 | Through F′ = 1 |
| --- | --- | --- | --- |
| Probe | σ⁺, backward | \|1,−1⟩ → \|2′,0⟩, 1/12 | \|1,−1⟩ → \|1′,0⟩, 1/12 |
| Control | σ⁻, forward | \|2,+1⟩ → \|2′,0⟩, 1/4 | \|2,+1⟩ → \|1′,0⟩, 1/4 |
| Third leg | σ⁻, forward | \|1,+1⟩ → \|2′,0⟩, 1/12 | \|1,+1⟩ → \|1′,0⟩, 1/12 |
| Fourth leg | σ⁺ | \|2,−1⟩ → \|2′,0⟩, 1/4 | \|2,−1⟩ → \|1′,0⟩, 1/4 |

Through F′ = 2 the tone of the third leg also drives |1,−1⟩ → |2′,−2⟩, with a dipole factor of 1/2. This sublevel holds most of the dark state. The tone reaches it at nearly the detuning of the leg. Through F′ = 1 the transition has no partner, since F′ = 1 has no m′ = −2. The tone then reaches |2′,−2⟩ only through F′ = 2, which lies ω′_hfs/2π = 816.66 MHz higher ([Sect. T.17](../../theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules)). The third leg therefore suits a clock scheme tuned near F′ = 1. Its tone is a second radio-frequency tone on the EOM, as in [Optical pumping by a second tone on the EOM](../../chapters/13_second_drive/README.md). It also drives |1,0⟩ → |1′,−1⟩ and so empties |1,0⟩, the F = 1 sublevel of the second Λ system. Like the second Λ system, the pair of |1,−1⟩ and |1,+1⟩ moves by 1.40 kHz/mG ([Sect. T.21](../../theory/magnetic_field.md#t21-the-optimum-near-zero-field)).

Each scheme is computed in both optics of [Optics on the fiber axis](../OPTICS.md#four-configurations-of-the-light). The table gives how each optics makes the light ([Probe and control separated before the fiber](24_separated_probe_control.md)).

| Light | Back-reflection optics | Split optics |
| --- | --- | --- |
| Forward, σ⁻ | every line of one EOM | the control arm, entering the near end |
| Backward, σ⁺ | a fraction R ≤ 0.5 of each forward line, shifted by f_A | the probe arm, entering the far end |
| Third leg | a second drive of the EOM, with its backward copy \|f_A\| away | a further σ⁻ tone in the control arm, like the dark-state pump |
| Fourth leg | backward only, as the copy of a further forward line | forward with the control, or backward in the probe arm |

The fourth leg needs σ⁺ light. In the back-reflection optics it travels backward with the probe. The two then form a Raman pair with nearly equal wave vectors, which hardly couples to the motion. Whether the blue sideband still cancels is therefore open. In the split optics a polarizing beam splitter can combine the leg with the control in orthogonal linear polarizations. The quarter-wave plate after it makes them σ⁺ and σ⁻. Through F′ = 2 a σ⁺ tone also drives |2,+1⟩ → |2′,+2⟩. It reaches only the small part of the dark state in |2,+1⟩. With both legs the scheme is a quadrupod with three dark resonances. Two of them could cancel the blue sideband at two trap frequencies of the cloud.

**Numerical protocol.** From the model of Part IV, each scheme of the next table is optimized in each optics with its own tones and settings.

| Scheme | Back-reflection optics | Split optics |
| --- | --- | --- |
| Tripod through F′ = 2 | third tone σ⁻ forward, from a second drive of the EOM, with its backward copy | third tone σ⁻ forward, a further tone in the control arm |
| Tripod through F′ = 1 | the same, with the scheme tuned near F′ = 1 | the same, with the scheme tuned near F′ = 1 |
| Quadrupod with a backward fourth leg | the third tone and a σ⁺ tone with the probe, the backward copy of a further forward line | the third tone and a σ⁺ tone in the probe arm |
| Quadrupod with a forward fourth leg | not possible, since the forward tones share one polarization | the third tone and a σ⁺ tone combined with the control on a polarizing beam splitter |

Each scheme is searched in each optics for one atom on the axis and then for the cloud. The added legs form near-resonant Raman pairs with the clock states, so the model treats them coherently. Each search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the loss of atoms and the scattering from |1,−1⟩. Last come the populations of the added sublevels and the tolerance to the field. With the added tones off, each search must return the optimum of its optics. That is the optimum of Part IV for the back-reflection optics and that of [Optics on the fiber axis](../OPTICS.md) for the split optics. Reduced to four levels in the Lamb–Dicke limit, the tripod must reproduce the vanishing absorption on the blue sideband of [1].

**Experimental decision.** Whether a second dark resonance lowers ⟨n⟩ enough to justify its tone, and in which optics. In the back-reflection optics the tripod through F′ = 1 needs only the second tone on the EOM of [chapter 13](../../chapters/13_second_drive/README.md). The scheme is then tuned near F′ = 1. A forward fourth leg needs the split optics. The test is ⟨n⟩ from the sideband asymmetry against the frequency of the added tone. Its minimum should fall where the dark zero meets the blue sideband.

## References

1. J. Evers and C. H. Keitel, Europhys. Lett. **68**, 370 (2004).
2. M. Qiao, Y. Wang, Z. Cai, B. Du, P. Wang, C. Luan, W. Chen, H.-R. Noh, and K. Kim, Phys. Rev. Lett. **126**, 023604 (2021).
