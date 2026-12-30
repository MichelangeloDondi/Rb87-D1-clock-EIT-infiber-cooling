# Chapter 24 validation

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [24. Tolerances and tuning](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

## Tuning parameters

Without errors the parameters return every tone of the two designs, within 1 Hz and one part in 10⁹ of its amplitude. The clouds without errors agree with [chapter 14](../14_polarization/README.md) within three standard errors.

The curves of Fig. 24.1 come from the estimate, and the clouds follow the same <!--v:count-->1,100<!--/v--> atoms with the error bars of paired differences. On average ⟨n⟩ rises <!--v:curve_mean_tone-->1.04<!--/v--> times as much in the clouds as in the curves for the clock pair, and <!--v:curve_mean_stretched-->1.03<!--/v--> times for the stretched pair. Every cloud agrees with its curve within 25 percent or 2.5 of its errors.

## The apparatus

Each apparatus is followed by clouds of <!--v:atoms-->440<!--/v--> atoms at four phases of the guided modes, with 28 radii and 16 axial levels, or 24 where atoms share a site. At the best end of every range Eq. (24.3) gives <!--v:law_n0_cn-->16.3<!--/v--> ± <!--v:law_n0_err_cn-->0.9<!--/v--> and <!--v:law_n0_sn-->6.6<!--/v--> ± <!--v:law_n0_err_sn-->0.5<!--/v--> × 10⁻³. The clouds of [chapter 14](../14_polarization/README.md) in ideal conditions end at <!--v:eq_d2_clock_eom_pure-->0.016<!--/v--> and <!--v:eq_d2_stretched_eom_pure-->0.0068<!--/v-->. The formula returns the medians of Fig. 24.3 as <!--v:law_median_cn-->0.062<!--/v--> and <!--v:law_median_sn-->0.028<!--/v-->. A second estimator gives the same Sobol indices within 0.01.

Each search starts from the settings of all other apparatus. Further passes start from the two or three best that lie apart. The clock pair with one EOM below 10 G takes six of them, and the last one lowers 8 of its 32 estimates by more than 5 percent. The last pass of any other scheme lowers at most two. The light of one EOM, taken as independent tones, lowers 5 of the 32 estimates of the stretched pair.

Three further clouds give ⟨n⟩, since the lowest of several values with errors lies too low ([Eq. (14.4)](../14_polarization/APPENDIX.md#e-the-common-search)). For ⁸⁵Rb one to three give it. The choice of the 32 apparatus gives the medians of Fig. 24.3 an error of <!--v:opt_choice_low-->4<!--/v--> to <!--v:opt_choice_high-->11<!--/v--> percent, and the atoms give <!--v:opt_atoms_low-->1<!--/v--> to <!--v:opt_atoms_high-->4<!--/v--> percent. The estimates of the search times the mean ratio of clouds and estimates return every median within <!--v:opt_second_high-->18<!--/v--> percent.

## The Raman pulses in the same apparatus

[Fig. 37.1](../37_best_scheme/README.md#the-same-conditions-for-both-methods) compares EIT cooling with Raman pulses in these apparatus and under each condition alone. The pulses have the same guided modes, partners, purity and scatter of the field. The two Raman beams have crossed linear polarizations. With the share ε² of the light in the wrong one the first beam has the polarization

```math
\mathbf{e}_1 = \frac{\mathbf{e}_x + \varepsilon e^{2 i \theta} \mathbf{e}_y}{\sqrt{1 + \varepsilon^2}}, \qquad (24.6)
```

with the angle θ drawn at random, and the second beam the same with x and y exchanged. Its circular part shifts |1,−1⟩ against |2,−1⟩, and the frequency of the beams follows a part of this shift.

A search moves every setting of the pulse and of the pumping light by the estimate of [chapter 36](../36_raman_cooling/APPENDIX.md#c-the-search), at 12 distances from the axis and three pairs of phases of the two modes. Every case then starts once more from the settings of all others.

Searches from random settings test the result (`python run.py elsewhere_pulses`). For each of <!--v:anywhere_cases-->20<!--/v--> cases they try <!--v:anywhere_look-->512<!--/v--> settings spread evenly over the whole range and go on from the best three that lie apart. None of these <!--v:anywhere_searches-->60<!--/v--> searches ends more than <!--v:anywhere_most-->1<!--/v--> percent below the settings of Fig. 37.1.

Four clouds of <!--v:pulses_atoms-->1,100<!--/v--> atoms, each at four pairs of phases, then give ⟨n⟩ and take no part in the choice of the settings. With 20 distances and five pairs of phases nine tenths of the estimates change by less than <!--v:pulses_finer-->4<!--/v--> percent. `core/test_raman_apparatus.py` compares the light of the pulses with a second calculation for both isotopes.

## The AOM of the returned beam

The curves of Fig. 24.5 come from searches in small steps of the drive, each from the settings of the step before and from those that other chapters found. Between 97 and 147 MHz further drives start from the settings on both sides, since the stretched pair has two minima there.

In pure light the stretched pair with the drive of the clock pair has an estimate of <!--v:now_estimate_stretched-->0.0084<!--/v--> and ends at <!--v:now_n_stretched-->0.0087<!--/v--> ± <!--v:now_sem_stretched-->0.0002<!--/v--> in clouds of <!--v:now_atoms-->4.4 × 10³<!--/v--> atoms.

## Reproduction

```bash
cd chapters/24_tolerances
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 13 to 17, 32, 33 and 36
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, as `python run.py knobs`.
