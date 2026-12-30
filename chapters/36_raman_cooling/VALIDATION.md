# Chapter 36 validation

<!-- begin nav -->
[← 35. Raman thermometry by repeated pulses](../35_repeated_pulses/README.md) · [36. Raman sideband cooling of the same cloud](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [37. Cooling schemes under equal conditions →](../37_best_scheme/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The pulses and the pumping light](#a-the-pulses-and-the-pumping-light) · [B. One atom with its whole density matrix](#b-one-atom-with-its-whole-density-matrix) · [C. The published cooling](#c-the-published-cooling) · [D. The time step and the levels](#d-the-time-step-and-the-levels) · [E. The estimate of the search](#e-the-estimate-of-the-search) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The pulses and the pumping light

`core/test_raman_cooling.py` compares a pulse on the red and on the blue sideband of an atom on the axis with the independent propagation of [chapter 15](../15_raman_thermometry/README.md). The pulses must leave an atom in n = 0 alone, and do so equally with a shape held over a quarter of its step of 0.5 µs. The test compares the rates of the pumping light with those of `core/interference.py`. It also follows ten cycles of pulse and pumping of one atom at rest. For the light that stays on it compares the trajectories of an atom at rest with the master equation of all eight sublevels, over the first 160 µs.

## B. One atom with its whole density matrix

![The occupation of an atom at rest against the cycles, from the whole density matrix and from the chain of the model](images/figv1_whole.png)

*__Fig. V36.1. The pumping light with every coherence.__ ⟨n⟩ of an atom at rest that starts in n = 1, at three distances from the axis. The symbols are its whole density matrix and the lines the chain of rates of the model, for (a) the pulses on |1,−1⟩ and (b) those on |1,0⟩. The crosses and the dotted line have both polarizations on F = 2 → F′ = 1 at one frequency.*

The model adds the rates of the pumping tones and keeps no coherence between the ground sublevels. `core/full_pulses.py` drops this approximation. It holds the density matrix of the 8 ground and the 16 excited sublevels of the D2 line and of four axial levels, with each tone at its own frequency.

After twelve cycles the two agree within <!--v:whole_gap-->51<!--/v--> percent of ⟨n⟩, and the chain errs on the high side for the pulses on |1,−1⟩ (Fig. V36.1). Rates fail in one case. Two polarizations on F = 2 → F′ = 1 with one frequency leave superpositions of F = 2 dark, and ⟨n⟩ after five cycles is <!--v:whole_dark-->0.22<!--/v--> where the rates give <!--v:chain_dark-->0.022<!--/v-->. The light of Fig. 36.5a therefore drives two excited levels.

Runs from n = 0 and from n = 1 give the occupation after many cycles, since their difference decays by one factor in every cycle. In pure light the whole density matrix ends <!--v:late_first_end-->8<!--/v--> to <!--v:late_last_end-->27<!--/v--> percent below the rates for the pulses on |1,−1⟩, and <!--v:late_first_zero-->6<!--/v--> to <!--v:late_last_zero-->8<!--/v--> percent below them for those on |1,0⟩. On the axis at 20 dB it ends <!--v:late_impure_end-->44<!--/v--> percent above the rates and <!--v:late_impure_zero-->8<!--/v--> percent below them.

## C. The published cooling

The experiment cooled ⁸⁵Rb in a lattice of 821 nm [1]. Each cycle held 250 µs of Raman light on |2,0⟩ → |3,0⟩ and 25 µs of pumping light. ⟨n⟩ fell from 3.3 to 0.25.

The field of 2 G lies along the fiber. The two Raman beams run against each other with crossed linear polarizations. Their σ⁺ and σ⁻ parts then add up for a transition from m = 0 to m = 0. With parallel polarizations they would cancel. Light along the fiber cannot be π polarized about this field, so that the pump enters from the side, through the cladding. On F = 2 → F′ = 2 of the D1 line it leaves |2,0⟩ dark. Linearly polarized light along the fiber empties F = 3. The scheme thus obeys every selection rule, with a beam from the side.

![The mean occupation after the published cycles against the detuning of the pulses and against the time](images/figv2_published.png)

*__Fig. V36.2. The published cooling__ of ⁸⁵Rb in a hollow-core fiber [1] with the model of this chapter. (a) ⟨n⟩ of all the atoms after 120 cycles against the detuning of the pulses below the carrier, for four peak Rabi frequencies, and ⟨n⟩ read from the sidebands of the model and of the experiment. (b) ⟨n⟩ against the time at the Rabi frequency of the fitted spectrum, and for pulses of 20 µs in the same lattice.*

The lattice of the model has an axial frequency of <!--v:pub_axial-->367<!--/v--> kHz on the axis, where the measured sidebands end. The paper states 400 kHz and a Lamb–Dicke parameter that corresponds to 372 kHz. The start is 100 µK across the core, with the measured ⟨n⟩ = 3.3 along it. The paper leaves out the pulse of the spectrum. The points before the cooling give <!--v:spec_us-->250<!--/v--> µs and <!--v:spec_rabi-->45<!--/v--> kHz, with a mean squared deviation of <!--v:spec_chi-->6.5<!--/v--> for errors of 5 percent and 0.012.

The paper reads ⟨n⟩ = r/(1 − r) from the ratio r of the areas of the sidebands, which holds for a thermal distribution. Read in the same way, the spectra of the model after 120 cycles give <!--v:read_low-->0.18<!--/v--> to <!--v:read_axis-->0.46<!--/v--> for the four detunings (Fig. V36.2a). The experiment has 0.25. All four follow the measured spectrum, with deviations of <!--v:after_chi-->4 to 5<!--/v-->.

⟨n⟩ of all the atoms is <!--v:more_low-->1.4<!--/v--> to <!--v:more_high-->2.4<!--/v--> times higher, from <!--v:tried_low-->0.29<!--/v--> to <!--v:tried_high-->1.0<!--/v-->. The pulses of 250 µs miss the atoms away from the axis ([Fig. 36.4b](README.md#across-the-core)). Pulses of 20 µs cover all the sidebands and end at <!--v:pub_short-->2 × 10⁻³<!--/v--> after the same time (Fig. V36.2b).

## D. The time step and the levels

`checks.py` repeats a cloud with half the time step and with more axial levels.

## E. The estimate of the search

The estimate leaves out the motion during a pulse. At the settings found it differs from the whole model by up to <!--v:estimate_gap-->66<!--/v--> percent. The settings that the chapter quotes come from the rounds in the whole model.

## Reproduction

```bash
cd chapters/36_raman_cooling
python run.py      # results/*.json, below 0.4 GB per process, needs the results of chapter 18 for the figures
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there.

## References

1. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
