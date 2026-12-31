# Appendix 41. The control system and the simulated laboratories

<!-- begin nav -->
[← 40. Applications of the cooled cloud](../40_uses/README.md) · [41. Experimental sequences](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [42. Noise and its mitigation →](../42_noise/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Requirements for the control system](#a-requirements-for-the-control-system) · [B. Settling of the field](#b-settling-of-the-field) · [C. The simulated laboratories](#c-the-simulated-laboratories) · [D. The polarization of the pulses](#d-the-polarization-of-the-pulses) · [E. The Raman light of one modulated laser](#e-the-raman-light-of-one-modulated-laser)
<!-- end contents -->

## A. Requirements for the control system

A sequence uses at most <!--v:outputs-->17<!--/v--> outputs. A field programmable gate array with direct digital synthesizers provides all of them. Its demands follow from the phases of Fig. 41.1.

*__Table 41.1. Requirements of the outputs.__ The first column groups outputs of one kind.*

| Outputs | Kind | Needs |
|---|---|---|
| light of the trap and the molasses, cooling light, both lights of the counts, counter | switch | edges within 1 µs |
| two lattice beams | synthesizers near 110 MHz | a common clock, a difference up to 1.9 MHz that changes by 190 kHz per millisecond without a jump of the phase |
| coils | current | settles to 0.1 percent of the field within the transport, to 2 × 10⁻⁴ for the stretched pair |
| two drives of the EOM, AOM of the returned light | synthesizers near 7.1, 6.6 and 0.13 GHz for the clock pair | constant frequencies on the common clock, a ramp of the first drive within 20 µs |
| Raman beams | amplitude and frequency | the Blackman shape in steps of 1 µs, a new frequency within 2 µs with a continuous phase |

One run with the train has <!--v:events-->219<!--/v--> events, most of them in its <!--v:train_ms-->1.8<!--/v--> ms of pulses. A step of the program of [chapter 38](../38_changing_light/README.md) changes four powers and four frequencies. Eight steps in 10 ms are enough for it ([validation of chapter 38](../38_changing_light/VALIDATION.md#b-the-number-of-intervals)).

## B. Settling of the field

The coordinates of the light stay fixed, and the error of the field is B exp(−(t + t_w)/τ_B) at the time t of the cooling, with B the field of the pair and t_w the wait. In each of eight intervals the error has its mean,

```math
\delta B_{12} = B e^{-t_w/\tau_B} \frac{\tau_B}{t_2 - t_1}\left(e^{-t_1/\tau_B} - e^{-t_2/\tau_B}\right), \qquad (\text{A}41.1)
```

in the estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate). A real field also has slower parts, from currents in the chamber. Each part adds its own wait.

## C. The simulated laboratories

Each laboratory starts with an error in every parameter of its light, drawn from normal distributions with the widths of Table 41.2. It scans the power of the laser and the first drive of the EOM, twice each, over five values around its present setting. The steps are 10 percent and 12 kHz, then half as large. A parabola through ln⟨n⟩ gives the new setting. If it has no minimum within the scan, the lowest of the five points gives it. The two parameters move the two resonances that determine the cooling ([chapter 24](../24_tolerances/README.md#resonance-positions)).

*__Table 41.2. The errors at the start,__ as rms values.*

| Laser frequency | Laser power | First drive | Second drive | Field |
|---|---|---|---|---|
| 2 MHz | 10 percent | 15 kHz, 20 percent of its power | 4 MHz, 40 percent of its power | 5 mG |

At each value the laboratory counts the atoms of its runs. The train counts 94 percent of the atoms above the ground level and 0.6 percent of the others ([chapter 35](../35_repeated_pulses/README.md)). The counts are binomial, with 10⁴ atoms in a run. This number is assumed. With fewer atoms the runs grow in proportion.

## D. The polarization of the pulses

Let a± and b± be the amplitudes of the σ± components of the two beams, each normalized to one, and P_a and P_b their powers. Far below the D2 line the vector part of the polarizability joins the two hyperfine levels. The same part shifts |1,−1⟩ and |2,−1⟩ in opposite directions. For light along the field with one line in each beam the Rabi frequency and the light shift of the transition are

```math
\Omega = \Omega_0 \left| a_+ b_+^* - a_- b_-^* \right|, \qquad \frac{|\delta_R|}{\Omega_0} = \frac{|P_a S_a + P_b S_b|}{\sqrt{3 P_a P_b}}, \qquad S_a = |a_+|^2 - |a_-|^2, \qquad (\text{A}41.2)
```

with S_b defined in the same way. The sum over every excited sublevel of both D lines agrees with Eq. (A41.2) within <!--v:formula_gap-->0.03<!--/v--> Ω₀. This remainder is the difference of the scalar shifts of the two hyperfine levels. The other lines of the EOM add to the shift and leave Ω unchanged, so that two equal circular beams shift the transition by <!--v:far_shift_circular-->1.9<!--/v--> Ω₀ in Fig. 41.5b.

## E. The Raman light of one modulated laser

The forward beam holds the lines k of the modulator with the amplitudes J_k(β) at the frequencies ν₀ + kf. The returned beam holds them with √R J_k(β) e^{ikθ} at ν₀ + kf + f_A, where θ is the phase of its modulation at the atoms. With f = ν_hfs − f_A the line k + 1 of the returned beam lies the ground splitting above the line k of the forward one. Every pair of this kind drives |1,−1⟩ → |2,−1⟩.

Far below the excited levels all pairs have nearly the same detuning, and the two-photon Rabi frequency is that of two lasers of the same powers times

```math
\sum_k J_k(\beta) J_{k+1}(\beta) e^{i(k+1)\theta} = e^{i(\theta + \pi)/2} J_1\left( 2 \beta \sin\frac{\theta}{2} \right), \qquad (\text{A}41.3)
```

from the addition theorem of the Bessel functions. The largest value of J₁ is 0.58, which an index β of 0.92 reaches at θ = π. The phase θ = 4πfL/c grows with the distance L between the atoms and the mirror. The pulse therefore repeats when L changes by c/2f.

The lines of both beams shift |1,−1⟩ and |2,−1⟩ by different amounts, since the detunings of the two sublevels differ by the ground splitting. The shift of the transition grows with the power like the Rabi frequency. Their ratio depends on the distance from the line and on R, and `core/one_laser.py` sums it over every line and every excited sublevel of both D lines.
