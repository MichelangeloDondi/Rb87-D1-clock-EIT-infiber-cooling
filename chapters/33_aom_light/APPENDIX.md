# Appendix 33. The drives, their noise and the parts

<!-- begin nav -->
[← 32. Light with free tones](../32_free_tones/README.md) · [33. Light from acousto-optic modulators alone](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [34. Two and three cooling channels →](../34_cooling_channels/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The choice of the reference](#a-the-choice-of-the-reference) · [B. The drives](#b-the-drives) · [C. The noise of the drives](#c-the-noise-of-the-drives) · [D. The parts](#d-the-parts) · [E. The search for both isotopes](#e-the-search-for-both-isotopes) · [References](#references)
<!-- end contents -->

## A. The choice of the reference

The laser is locked to a line of the vapor, or beside it with one more AOM in front of the cell. Three demands select the plan.

- The reference has a signal of at least <!--v:least-->20<!--/v--> percent of the strongest one.
- Each arm is the laser itself or its light after up to five passes of gigahertz AOMs at 1.4 to 1.7 GHz, around the published 1.5 GHz.
- A common AOM at 80, 110 or 200 MHz makes each tone in one or two passes. It serves every initial temperature and every extinction ratio down to 20 dB of [chapter 32](../32_free_tones/README.md), and for ⁸⁷Rb both pairs.

The absorption follows from the populations of all sublevels of both isotopes, with the pumping among them (`core/vapor.py`). A pump beam at the saturation intensity and a weak beam of the crossed polarization run against each other through a cell at 295 K. The closed lines need a pump of this intensity or more and crossed polarizations ([validation](VALIDATION.md#b-the-spectrum-of-the-vapor)).

![The height of the signal of every line and crossover resonance, and the number of modulators of the best plan with the laser at each of them](images/figA1_ranking.png)

*__Fig. A33.1. The references__ for the cooling light of (a) ⁸⁵Rb and (b) both pairs of ⁸⁷Rb. A bar gives the height of the signal of the line from F to F′, or of the crossover resonance of two lines, relative to the strongest one. The numbers at the right are the AOMs of the best plan, with a star for a plan with an AOM in front of the cell. The dotted line is the demand on the signal, and the full bar is the choice.*

For ⁸⁵Rb <!--v:found_85-->34<!--/v--> plans fulfill the demands and for both pairs of ⁸⁷Rb <!--v:found_87-->34<!--/v-->. In each case a single one takes the fewest AOMs, with the laser at the closed transition of the upper ground level (Fig. A33.1). It leaves the strong control on the arm without a gigahertz AOM. The strongest crossover resonances lie between the lines of the same level. A laser there needs one more AOM.

Halfway between the two ground levels the vapor has no line. A crossover resonance of both would need atoms with a Doppler shift of half the ground splitting, which a cell at room temperature does not hold. A laser halfway with one arm locked, as in Raman beams for atom interferometry [1], reaches the same tones with both arms behind gigahertz AOMs.

## B. The drives

The frequencies of the four tones are those of the clouds of [chapter 32](../32_free_tones/README.md) in pure light and a steady field, with the light shifts of the lattice.

*__Table 33.1. The drives on the D2 line (MHz),__ each with its sign and the number of passes. The arms count from the laser and the tones from their arm.*

<!-- begin tones_D2 -->
| Pair | lock | lower arm | upper arm | control | repumper | probe | pump |
|---|---|---|---|---|---|---|---|
| ⁸⁵Rb, stretched pair | ⁸⁵Rb, F = 3 → F′ = 4 | laser | +2 × 1506.0 | −85.4 | −2 × 83.6 | −106.4 | −190.3 |
| ⁸⁷Rb, clock pair | ⁸⁷Rb, F = 2 → F′ = 3 | laser | +4 × 1562.0 | −183.5 | −2 × 202.2 | +2 × 201.6 | +2 × 79.0 |
| ⁸⁷Rb, stretched pair | ⁸⁷Rb, F = 2 → F′ = 3 | laser | +4 × 1543.0 | −227.1 | −2 × 204.2 | +2 × 196.1 | +2 × 84.1 |
<!-- end tones_D2 -->

*__Table 33.2. The drives on the D1 line (MHz),__ with a laser at 795 nm in the place of that at 780 nm.*

<!-- begin tones_D1 -->
| Pair | lock | lower arm | upper arm | control | repumper | probe | pump |
|---|---|---|---|---|---|---|---|
| ⁸⁵Rb, stretched pair | ⁸⁵Rb, F = 2 → F′ = 3 | −2 × 1532.0 | laser | +82.0 | −2 × 198.1 | +2 × 73.4 | −334.1 |
| ⁸⁷Rb, clock pair | ⁸⁵Rb, F = 2 → F′ = 2 and 3 | −3 × 1493.3 | +2 × 1400.0 | +2 × 322.9 | −173.6 | +2 × 100.5 | −2 × 333.4 |
| ⁸⁷Rb, stretched pair | ⁸⁵Rb, F = 2 → F′ = 2 and 3 | −3 × 1525.3 | +2 × 1420.0 | +2 × 373.2 | −219.6 | +2 × 118.1 | −2 × 365.9 |
<!-- end tones_D1 -->

On the D1 line the excited levels F′ = 1 and F′ = 2 of ⁸⁷Rb lie 817 MHz apart. Its pairs use F′ = 2 and their pumps F′ = 1, so that the tones of one arm lie far apart. Some of them need double passes near 350 MHz, and gigahertz AOMs then stand in both arms.

## C. The noise of the drives

Let θ be the ratio of the Rabi frequencies of the probe and the control and δ_B the light shift between the dark and the bright state. A phase φ(t) between the two tones takes the atom out of the dark state with the amplitude θ dφ/dt. The noise at the frequency of the bright state is resonant, so that the atom scatters

```math
R = \theta^2 \delta_\mathrm{B}^2 S_\varphi(\delta_\mathrm{B}/2\pi) \qquad (\text{A}33.1)
```

photons per second, with the two-sided density S_φ of the phase, whose value in rad²/Hz is that of the single-sideband noise. For the clock pair of ⁸⁷Rb θ is <!--v:theta-->0.081<!--/v--> and δ_B/2π is <!--v:bright-->0.33<!--/v--> MHz.

The arms and the tones travel through separate fibers. Their relative phase drifts with the temperature and with vibrations. A phase that changes at 1 rad/ms shifts the two-photon detuning by 0.16 kHz, against a width of the narrow resonance of tens of kilohertz. The power of each tone drifts on its own as well. [Chapter 32](../32_free_tones/README.md#the-power-of-each-tone) gives the tolerance.

## D. The parts

*__Table 33.3. What the cooling light takes__ beside the laser at 780 nm and its lock, for the design to build now ([chapter 13](../13_second_drive/README.md)) and for the two ways of this chapter.*

| Part | One beam with an EOM | Gigahertz AOMs in one arm | An EOM in one arm |
|---|---|---|---|
| electro-optic modulator | 1 | none | 1 |
| microwave sources | 2 near 6.8 GHz | none | 1 at the ground splitting |
| gigahertz AOMs in a double pass | none | 1 for ⁸⁵Rb, 2 for ⁸⁷Rb | none |
| common AOMs | 1 in a double pass | 4 in one or two passes | 4 in one or two passes |
| radio sources | 1 | 5 | 4 |
| fiber couplers | none | 2 | 2 |
| light returned through the fiber | half of the forward power | none | none |

Common drives reach the upper arm as well, in many passes. ⁸⁵Rb then needs eight passes at 380 MHz and ⁸⁷Rb eighteen at 350 MHz. Such a setup needs polarization optics and mirrors that send the beam back into the crystal, once for each pass.

A diode laser that is injection-locked to one sideband of an EOM gives milliwatts at the frequency of an arm, with a relative linewidth below 1 Hz and a distance up to 15 GHz [2]. It helps where a beam needs more power than the cooling tones do.

## E. The search for both isotopes

The clouds of [Fig. 33.6](README.md#both-isotopes-from-the-same-vapor) come from one search for every pair of both isotopes. It begins with the settings that chapters 32 and 34 found for either isotope and with 192 random ones. From the best five it adapts the covariance of its steps ([Appendix 32A](../32_free_tones/APPENDIX.md#a-the-estimate)) and ends with a descent along the gradient. The settings of each condition then serve as starts for the others, until none of them falls by more than 3 percent. At 10 dB the settings for 20 dB were followed as well, through 17, 14 and 12 dB. For the stretched pair of ⁸⁵Rb on the D1 line this way leads to a second family of settings, where ⟨n⟩ is lower. The field stays within 50 G, and the control of the D2 line below the next hyperfine level.

*__Table 33.4. The settings for one atom in a site__ in pure light and a steady field, from 200/30 µK. The reduced Rabi frequency is that of a transition with a Clebsch–Gordan coefficient of one.*

<!-- begin settings -->
| Setting | ⁸⁷Rb, D2, stretched | ⁸⁵Rb, D2, stretched | ⁸⁷Rb, D1, stretched | ⁸⁷Rb, D1, clock | ⁸⁵Rb, D1, stretched | ⁸⁵Rb, D1, end |
|---|---|---|---|---|---|---|
| magnetic field B (G) | −31.1 | −24.0 | 50.0 | 34.5 | 48.9 | −50.0 |
| detuning of the pair Δ/2π (MHz) | 48 | 33 | 71 | 78 | 46 | 80 |
| probe ratio Ω_p/Ω_c | 0.063 | 0.086 | 0.071 | 0.070 | 0.102 | 0.061 |
| offset of the narrow resonance ε/2π (kHz) | +38 | −185 | +9 | +70 | +18 | +51 |
| two-photon detuning δ_eff/2π (kHz) | +21 | −196 | −12 | +49 | −9 | +37 |
| detuning of the pump (MHz) | −59 | −22 | −10 | −4 | −12 | −12 |
| its reduced Rabi frequency (MHz) | 0.2 | 0.1 | 1.9 | 1.7 | 1.7 | 2.7 |
| detuning of the repumper (MHz) | −16 | −20 | −8 | +28 | −10 | −37 |
| its reduced Rabi frequency  (MHz) | 4.5 | 3.0 | 1.3 | 2.4 | 1.1 | 0.9 |
| detuning of the shifting tone (MHz) | off | off | −1001 | −582 | −1542 | −488 |
| its reduced Rabi frequency   (MHz) | off | off | 37 | 41 | 46 | 4 |
<!-- end settings -->

On the D2 line the shifting tone ends without power, and four tones are the best light. For the stretched pair of ⁸⁵Rb on the D1 line its detuning hardly matters. At 600 MHz from the transition, within reach of common AOMs, the estimate is the same within 1 percent.

## References

1. R. B. Li, Z. W. Yao, K. Wang, S. B. Lu, L. Cao, J. Wang, and M. S. Zhan, Phys. Rev. A **94**, 033613 (2016).
2. N. Agnew, D. Lowit, and A. S. Arnold, EPJ Quantum Technol. **13**, 72 (2026).
