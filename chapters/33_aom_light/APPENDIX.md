# Appendix 33. The drives, their noise and the parts

<!-- begin nav -->
[← 32. Light with free tones](../32_free_tones/README.md) · [33. Light from acousto-optic modulators alone](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [34. Two and three cooling channels →](../34_cooling_channels/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The drives](#a-the-drives) · [B. The noise of the drives](#b-the-noise-of-the-drives) · [C. The parts](#c-the-parts) · [References](#references)
<!-- end contents -->

## A. The drives

The frequencies of the four tones are those of the clouds of [chapter 32](../32_free_tones/README.md) in pure light and a steady field, with the light shifts of the lattice.

*__Table 33.1. The drives on the D2 line (MHz).__ The arms are given as the number of passes times the drive of the gigahertz AOM. The lock is the line, or the crossover resonance of two, at which one arm stands. The sign of a tone is that of the order.*

<!-- begin tones_D2 -->
| Pair | arms | lock | control | repumper | probe | pump |
|---|---|---|---|---|---|---|
| ⁸⁵Rb, stretched pair | ±1483.4 | F = 3 → F′ = 4 | −81.4 | −165.9 | −60.0 | −168.7 |
| ⁸⁷Rb, clock pair | ±2 × 1698.8 | F = 2 → F′ = 2 | +83.1 | −137.7 | +122.5 | −122.5 |
| ⁸⁷Rb, stretched pair | ±2 × 1692.7 | F = 1 → F′ = 0 and 2 | +92.5 | −92.5 | +113.9 | −109.5 |
<!-- end tones_D2 -->

Of all lines and crossover resonances the lock takes the one that keeps the drives of the two tones of its arm nearest to 110 MHz. The other arm stands where the largest distance of its drives from 110 MHz is smallest and none falls below 60 MHz. Two places often serve alike, and the one nearer to the ground splitting from the locked arm is taken.

*__Table 33.2. The drives on the D1 line (MHz),__ with a laser at 795 nm in the place of that at 780 nm.*

<!-- begin tones_D1 -->
| Pair | arms | lock | control | repumper | probe | pump |
|---|---|---|---|---|---|---|
| ⁸⁵Rb, end pair | ±1564.9 | F = 3 → F′ = 2 | +110.4 | −61.6 | +65.4 | −65.4 |
| ⁸⁵Rb, stretched pair | ±1563.9 | F = 3 → F′ = 2 and 3 | +238.3 | −238.7 | +238.8 | −238.8 |
| ⁸⁷Rb, clock pair | ±2 × 1705.1 | none | +416.8 | −416.8 | +431.2 | −431.2 |
| ⁸⁷Rb, stretched pair | ±2 × 1726.4 | none | +485.6 | −485.6 | +485.9 | −485.9 |
<!-- end tones_D1 -->

On the D1 line the excited levels F′ = 1 and F′ = 2 of ⁸⁷Rb lie 817 MHz apart. Its pairs use F′ = 2 and their pumps F′ = 1, so that the two tones of an arm need drives above 400 MHz. A double pass between 200 and 250 MHz gives the same shift. No line then serves for the lock without one more AOM in its light.

## B. The noise of the drives

Let θ be the ratio of the Rabi frequencies of the probe and the control and δ_B the light shift between the dark and the bright state. A phase φ(t) between the two tones takes the atom out of the dark state with the amplitude θ dφ/dt. The noise at the frequency of the bright state is resonant, so that the atom scatters

```math
R = \theta^2 \delta_\mathrm{B}^2 S_\varphi(\delta_\mathrm{B}/2\pi) \qquad (\text{A}33.1)
```

photons per second, with the two-sided density S_φ of the phase, whose value in rad²/Hz is that of the single-sideband noise. For the clock pair of ⁸⁷Rb θ is <!--v:theta-->0.081<!--/v--> and δ_B/2π is <!--v:bright-->0.33<!--/v--> MHz.

The arms and the tones travel through separate fibers. Their relative phase drifts with the temperature and with vibrations. A phase that changes at 1 rad/ms shifts the two-photon detuning by 0.16 kHz, against a width of the narrow resonance of tens of kilohertz. The power of each tone drifts on its own as well. [Chapter 32](../32_free_tones/README.md#the-power-of-each-tone) gives the tolerance.

## C. The parts

*__Table 33.3. What the cooling light takes__ beside the laser at 780 nm and its lock, for the design to build now ([chapter 13](../13_second_drive/README.md)) and for the two ways of this chapter.*

| Part | One beam with an EOM | Two arms from an AOM | Two arms with an EOM in one |
|---|---|---|---|
| electro-optic modulator | 1 | none | 1 |
| microwave sources | 2 near 6.8 GHz | none | 1 at the ground splitting |
| gigahertz AOM | none | 1 in one pass for ⁸⁵Rb, 1 or 2 in two passes for ⁸⁷Rb | none |
| common AOMs | 1 in a double pass | 4 in one pass | 4 in one pass |
| radio sources | 1 | 5 | 4 |
| fiber couplers | none | 2 | 2 |
| light returned through the fiber | half of the forward power | none | none |

Common drives reach the arms as well, in many passes. ⁸⁵Rb then needs four passes at 380 MHz in each arm and ⁸⁷Rb twelve at 285 MHz. Such a setup needs polarization optics and mirrors that send the beam back into the crystal, once for each pass.

A diode laser that is injection-locked to one sideband of an EOM gives milliwatts at the frequency of an arm, with a relative linewidth below 1 Hz and a distance up to 15 GHz [1]. It helps where a beam needs more power than the cooling tones do.

## References

1. N. Agnew, D. Lowit, and A. S. Arnold, EPJ Quantum Technol. **13**, 72 (2026).
