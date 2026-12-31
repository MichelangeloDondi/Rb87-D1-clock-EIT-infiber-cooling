# Chapter 29 validation

<!-- begin nav -->
[← 28. Wavelength and power of the lattice](../28_lattice_map/README.md) · [29. Magnetic noise and lattice polarization](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [30. Raman thermometry in impure light →](../30_thermometry_claims/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. A static error in two descriptions](#a-a-static-error-in-two-descriptions) · [B. The rates of Fig. 29.1](#b-the-rates-of-fig-291) · [C. The mean depth of the atoms](#c-the-mean-depth-of-the-atoms) · [Reproduction](#reproduction)
<!-- end contents -->

## A. A static error in two descriptions

A static error of the field enters in two ways. In [chapter 17](../17_stretched_pair/README.md) the model of the atom is built in the wrong field. Here the ground sublevels acquire the phases of Eq. (A29.2). Three of the four clouds of the D2 stretched pair at ±10 and ±20 mG agree within <!--v:two_ways-->1.2<!--/v--> standard errors. The fourth, 20 mG too strong, differs by <!--v:two_ways_last-->23<!--/v--> percent. Independent clouds of this pair scatter by about 10 percent, more than their standard errors, since a few hot atoms carry much of its ⟨n⟩ ([chapter 28](../28_lattice_map/VALIDATION.md)).

## B. The rates of Fig. 29.1

The rates come from the amplitudes of all the excited sublevels for each tone, as in Eq. (13.2). The independent program of [chapter 13](../13_second_drive/VALIDATION.md#d-the-interference-of-the-paths) gives each of them from the product states of the spins and the orbit. The largest difference is <!--v:rates_gap-->0.02<!--/v--> percent of the rate, among those above 10 s⁻¹.

## C. The mean depth of the atoms

The field that cancels the vector light shift of the lattice uses the mean depth of the sites that the atoms occupy after the cooling, <!--v:mean_depth-->0.67<!--/v--> of the depth on the axis.

## Reproduction

```bash
cd chapters/29_field_noise
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
