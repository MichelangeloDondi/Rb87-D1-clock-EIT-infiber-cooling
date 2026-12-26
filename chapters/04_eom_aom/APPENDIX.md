# Appendix 4. Modulators and tones

<!-- begin nav -->
[← 3. D1 manifold](../03_d1_manifold/README.md) · [4. Single-laser tone generation](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [5. Zeeman and Stark shifts →](../05_stark_zeeman/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Phase-modulator sidebands](#a-phase-modulator-sidebands) · [B. Acousto-optic modulator and back-reflection](#b-acousto-optic-modulator-and-back-reflection) · [C. Apparatus settings](#c-apparatus-settings) · [D. Optimum search](#d-optimum-search)
<!-- end contents -->

## A. Phase-modulator sidebands

An electro-optic phase modulator driven at the frequency $`f_\mathrm{EOM}`$ imprints the phase $`-\beta\sin(2\pi f_\mathrm{EOM}t)`$ on a field of frequency $`\nu_L`$. The modulation index $`\beta`$ is proportional to the amplitude of the radio-frequency drive. By the Jacobi–Anger expansion,

```math
E(t) = E_0 e^{-i[2\pi\nu_L t + \beta\sin(2\pi f_\mathrm{EOM}t)]} = E_0 \sum_{n=-\infty}^{\infty} J_n(\beta) e^{-i2\pi(\nu_L + n f_\mathrm{EOM})t}, \qquad (A1)
```

the output is a comb of sidebands at $`\nu_L + n f_\mathrm{EOM}`$ with the amplitudes $`J_n(\beta)`$. These amplitudes are the Bessel functions of the first kind, which satisfy $`J_{-n} = (-1)^n J_n`$. Three properties determine the use of the sidebands:

1. The modulator conserves the power, $`\sum_n J_n^2(\beta) = 1`$. The sidebands therefore draw their power from the carrier, whose fraction $`J_0^2(\beta)`$ vanishes at $`\beta = 2.405`$.
2. A phase modulator produces the lower and the upper sideband of each order with the same power. For a small index the amplitudes are

   ```math
   J_0 \simeq 1 - \beta^2/4, \qquad J_{\pm 1} \simeq \pm\beta/2, \qquad J_{\pm 2} \simeq \beta^2/8.
   ```

   The second-order sidebands then carry the fraction $`\beta^4/64`$ of the carrier power.
3. The ratio $`J_1(\beta)/J_0(\beta)`$ increases monotonically from 0 to infinity as $`\beta`$ increases from 0 to 2.405. Any ratio of the first sideband to the carrier then corresponds to one index.

This chapter retains the carrier and the upper first-order sideband, $`n = 0`$ and $`n = +1`$. The lower first-order and the second-order sidebands drive every transition far from resonance. At a large modulation index they carry as much power as the retained sidebands. The omitted sidebands carry 2.7 percent of the power at the index of chapter 7. They change ⟨n⟩ after 10 ms there by less than a tenth of a percent ([Design choices](../../docs/DESIGN.md#sidebands-of-the-electro-optic-modulator)). At the larger indices of chapters 10 and 8 they carry about 7 and 24 percent. [A planned chapter](../../docs/planned/39_modulator_sidebands.md) adds them as tones. The [validation](VALIDATION.md) evaluates their effect at the optimum.

## B. Acousto-optic modulator and back-reflection

The forward beam propagates along $`+z`$ with σ⁻ polarization. After leaving the fiber, it passes an acousto-optic modulator (AOM) twice. Its frequency is then shifted by $`f_A`$. For a double pass in diffraction order $`m`$, the modulator is driven at $`|f_A|/2|m|`$. The sign of $`f_A`$ is set by the choice of the diffraction order. A quarter-wave plate before the retro-reflecting mirror makes the returning beam σ⁺ polarized with respect to the fiber axis. The fraction $`R`$ of the forward power that returns to the atoms is set by the diffraction efficiency of the double pass and by the coupling into the fiber. It is a setting, limited to $`0 < R \le 0.5`$.

The forward beam carries the control and the F = 1 repumper as σ⁻ light along +z, and the backward beam the F = 2 repumper and the probe as σ⁺ light along −z. Their frequencies and powers are

```math
\begin{aligned}
\nu_c &= \nu_L, & P_c &= J_0^2 P, & \qquad \nu_{\mathrm{rep},1} &= \nu_L + f_\mathrm{EOM}, & P_{\mathrm{rep},1} &= J_1^2 P, \\
\nu_{\mathrm{rep},2} &= \nu_L + f_A, & P_{\mathrm{rep},2} &= R J_0^2 P, & \qquad \nu_p &= \nu_L + f_A + f_\mathrm{EOM}, & P_p &= R J_1^2 P,
\end{aligned}
```

where $`P`$ is the forward power at the atoms.

## C. Apparatus settings

The probe and the control are placed as in chapter 3. Three settings place them: the detuning $`\Delta`$ of the control, the two-photon detuning between the light-shifted clock states and their Rabi frequencies. The difference of their frequencies fixes the modulation frequency,

```math
f_\mathrm{EOM} = \nu_\mathrm{probe} - \nu_\mathrm{control} - f_A, \qquad (C1)
```

which must lie within the range of the modulator, 10 GHz. The ratio of their reduced Rabi frequencies fixes the modulation index through

```math
\frac{\Omega_{0,p}}{\Omega_{0,c}} = \sqrt{R} \frac{J_1(\beta)}{J_0(\beta)}, \qquad (C2)
```

and the control fixes the forward power through its carrier. Given $`f_A`$ and $`R`$, the two repumpers are therefore determined:

```math
\begin{aligned}
\nu_{\mathrm{rep},1} &= \nu_\mathrm{probe} - f_A, & \qquad \Omega_{0,1} &= \Omega_{0,p}/\sqrt{R}, \\
\nu_{\mathrm{rep},2} &= \nu_\mathrm{control} + f_A, & \qquad \Omega_{0,2} &= \sqrt{R} \Omega_{0,c}.
\end{aligned}
```

The power of the F = 1 repumper is that of the probe divided by $`R`$, and the power of the F = 2 repumper is $`R`$ times that of the control.

The back-reflection trades the power of one against that of the other. The power of the F = 1 repumper falls as $`1/R`$, and that of the F = 2 repumper grows as $`R`$. The eight independent settings of chapter 3 reduce to six. Four of them are $`\Delta`$, the two Rabi frequencies and the two-photon detuning. The other two are $`f_A`$ and $`R`$.

The two repumpers cannot both lie on their best transitions. Tuning the F = 2 repumper to $`|2,-1\rangle \to |1',0\rangle`$ requires

```math
f_A \simeq -(\Delta + \Delta_\mathrm{hfs}'), \qquad (C3)
```

where $`\Delta_\mathrm{hfs}' = 816.66`$ MHz is the excited hyperfine interval. The F = 1 repumper then lies above $`|1,+1\rangle \to |1',0\rangle`$ by about

```math
\Delta + \Delta_\mathrm{hfs}' - f_A \simeq 2(\Delta + \Delta_\mathrm{hfs}'), \qquad (C4)
```

This is about 1.8 GHz for $`\Delta/2\pi = 100`$ MHz, and therefore about 1 GHz above the transitions from F = 1 to F′ = 2. The optimum puts the F = 2 repumper near its transition and accepts the F = 1 repumper there ([model](README.md#modulator-sidebands-as-tones)).

## D. Optimum search

The six settings are optimized by the parallel pattern search (Appendix E of chapter 3) within $`0 < R \le 0.5`$ and $`0 < f_\mathrm{EOM} \le 10`$ GHz. Three of the coordinates are log₁₀Δ, log₁₀(Ω_p/Ω_c) and ε. The other three are δ_eff, $`f_A`$ and log₁₀R. The search for the initial temperature of 200/30 µK begins at the optimum of chapter 3. The shift $`f_A`$ places the F = 2 repumper where chapter 3 placed it. The back-reflection $`R`$ gives it the Rabi frequency chapter 3 found, limited to $`R \le 0.5`$. The searches for the initial temperatures of 100/15 and 400/60 µK begin at the optimum for 200/30 µK, with steps four times smaller.

Each search runs for at most 60 iterations. Where ⟨n⟩ after 10 ms falls slowly along one coordinate, the search reaches that limit before its steps fall below their tolerances. This is the case along δ_eff in this chapter. The search is then continued from its last point (`python run.py resume`) with steps four times smaller. A move that repeats the previous one along the same coordinate and in the same direction doubles the step of that coordinate, up to eight times its initial value.

⟨n⟩ after 10 ms has two minima in these coordinates. In the first one the back-reflection is small, the modulation index large and the F = 1 repumper strong. In the second one the back-reflection is at its bound R = 0.5 and the modulation index small, with a weak F = 1 repumper and a strong F = 2 repumper.

At the first minimum the probe takes its power from the upper sideband of a strong forward beam. The searches begun at the optimum of chapter 3 stay at the first minimum. The search for the initial temperature of 100/15 µK crossed into the second after 180 iterations. The search for every initial temperature is therefore repeated from the second minimum (`python run.py restart`). That for 200/30 µK starts from the coordinates the search for 100/15 µK reached. Those for 100/15 and 400/60 µK start from the resulting optimum for 200/30 µK. Each initial temperature keeps the better of its two optima, and the stored optimum records the other.
