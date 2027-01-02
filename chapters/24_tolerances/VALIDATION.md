# Chapter 24 validation

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [24. Tolerances and tuning](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

## Tuning parameters

Without errors the parameters return every tone of the two designs, within 1 Hz and one part in 10⁹ of its amplitude. The clouds without errors agree with [chapter 14](../14_polarization/README.md) within three standard errors.

The curves of Fig. 24.1 come from the estimate, and the clouds follow the same <!--v:count-->1,100<!--/v--> atoms with the errors of paired differences. On average ⟨n⟩ rises <!--v:curve_mean_tone-->1.04<!--/v--> times as much in the clouds as in the curves for the clock pair, and <!--v:curve_mean_stretched-->1.02<!--/v--> times for the stretched pair. Every cloud agrees with its curve within 25 percent or 2.5 of its errors.

## The apparatus

Each apparatus is followed by clouds of <!--v:atoms-->440<!--/v--> atoms at eight pairs of [phases of the guided modes](#phases-of-the-two-guided-modes), with 28 radii and 16 axial levels, or 24 where atoms share a site. At the best end of every range Eq. (24.3) gives <!--v:law_n0_cn-->15.8<!--/v--> ± <!--v:law_n0_err_cn-->0.6<!--/v--> and <!--v:law_n0_sn-->6.3<!--/v--> ± <!--v:law_n0_err_sn-->0.4<!--/v--> × 10⁻³. The clouds of [chapter 14](../14_polarization/README.md) in ideal conditions reach <!--v:eq_d2_clock_eom_pure-->0.016<!--/v--> and <!--v:eq_d2_stretched_eom_pure-->0.0068<!--/v-->. The formula returns the medians of Fig. 24.3 as <!--v:law_median_cn-->0.065<!--/v--> and <!--v:law_median_sn-->0.027<!--/v-->. A second estimator gives the same Sobol indices within 0.01.

Each search starts from the settings of all other apparatus, and further passes start from the two or three best that lie apart. The last pass for the ⁸⁷Rb configurations of Fig. 24.3 averages the estimate over four independent pairs of phases of the two modes. At 25 G it takes eight, since the mean over four is too low there. For the clock pair with one EOM below 10 G it lowers the mean ⟨n⟩ of the 32 apparatus by <!--v:pass_cn-->13<!--/v--> ± <!--v:pass_error_cn-->3<!--/v--> percent.

The settings for ⁸⁵Rb and for a field that repeats come from earlier passes with dependent phases of the two modes. They belong to the stretched pair, which the last pass changes by only <!--v:pass_sn-->3<!--/v--> ± <!--v:pass_error_sn-->3<!--/v--> percent.

Further clouds give ⟨n⟩, since the lowest of several values with errors lies too low ([Eq. (14.4)](../14_polarization/APPENDIX.md#e-the-common-search)). Each apparatus has three of them for the clock pair with one EOM below 10 G and one otherwise. The case of one percent in LP₀₂ alone has sixteen clouds. The choice of the 32 apparatus gives the medians of Fig. 24.3 an error of <!--v:opt_choice_low-->6<!--/v--> to <!--v:opt_choice_high-->13<!--/v--> percent, and the atoms give <!--v:opt_atoms_low-->4<!--/v--> to <!--v:opt_atoms_high-->6<!--/v--> percent. The estimates eₖ of the search are a second way to each median,

```math
\mathrm{median}(n_k) \simeq \frac{\sum_k n_k}{\sum_k e_k} \mathrm{median}(e_k), \qquad (24.7)
```

with the clouds nₖ of the apparatus k. It agrees within <!--v:opt_second_high-->16<!--/v--> percent and lies <!--v:opt_second_mean-->5<!--/v--> percent higher on average. A few hot atoms carry much of ⟨n⟩, and a cloud of 440 atoms more often holds too few of them than too many. With the eight pairs of phases of the clouds and twice as many distances from the axis the estimates of a configuration change by at most <!--v:finer_most-->3<!--/v--> percent on average. For <!--v:apart_sets-->5<!--/v--> of the 32 sets the light has less than 15 dB and ellipses more than 15 degrees apart. Their searches took the cooling of the atoms in |1,0⟩ as heating ([chapter 14](../14_polarization/APPENDIX.md#f-the-direction-of-the-ellipses)). If ⟨n⟩ of these sets were lower by the factor of <!--v:apart_factor-->1.4<!--/v--> that the clouds of chapter 14 give for crossed ellipses, the median of the clock pair with one EOM would fall by <!--v:apart_median-->2<!--/v--> percent.

## Phases of the two guided modes

![The mean axial occupation against the phases between the two guided modes in the lattice and in the cooling light, and its mean over a cloud for every launch](images/figV1_phases.png)

*__Fig. V24.1. Phases between LP₀₁ and LP₀₂.__ (a) The estimate of ⟨n⟩ for the clock pair in the apparatus with <!--v:ph_share-->2.9<!--/v--> percent of the light in LP₀₂, against the phases in the lattice and in the cooling light. The line joins the places of one cloud of <!--v:ph_mm-->1.1<!--/v--> mm rms length. (b) The mean of the clock pair over such a cloud, relative to that over independent phases, in each apparatus with at least <!--v:ph_least-->1<!--/v--> percent in LP₀₂. (c) The same for the stretched pair. The thick bars hold 68 percent of the launches of the two colors and the thin lines all of them.*

The phase between the two modes returns after <!--v:ph_lattice-->2.0<!--/v--> mm in the lattice and after <!--v:ph_cooling-->2.8<!--/v--> mm in the cooling light ([Eq. (19.2)](../19_guided_mode/README.md#two-modes-in-the-core)). ⟨n⟩ is highest where the lattice is deepest on the axis and the cooling light is weakest there (Fig. V24.1a). The searches average the estimate over four pairs of phases and the clouds over eight, as for independent phases (`phases` in [`core/modes.py`](../../core/modes.py)).

A cloud meets only a part of the pairs, which the launch of the two colors determines. With at least <!--v:ph_least-->1<!--/v--> percent in LP₀₂ the clock pair lies within <!--v:ph_from_cn-->1<!--/v--> to <!--v:ph_to_cn-->12<!--/v--> percent of the average in 68 percent of the launches. In every launch it lies between <!--v:ph_min_cn-->0.85<!--/v--> and <!--v:ph_max_cn-->1.27<!--/v--> times the average (Fig. V24.1b). For the stretched pair these ranges are <!--v:ph_from_sn-->1<!--/v--> to <!--v:ph_to_sn-->10<!--/v--> percent and <!--v:ph_min_sn-->0.87<!--/v--> to <!--v:ph_max_sn-->1.13<!--/v--> times (Fig. V24.1c).

In these clouds both cooling beams have the same phase between the two modes, as for the best launch. For the average over all launches (Fig. 24.3c) the returned light has a phase of its own, in four clouds of 440 atoms for each apparatus. The choice of the 32 apparatus gives this median an error of <!--v:launch_sets-->8<!--/v--> percent, and the atoms give <!--v:launch_atoms-->3<!--/v--> percent.

## The Raman pulses in the same apparatus

[Fig. 37.1](../37_best_scheme/README.md#the-same-conditions-for-both-methods) compares EIT cooling with Raman pulses in these apparatus and under each condition alone. The pulses have the same guided modes, partners, purity and scatter of the field. The two Raman beams have crossed linear polarizations. With the share ε² of the light in the wrong one the first beam has the polarization

```math
\mathbf{e}_1 = \frac{\mathbf{e}_x + \varepsilon e^{2 i \theta} \mathbf{e}_y}{\sqrt{1 + \varepsilon^2}}, \qquad (24.8)
```

with the angle θ drawn at random, and the second beam the same with x and y exchanged. Its circular part shifts |1,−1⟩ against |2,−1⟩, and the frequency of the beams follows a part of this shift.

A search moves every setting of the pulse and of the pumping light by the estimate of [chapter 36](../36_raman_cooling/APPENDIX.md#c-the-search), at 12 distances from the axis and three pairs of phases of the two modes. Every case then starts once more from the settings of all others. For the pulses of ⁸⁷Rb from |1,−1⟩ a last pass takes four independent pairs of phases.

Searches from random settings test the result (`python run.py elsewhere_pulses`). For each of <!--v:anywhere_cases-->15<!--/v--> cases with all the light in LP₀₁ they try <!--v:anywhere_look-->512<!--/v--> settings spread evenly over the whole range. They go on from the best three that lie apart. None of these <!--v:anywhere_searches-->45<!--/v--> searches ends more than <!--v:anywhere_most-->1<!--/v--> percent below the settings of Fig. 37.1.

Clouds of <!--v:pulses_atoms-->1,100<!--/v--> atoms at eight pairs of phases then give ⟨n⟩ and take no part in the choice of the settings. Each of the 32 sets has one of them, and each change of a single condition has four. With 20 distances and eight pairs of phases nine tenths of the estimates change by less than <!--v:pulses_finer-->7<!--/v--> percent. `core/test_raman_apparatus.py` compares the light of the pulses with a second calculation for both isotopes.

## The AOM of the returned beam

The curves of Fig. 24.5 come from searches in small steps of the drive, each from the settings of the step before and from those that other chapters found. Between 97 and 147 MHz further drives start from the settings on both sides, since the stretched pair has two minima there.

In pure light the stretched pair with the drive of the clock pair has an estimate of <!--v:now_estimate_stretched-->0.0084<!--/v--> and reaches <!--v:now_n_stretched-->0.0087<!--/v--> ± <!--v:now_sem_stretched-->0.0002<!--/v--> in clouds of <!--v:now_atoms-->4.4 × 10³<!--/v--> atoms.

## Reproduction

```bash
cd chapters/24_tolerances
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 13 to 17, 32, 33 and 36
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, as `python run.py parameters`.
