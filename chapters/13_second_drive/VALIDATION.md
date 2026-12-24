# Chapter 13 validation

<!-- begin nav -->
[← 12. Optical pumping with an additional laser](../12_pump_laser/README.md) · [13. Optical pumping by a second tone on the EOM](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [14. Polarization purity →](../14_polarization/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The second tone against the laser](#a-the-second-tone-against-the-laser) · [B. The atoms of the comparison](#b-the-atoms-of-the-comparison) · [C. The settings of the design](#c-the-settings-of-the-design) · [D. The interference of the paths](#d-the-interference-of-the-paths) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The second tone against the laser

At the same detuning and the same Rabi frequency the pump of the second drive is the pump of the laser. The test of the module compares the frequency, the strength, the polarization and the direction of the two ([`core/test_ensemble.py`](../../core/test_ensemble.py)). The clouds of Table 13.2 then differ by the further lines alone where the settings agree.

## B. The atoms of the comparison

The clouds of this chapter follow the atoms and the random numbers of the final clouds of [chapter 12](../12_pump_laser/README.md), 20,000 trajectories each on the D1 line and 8,800 on the D2 line. The numerical parameters are those that [chapter 12](../12_pump_laser/VALIDATION.md#a-the-trajectories-with-fewer-levels-and-radii) compares with chapter 10. The three clouds of a line run together. The standard error of a change is that of the pairs of trajectories, taken over the atoms of the cloud. For a ratio it includes the error of the denominator to first order. Rounding moves the times of a few jumps, so that a repeated run agrees with the stored one within its standard error and not digit by digit.

## C. The settings of the design

The design keeps the settings that the search of chapter 12 finds in small steps from the cloud without a pump. Fig. V13.1 looks for a colder cloud far beyond these steps.

![The mean occupation of the cloud with the second tone at 108 settings of the control and the probe](images/figV1_map.png)

*__Fig. V13.1. The cloud of the D2 line with the second tone far around its settings.__ ⟨n⟩ between 7 and 10 ms at <!--v:map_count-->108<!--/v--> settings, from 600 trajectories each. The columns have three detunings Δ of the control and the rows three two-photon detunings δ_eff. The green frame marks the settings of the design, to within 5 kHz.*

The design lies in the lowest region of the map. On the same atoms its own settings give ⟨n⟩ = <!--v:map_design-->(4.04 ± 0.26) × 10⁻²<!--/v-->, and the lowest cell gives <!--v:map_low-->(3.36 ± 0.14) × 10⁻²<!--/v-->. No setting goes below <!--v:map_low_35-->0.047<!--/v--> at 35 MHz or below <!--v:map_low_80-->0.042<!--/v--> at 80 MHz. The best offset ε falls as the detuning grows, and the range of ε follows it.

## D. The interference of the paths

An independent program computes one atom at rest from the spins up ([`core/product_states.py`](../../core/product_states.py)). Its states are products of the electron spin, the nuclear spin and the orbital angular momentum along the fiber, and the field is a vector. The light acts on the orbital part alone. The selection rules, the line strengths and the polarizations about the field are results of this program, which shares only the measured constants with the model.

With the amplitudes of the paths added the two programs agree. The energies of the sublevels differ by less than 1 kHz. After 10 ms the populations of all the ground sublevels agree within <!--v:second_gap-->0.20<!--/v--> percentage points for the D2 design and for both stretched pairs, whose field is tilted from the fiber. With the rates added the model gives <!--v:rest_rates-->8.5<!--/v--> percent of the atoms in |1,+1⟩ for the D2 design, against <!--v:rest_second-->5.0<!--/v--> percent in the independent program. The test runs as [`core/test_product_states.py`](../../core/test_product_states.py).

The interference leaves the best settings of the D2 design where they were. One round of a search with <!--v:around_count-->1,100<!--/v--> trajectories per point moves each setting to both sides. The lowest point lies <!--v:around_gain-->3<!--/v--> percent below the design, within the standard error of <!--v:around_error-->6<!--/v--> percent.

## Reproduction

```bash
cd chapters/13_second_drive
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapter 12
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A part keeps its inputs, and is computed again when they or `config.py` change ([`core/keep.py`](../../core/keep.py)). A stage runs alone by its name, and for one line as `python run.py final:D1`.
