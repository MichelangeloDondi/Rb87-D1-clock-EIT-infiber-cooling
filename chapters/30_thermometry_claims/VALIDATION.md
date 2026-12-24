# Chapter 30 validation

<!-- begin nav -->
[← 29. Magnetic noise and lattice polarization](../29_field_noise/README.md) · [30. Raman thermometry in impure light](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [31. ⁸⁵Rb in the same lattice →](../31_rubidium85/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The clouds](#a-the-clouds) · [B. The removal pulse](#b-the-removal-pulse) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The clouds

The clouds hold <!--v:count-->2,200<!--/v--> atoms each. In pure light their ⟨n⟩ agrees with those of [chapter 18](../18_initial_temperature/README.md), which use other atoms and other random numbers. `checks.py` compares them.

## B. The removal pulse

The fraction of the atoms freed by the removal and their final velocity change by less than the statistical error when the time step is halved. The acceleration stays below that of a saturated two-level atom, ħkΓ/2m.

## Reproduction

```bash
cd chapters/30_thermometry_claims
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 13, 14, 15 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
