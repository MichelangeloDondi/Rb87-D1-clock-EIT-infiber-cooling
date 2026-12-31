# Chapter 46 validation

<!-- begin nav -->
[← 45. Raman pulses with the light of the lattice](../45_lattice_light/README.md) · [46. Cesium in the same lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [47. Launch of the light into the fiber →](../47_launch/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The levels](#a-the-levels) · [B. The light shifts](#b-the-light-shifts) · [C. The numerics of the clouds](#c-the-numerics-of-the-clouds) · [D. The collisions](#d-the-collisions) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The levels

Without the lattice the energies of the sixteen ground sublevels agree with the Breit–Rabi formula within 10⁻⁵ Hz at 30 G. The decay rates of every excited sublevel add to the natural linewidth. In the lattice and in a tilted field the energies agree with those of `core/product_states.py` within 0.002 MHz (`core/test_isotope.py`).

## B. The light shifts

The sums over the levels give two published wavelengths (`core/test_polarizability.py`). The light shift of 6S₁/₂ vanishes at 880.25 nm, against the measured 880.218 nm [1]. 6S₁/₂ and 6P₃/₂ shift alike at 935.2 nm, the value of Le Kien et al. [2].

## C. The numerics of the clouds

With 64 radii in place of 40, 20 axial levels in place of 16 and half the time step four clouds of each pair were repeated.

On the D1 line the stretched pair then reaches <!--v:finer_d1_stretched-->0.0034 ± 0.0002<!--/v--> and the end pair <!--v:finer_d1_clock-->0.0054 ± 0.0013<!--/v-->. The numerics of the study give <!--v:base_d1_stretched-->0.0032 ± 0.0003<!--/v--> and <!--v:base_d1_clock-->0.0039 ± 0.0001<!--/v--> for the same atoms, and the two results agree within 1.2 standard errors.

On the D2 line the end pair stays at <!--v:finer_d2_clock-->0.0108 ± 0.0003<!--/v-->, compared with <!--v:base_d2_clock-->0.0108 ± 0.0001<!--/v-->. The stretched pair goes from <!--v:base_d2_stretched-->0.0041 ± 0.0001<!--/v--> to <!--v:finer_d2_stretched-->0.0046 ± 0.0001<!--/v-->, which is <!--v:finer_rise-->12 ± 3<!--/v--> percent more.

## D. The collisions

The same program gives the shape resonance of the d wave of ⁸⁷Rb at the measured energy ([chapter 23](../23_density/VALIDATION.md)). For cesium it follows the phase shifts of the s and of the d wave. The s wave alone reaches the unitarity limit 8π/k² within 5 percent at 10 µK.

## Reproduction

```bash
cd chapters/46_cesium
python run.py                       # results/*.json
RUN_ATOM=87 python run.py across further:D1_stretched
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

## References

1. A. Ratkata, P. D. Gregory, A. D. Innes, A. J. Matthies, L. A. McArd, J. M. Mortlock, M. S. Safronova, S. L. Bromley, and S. L. Cornish, Phys. Rev. A **104**, 052813 (2021).
2. F. Le Kien, P. Schneeweiss, and A. Rauschenbeutel, Eur. Phys. J. D **67**, 92 (2013).
