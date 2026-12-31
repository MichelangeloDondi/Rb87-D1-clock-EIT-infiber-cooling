# Chapter 34 validation

<!-- begin nav -->
[← 33. Light from acousto-optic modulators alone](../33_aom_light/README.md) · [34. Two and three cooling channels](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [35. Raman thermometry by repeated pulses →](../35_repeated_pulses/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The further tones](#a-the-further-tones) · [B. The estimate](#b-the-estimate) · [C. The shifting tone](#c-the-shifting-tone) · [D. The atom at rest on the axis](#d-the-atom-at-rest-on-the-axis) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The further tones

`core/test_free.py` holds three tests of the further tones. The static frame of a second control and that of a second probe agree with the master equation in which the tone turns in time. Two further tones at frequencies that no frame holds are refused. The trajectories of an atom at rest with two controls follow its master equation.

## B. The estimate

The estimate and the clouds are shown together in [Fig. 34.2](README.md#two-and-three-channels). The ratio of the cloud to the estimate lies between <!--v:ratio_low-->1.1<!--/v--> and <!--v:ratio_high-->1.5<!--/v-->, as in [chapter 32](../32_free_tones/VALIDATION.md#b-the-estimate-for-the-moving-clouds). The study takes sixteen distances from the axis. With ten of them a search gives settings whose resonances lie on these distances, and the estimate falls below the cloud by a factor of two.

## C. The shifting tone

![The mean axial occupation of an atom held at a distance from the axis, without and with the shifting tone, from the model and from an independent program](images/figV1_again.png)

*__Fig. V34.1. The clock pair of the D1 line in two programs.__ ⟨n⟩ after 10 ms of an atom held at each distance from the axis, from an axial temperature of 8 µK and with six axial levels. The lines are the master equation of `core/d1.py` and the symbols that of `core/product_states.py`. Each case has the settings of its search.*

`core/product_states.py` shares only the measured constants with the model. It starts from the products of the electron spin, the nuclear spin and the orbital angular momentum, so that the selection rules and the line strengths are results of its diagonalization. The two programs agree within <!--v:again_gap-->8<!--/v--> percent at every distance, with the tone and without it.

Without the tone ⟨n⟩ of the held atom has one minimum, at the distance where the narrow resonance meets the red sideband. It is <!--v:again_axis_bare-->0.035<!--/v--> on the axis and <!--v:again_edge_bare-->0.21<!--/v--> at <!--v:again_r-->14<!--/v--> µm. With the tone it is <!--v:again_axis_tone-->0.0084<!--/v--> on the axis and <!--v:again_edge_tone-->0.0092<!--/v--> at <!--v:again_r-->14<!--/v--> µm. The moving clouds average over these distances.

The tone enters the model by its rates and light shifts alone. Its detuning exceeds its Rabi frequency by a factor of about <!--v:tone_over-->24<!--/v-->. It therefore keeps at most <!--v:tone_excited-->0.045<!--/v--> percent of an atom in the excited level.

## D. The atom at rest on the axis

The search for this atom uses the estimate, which reaches <!--v:rest_est_d1_clock_aoms-->0.00097<!--/v--> on the D1 line. The text quotes ⟨n⟩ of the master equation of `core/d1.py` in the same light, with seven axial levels. In the light that is best for the cloud the same equation gives <!--v:rest_own_d1_clock_aoms-->0.043<!--/v-->.

## Reproduction

```bash
cd chapters/34_cooling_channels
python run.py                       # results/*.json, below 0.8 GB per process
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
