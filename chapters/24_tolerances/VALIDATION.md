# Chapter 24 validation

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [24. Tolerances and tuning](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

## The knobs

Without errors the knobs return every tone of the two designs, within 1 Hz and one part in 10⁹ of its amplitude. The clouds without errors agree with those of [chapter 13](../13_second_drive/README.md) and of [chapter 17](../17_stretched_pair/README.md) within three standard errors.

Every cloud of Fig. 24.1 follows the same <!--v:count-->880<!--/v--> atoms with the same random numbers, so that the error bars are those of paired differences. The scans of Fig. 24.3 follow <!--v:tune_count-->660<!--/v--> atoms per point, which gives each ⟨n⟩ within about ten percent.

## The apparatus

Each draw follows <!--v:atoms-->440<!--/v--> atoms at two phases of the guided modes, with 28 radii and 16 axial levels. The statistical error of a single ⟨n⟩ is about ten percent in the clock pair and up to 25 percent in the stretched pair. The median over the draws has an error of about <!--v:median_error-->17<!--/v--> percent, from draws picked again at random. At the best end of every range the fit of Eq. (24.3) gives <!--v:law_n0_tone-->0.030<!--/v--> and <!--v:law_n0_stretched-->0.010<!--/v-->, close to the designs.

The tones set again keep the settings of the design relative to the lines and to the axial frequency.

Each search starts from the settings of all other apparatus as well. A further one at the second minimum of the stretched pair with two EOMs lowers the estimates of eight apparatus by 4 to 11 percent, and the median by 2 percent. All conditions at once give at most twice the sum of their single changes. Three further clouds then give ⟨n⟩, since the lowest of several values with errors lies too low ([Eq. (14.4)](../14_polarization/APPENDIX.md#e-the-common-search)). For ⁸⁵Rb the cloud at the end of each search gives it. The medians of Fig. 24.5 have two errors. The choice of the 32 apparatus gives <!--v:opt_choice_low-->5<!--/v--> to <!--v:opt_choice_high-->10<!--/v--> percent, and the atoms of the clouds give <!--v:opt_atoms_low-->3<!--/v--> to <!--v:opt_atoms_high-->4<!--/v--> percent. A second route takes the estimates of the search, which have no statistical error, times the mean ratio of clouds and estimates. It returns every median within <!--v:opt_second_high-->11<!--/v--> percent.

## The Raman pulses in the same apparatus

[Fig. 37.1](../37_best_scheme/README.md#the-same-conditions-for-both-methods) compares EIT cooling with Raman pulses in these apparatus and under each condition alone. The pulses have the same guided modes, partners, purity and scatter of the field. The two Raman beams have crossed linear polarizations. With the share ε² of the light in the wrong one the first beam has the polarization

```math
\mathbf{e}_1 = \frac{\mathbf{e}_x + \varepsilon e^{2 i \theta} \mathbf{e}_y}{\sqrt{1 + \varepsilon^2}}, \qquad (24.4)
```

with the angle θ drawn at random, and the second beam the same with x and y exchanged. Its circular part shifts |1,−1⟩ against |2,−1⟩, and the frequency of the beams follows a part of this shift.

A search moves every setting of the pulse and of the pumping light by the estimate of [chapter 36](../36_raman_cooling/APPENDIX.md#c-the-search), at 12 distances from the axis and three pairs of phases of the two modes.

Four clouds of <!--v:pulses_atoms-->1,100<!--/v--> atoms, each at four pairs of phases, then give ⟨n⟩ and take no part in the choice of the settings. With 20 distances and five pairs of phases nine tenths of the estimates change by less than <!--v:pulses_finer-->5<!--/v--> percent. `core/test_raman_apparatus.py` compares the light of the pulses with a second calculation for both isotopes.

## The AOM of the returned beam

The curves of Fig. 24.6 come from searches in small steps of the drive, each from the settings of the step before and from those that other chapters found. Between 97 and 147 MHz further drives start from the settings on both sides, since the stretched pair has two minima there.

In pure light the stretched pair with the drive of the clock pair has an estimate of <!--v:now_estimate_stretched-->0.0084<!--/v--> and ends at <!--v:now_n_stretched-->0.0087<!--/v--> ± <!--v:now_sem_stretched-->0.0002<!--/v--> in clouds of <!--v:now_atoms-->4.4 × 10³<!--/v--> atoms.

## Reproduction

```bash
cd chapters/24_tolerances
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 13 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, as `python run.py knobs`.
