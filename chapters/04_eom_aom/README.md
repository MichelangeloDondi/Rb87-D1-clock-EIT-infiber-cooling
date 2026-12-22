# 4. Single-laser tone generation

<!-- begin nav -->
[← 3. D1 manifold](../03_d1_manifold/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [5. Zeeman and Stark shifts →](../05_stark_zeeman/README.md)
<!-- end nav -->

One laser supplies the four tones of chapter 3. A fiber electro-optic modulator (EOM) adds a sideband at the frequency f_EOM to the forward beam. The beam returns through an acousto-optic modulator (AOM) passed twice, which shifts its frequency by f_A. The fraction R of its power reaches the atoms. The probe and the control then fix the two repumpers, and the eight settings of chapter 3 reduce to six. Re-optimizing moves the detuning Δ/2π of the control from <!--v:Delta_prev-->80.8<!--/v--> to <!--v:Delta-->28.5<!--/v--> MHz and takes R at its bound. With these settings, ⟨n⟩ after 10 ms is <!--v:factor-->20<!--/v--> times that of chapter 3 (Table 4.1).

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 1.680 to 3.3 × 10⁻² in 10 ms. After 10 ms 98 percent of the atoms are in the axial ground level. At the settings of the optimum of chapter 3, the refinement of this chapter alone raises ⟨n⟩ after 10 ms by a factor of 93. ⟨n⟩ after 10 ms goes from 1.7 × 10⁻³ to 1.5 × 10⁻¹, and re-optimizing the settings brings it to 3.3 × 10⁻² (Table 4.1).
<!-- end result -->

<!-- begin summary -->
| | optimum of chapter 3 | optimum of chapter 4 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 3 | 1.7 × 10⁻³ | — |
| ⟨n⟩ after 10 ms, model of chapter 4 | 1.5 × 10⁻¹ | 3.3 × 10⁻² |
| detuning of the control Δ/2π | 80.8 MHz | 28.5 MHz |
| two-photon detuning of the tones δ/2π | +58.4 kHz | +15.7 kHz |
| EOM: frequency f_EOM, index β | — | 7760 MHz, 0.550 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | — | −925 MHz, 462 MHz |
| back-reflection R | — | 0.50 |
| forward power at the atoms | — | 0.088 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +0.0 MHz, +10.0 MHz | +1770.2 MHz, −79.8 MHz |
<!-- end summary -->

*Table 4.1. The optima of chapters 3 and 4 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and initial temperatures](#optimum-tolerances-and-initial-temperatures) · [Fano profile](#fano-profile) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [Temperature dependence of the optimum](#temperature-dependence-of-the-optimum)
<!-- end contents -->

## Model and parameters

### Modulator sidebands as tones

In the apparatus, a single laser supplies the four tones of chapter 3. A fiber electro-optic modulator (EOM) adds a sideband at the frequency f_EOM to the forward beam. The beam then returns through the fiber after a double pass through an acousto-optic modulator (AOM), which shifts its frequency by f_A. A reflection returns the fraction R of its power to the atoms. The carrier and the upper sideband of the forward beam are the control and the F = 1 repumper ([Appendix A and B](APPENDIX.md)). Those of the backward beam are the F = 2 repumper and the probe. This ties the four tones together, and the eight independent settings of chapter 3 reduce to six. The model bounds the back-reflection by 0 < R ≤ 0.5. The modulation frequency and index follow from these settings ([Appendix C](APPENDIX.md#c-apparatus-settings)).

Given the probe and the control, the acousto-optic frequency shift fixes both repumpers. R fixes their powers ([Appendix C](APPENDIX.md#c-apparatus-settings)). The two repumpers cannot both lie on their transitions to F′ = 1 (Appendix C). The optimum puts the F = 2 repumper <!--v:rep2-->−79.8<!--/v--> MHz from |2,−1⟩ → |1′,0⟩. The F = 1 repumper then lies <!--v:rep1-->+1770.2<!--/v--> MHz from |1,+1⟩ → |1′,0⟩, about 1 GHz above the transitions from F = 1 to F′ = 2. The weak repumpers of chapter 3 are therefore out of reach, each on its transition. Atoms that leave the clock pair return to it more slowly.

The optimum takes R at its estimated bound ([Appendix C](APPENDIX.md#c-apparatus-settings)). There the F = 1 repumper is weakest, with Ω₀/2π = <!--v:rabi_rep1-->3.4<!--/v--> MHz. The forward power at the atoms is <!--v:forward-->0.088<!--/v--> µW. At the modulation index of the optimum the lower first-order sideband carries <!--v:lower-->7.0<!--/v--> percent of the forward power, as much as the upper one. Each second-order sideband carries <!--v:second-->0.14<!--/v--> percent. This chapter omits them. Adding them as further tones changes ⟨n⟩ after 10 ms by <!--v:sidebands_change-->+0.02<!--/v--> percent ([validation](VALIDATION.md#model-approximations)).

### The second Λ system

The probe and the control also drive a second Λ system. It is the clock system translated by one unit of m: |1,0⟩–|2′,+1⟩–|2,+2⟩. Like chapter 5, this chapter treats it incoherently ([validation](VALIDATION.md#model-approximations)).

### Level scheme and transitions

![The D1 manifold with the four tones of one laser at the optimum](images/fig1_scheme.png)

*__Fig. 4.1. The D1 manifold with the four tones of one laser at the optimum.__ The optimum of [Table 4.3](#optimum). (a) Each tone has its own color, the same in every chapter. The line style distinguishes the forward beam (solid) from the backward beam (dashed). The breaks of the frequency axis are visual cuts labeled with the intervals they remove. The settings of the EOM and the AOM stand above the scheme. The gray figures centered above the sublevels are their populations after 10 ms at the optimum. An excited sublevel outside the coherent Λ system holds the population that the adiabatically eliminated couplings drive into it. Each tone also drives the other ground hyperfine level, several GHz from resonance. The model includes these couplings, which the legend names and the scheme does not draw. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. Without field and trap light in this chapter, the sublevels lie on these levels. The enlargement shows the virtual levels of the tones with the arrows that reach them. The arrows are drawn with the slope they have in (a) and are therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table under (a). A label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the F = 1 repumper, now tied to the probe by the EOM and the AOM of one laser.<!--/v-->*

<!-- begin transitions -->
The visual cuts of Fig. 4.1 remove the D1 frequency and the ground hyperfine splitting. Their literature values carry their uncertainties in the last digits.

| interval | value | measured by |
|---|---|---|
| D1 frequency | 377.107 463 380(11) THz | Barwood et al. [2] |
| D1 wavelength in vacuum | 794.978 851 156(23) nm | from the frequency |
| ground hyperfine splitting | 6.834 682 610 904 290(90) GHz | Bize et al. [3] |

Tables 4 and 5 of Steck [1] give both values from these measurements.

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025).
2. G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991).
3. S. Bize et al., Europhys. Lett. **45**, 558 (1999).
<!-- end transitions -->

<!-- begin far_note -->
The rows without a letter in the table under the scheme are the couplings of the tones to the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. These are 24 of the 48 couplings that the model includes. The scheme does not draw them, since they lie far beyond its range. They shift the clock states and excite the dark state. [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) gives what they cost at the optimum.
<!-- end far_note -->

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| optical setup | one laser, a fiber electro-optic modulator up to 10 GHz, an acousto-optic modulator passed twice by the backward beam, and a quarter-wave plate before the retro-reflecting mirror | the frequencies, powers and polarizations of the four tones |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic frequency shift f_A of either sign, back-reflection R ≤ 0.5 | optimized with the detuning and the forward power |
<!-- end parameters -->

*Table 4.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and initial temperatures

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 28.5 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +15.7 kHz, +6.8 kHz |
| control: Ω_c/2π | 6.02 MHz |
| probe: Ω_p/2π | 0.702 MHz |
| probe ratio Ω_p/Ω_c | 0.117 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.06 |
| magnetic field along the fiber axis B | none |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −925 MHz, 462 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7760 MHz, 0.550 |
| forward power at the atoms | 0.088 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1770 MHz, −80 MHz |
| ⟨n⟩ after 10 ms | 3.3 × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 2.2 × 10⁻² |
| stationary ⟨n⟩ | 3.1 × 10⁻² |
<!-- end optimum -->

*Table 4.3. The optimum for the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

The optimum takes the largest back-reflection, R = <!--v:R-->0.5<!--/v-->. It also takes a small modulation index, β = <!--v:beta-->0.550<!--/v-->. There the F = 1 repumper is as weak as the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) allow, since they tie it to the probe. A fraction <!--v:inside-->0.96<!--/v--> of the atoms remain in the clock pair after 10 ms. The backward beam is shifted by f_A = <!--v:aom-->−925<!--/v--> MHz, and the EOM runs at f_EOM = <!--v:eom-->7760<!--/v--> MHz.

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 4.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband is held. So are δ_eff, f_A and R. The powers then follow the detuning. White lines are contours.*

The optimum lies at Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.117<!--/v-->, against Δ/2π = <!--v:Delta_prev-->80.8<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio_prev-->0.0527<!--/v--> in chapter 3.

### Parameter tolerances and comparison with chapter 3

The optimum of chapter 3 gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->1.5 × 10⁻¹<!--/v--> in the model of this chapter, realized with one laser (Fig. 4.3a). In the model of chapter 3 the value is <!--v:n10_prev-->1.7 × 10⁻³<!--/v-->. In this realization the frequency shift f_A puts the F = 2 repumper where chapter 3 has it. R gives it the Rabi frequency of chapter 3 within R ≤ 0.5 ([Appendix D](APPENDIX.md#d-optimum-search)). Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain-->4.8<!--/v-->, to <!--v:n10-->3.3 × 10⁻²<!--/v-->. The result is <!--v:factor-->20<!--/v--> times the value of chapter 3.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.4<!--/v--> percent (Fig. 4.3b). In chapter 3 the rise is <!--v:power_tol_prev-->8.7<!--/v--> percent. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->2<!--/v--> percent (Fig. 4.3c). Along this scan the other coordinates of the search are held, ε among them. The optical powers therefore change with δ_eff. It is not a scan at fixed laboratory powers ([Limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 4.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum, and at the optimum of chapter 3. The latter is shown in its own model, and in the model of this chapter when realized with one laser. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. (b) Against a common change of the powers of the control and the probe. (c) Against the two-photon detuning between the light-shifted clock states.*

### Cooling from 100/15, 200/30 and 400/60 µK

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 4.4. Cooling from 100/15, 200/30 and 400/60 µK.__ (a) ⟨n⟩ against time from each initial temperature, at its own optimum. (b) The populations P_n of the axial levels from 200/30 µK at its optimum, at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms. (c) The populations of the ground sublevels from 200/30 µK to 1 s (gray line at 10 ms) and in the stationary state (dots). The sublevels of F = 1 are solid. Those of F = 2 are dashed for odd m_F and dotted for even m_F.*

Fig. 4.4(c) follows the populations of the ground sublevels to 1 s. In the first tens of microseconds the populations oscillate while the dark state forms. Their frequency is that of the narrow dressed state, which the cooling condition places at δ₊ = ω_z ([Sect. T.11](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit)). From <!--v:settle-->5.1<!--/v--> ms on the fraction outside the clock pair stays within 10 percent of its stationary value of <!--v:outside_ss-->0.04<!--/v-->. There <!--v:outside_1-->|1,0⟩<!--/v--> holds <!--v:outside_1_ss-->0.02<!--/v-->. This fraction balances the leaks out of the clock pair against the return of these atoms, and a longer cooling does not remove it.

### Two basins of the search

⟨n⟩ after 10 ms has two basins in the settings of the EOM and the AOM ([Appendix D](APPENDIX.md#d-optimum-search)). With a small back-reflection the probe takes its power from the upper sideband of a strong forward beam at a large modulation index. The F = 1 repumper is then strong. The best optimum of this basin gives <!--v:other_basin-->9.19 × 10⁻²<!--/v--> after 10 ms. The searches begun at the optimum of chapter 3 reach it. At the largest back-reflection the F = 1 repumper is weak and the modulation index small. There the optimum moves to a small detuning. Here Δ/2π = <!--v:Delta-->28.5<!--/v--> MHz and the narrow resonance is <!--v:width-->62.85<!--/v--> kHz wide. Its stationary ⟨n⟩ is <!--v:nss-->3.1 × 10⁻²<!--/v-->. This lies <!--v:above_floor-->12<!--/v--> times above the limit (Γ/4Δ)² = <!--v:floor-->2.5 × 10⁻³<!--/v--> of the narrow resonance. The scattering from the dark state and the slower repumping heat the motion.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 4.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = −6.8 kHz. There the two amplitudes have equal moduli and opposite phases within 0.1 percent, and 2|A|/S₀ falls to 1.5 × 10⁻⁵.

The table gives the narrow peak and its offset from the red sideband at +299.2 kHz (e).

| | narrow peak |
|---|---|
| offset from the red sideband | +8.2 kHz |
| width γ/2π (full width at half maximum) | 61.5 kHz, 0.011 Γ |
| excitation of the red sideband relative to the blue one | 394 |
<!-- end fano_text -->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 4.6. Light shifts and scattering of the clock states by each tone.__ At the optimum, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −3.08 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +0.22 kHz.*
<!-- end processes_text -->

<!-- begin far -->
Each tone also drives the sublevels of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance: 24 of the 48 couplings of the tones (Fig. 4.6). The dark state lies mostly in |1,−1⟩, and there these weak couplings act in two ways. They shift it: through them the control and the F = 2 repumper lower |1,−1⟩ by 3.1 kHz, against a narrow resonance 63 kHz wide. The probe must be placed with this shift. And they excite it: with them, the eliminated couplings excite |1,−1⟩ at 81 s⁻¹ instead of 65 s⁻¹. Every photon scattered heats the axial motion and may leave the atom outside the clock pair. With the laboratory tones of the optimum held, a model that neglected them would give ⟨n⟩ after 10 ms = 3.23 × 10⁻² instead of 3.26 × 10⁻². This value is 0.9 percent lower, and the stationary ⟨n⟩ is 1.1 percent lower (`python run.py far`). The model keeps every coupling of every tone.
<!-- end far -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−1.4<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->+7.6<!--/v--> kHz (Fig. 4.6a). Through the same couplings the tones empty |1,−1⟩ at <!--v:rate_g1-->81<!--/v--> s⁻¹. This sublevel is the main component of the dark state, and the rate is <!--v:out_ratio-->1.51<!--/v--> times that of chapter 3. The largest share comes through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->59<!--/v--> s⁻¹), on |1,−1⟩ → |2′,−2⟩ (Fig. 4.6b). After 10 ms a fraction <!--v:outside-->0.04<!--/v--> of the atoms is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.02<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->9.8 × 10⁻³<!--/v-->).

## Temperature dependence of the optimum

<!-- begin starts_text -->
![Temperature dependence of the optimum](images/fig7_starts.png)

*__Fig. 4.7. The optimum against the initial temperature.__ The optimum of each initial temperature (radial/axial), found by its own search. (a) The initial ⟨n⟩. (b) ⟨n⟩ after 10 ms and in the stationary state, and after 10 ms at the settings of the optimum for 200/30 µK (squares). (c) The fraction of atoms lost in 10 ms, with an upper bound where it lies below the resolution of the master equation. (d) The detuning Δ/2π of the control. (e) Its Rabi frequency Ω_c/2π. (f) The probe ratio Ω_p/Ω_c. (g) The width γ₊/2π of the narrow dressed state. (h) The two-photon detuning δ_eff/2π between the light-shifted clock states. (i) The frequency shift f_A of the backward beam. The back-reflection R is at its bound of 0.50 at every initial temperature.*
<!-- end starts_text -->

At the settings of the optimum for 200/30 µK, the initial temperatures of 100/15 and 400/60 µK reach ⟨n⟩ after 10 ms = <!--v:at_default_colder-->3.15 × 10⁻²<!--/v--> and <!--v:at_default_hotter-->4.50 × 10⁻²<!--/v-->. Their own optima lower these (Fig. 4.7b) by factors of <!--v:gain_colder-->1.06<!--/v--> and <!--v:gain_hotter-->1.27<!--/v-->, to <!--v:n10_colder-->3.0 × 10⁻²<!--/v--> and <!--v:n10_hotter-->3.6 × 10⁻²<!--/v-->. At its own optimum the narrow resonance is γ₊/2π = <!--v:width_colder-->55.28<!--/v--> kHz wide for 100/15 µK and <!--v:width_hotter-->68.87<!--/v--> kHz for 400/60 µK, against <!--v:width-->62.85<!--/v--> kHz for 200/30 µK (Fig. 4.7g).

[Chapter 5](../05_stark_zeeman/README.md) adds the Zeeman and Stark shifts of the sublevels, at the field where the frequency of the clock transition is stationary.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
