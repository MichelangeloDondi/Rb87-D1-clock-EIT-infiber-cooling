# Chapter 43 validation

<!-- begin nav -->
[← 42. Noise and its mitigation](../42_noise/README.md) · [43. Estimators of the axial occupation](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [44. Tripods and double EIT →](../44_tripods/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The lowering](#a-the-lowering) · [B. The pulses](#b-the-pulses) · [C. The step of the lattice](#c-the-step-of-the-lattice) · [D. The further tone](#d-the-further-tone) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The lowering

For an atom that stays on the axis two programs solve Eq. (A43.1). One of them diagonalizes the Hamiltonian in every step. The other one lets the kinetic energy and the lattice act in turn and serves the moving atoms. Beyond one recoil they find 4.36 and 4.33 percent of n = 0 after 2 ms.

A longer ramp on the axis moves fewer atoms over the edges of the zones. Beyond one recoil there are <!--v:axis_1-->7.0<!--/v-->, <!--v:axis_2-->4.4<!--/v--> and <!--v:axis_5-->2.5<!--/v--> percent of the atoms of n = 0 after 1, 2 and 5 ms. The share beyond 1.2 recoils changes by less than 10⁻⁵ with half the time step of 1 µs.

A full zone n + 1 has the mean square speed n² + n + 1/3 in recoils squared. After 5 ms on the axis the levels n = 0 to 3 have this value within 2 percent. With the populations of a thermal state this gives the relation between the temperature after the release and ⟨n⟩ that the experiment in free space used, where 100 ± 20 nK gave ⟨n⟩ = 0.07 ± 0.04 [1].

## B. The pulses

For a constant Rabi frequency on resonance the program gives the Rabi oscillation of two states. A sweep far above the adiabatic limit moves the share 1 − exp(−πΩ_R²/2α) of the atoms, with α the rate of the sweep, as Landau and Zener found.

## C. The step of the lattice

The displaced states of the bands keep the norm within 10⁻⁶. On the axis a step of 0.1 rad excites 8.8 percent of the atoms of n = 0, and a displaced harmonic oscillator gives 8.9 percent. When each window counts one group of levels alone, Eq. (43.2) returns the share of the excited atoms of a cloud with levels up to n = 5 within 1 percent. With the simulated counts of the design steps of 0.1, 0.2 and 0.3 rad give the same share within 2 percent.

The uncertainty of the counting is that of 20000 simulated measurements within 3 percent.

## D. The further tone

The program moves the frequency of the probe and keeps every power. The clouds with the tone end at <!--v:tone_over_low-->1.0<!--/v--> to <!--v:tone_over_high-->1.3<!--/v--> times the estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate). For an atom held on the axis and at 8.5 and 13 µm from it a second program gives the same ⟨n⟩ within <!--v:tone_again-->18<!--/v--> percent.

With S at zero 1030 settings are tried, and six searches follow.

## Reproduction

```bash
cd chapters/43_claims
python run.py                       # results/*.json
python plots.py                     # images/ and the generated numbers of the pages
python checks.py
```

## References

1. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
