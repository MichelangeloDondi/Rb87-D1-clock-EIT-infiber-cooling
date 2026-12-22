# Chapter 13 validation

<!-- begin nav -->
[← 12. Optical pumping with an additional laser](../12_pump_laser/README.md) · [13. Optical pumping by a second tone on the EOM](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [14. Polarization purity →](../14_polarization/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The second tone against the laser](#a-the-second-tone-against-the-laser) · [B. The atoms of the comparison](#b-the-atoms-of-the-comparison) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The second tone against the laser

At the same detuning and the same Rabi frequency the pump of the second drive is the pump of the laser. The test of the module compares the frequency, the strength, the polarization and the direction of the two ([`core/test_ensemble.py`](../../core/test_ensemble.py)). The clouds of Table 13.2 then differ by the further lines alone where the settings agree.

## B. The atoms of the comparison

The clouds of this chapter follow the atoms and the random numbers of the final clouds of [chapter 12](../12_pump_laser/README.md), 20,000 trajectories each on the D1 line and 8,800 on the D2 line. The numerical parameters are those that [chapter 12](../12_pump_laser/VALIDATION.md#a-the-trajectories-with-fewer-levels-and-radii) compares with chapter 10. The three clouds of a line run together. The standard error of a change is that of the pairs of trajectories, taken over the atoms of the cloud. For a ratio it includes the error of the denominator to first order. Rounding moves the times of a few jumps, so that a repeated run agrees with the stored one within its standard error and not digit by digit.

## Reproduction

```bash
cd chapters/13_second_drive
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapter 12
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A part keeps its inputs, and is computed again when they or `config.py` change ([`core/keep.py`](../../core/keep.py)). A stage runs alone by its name, and for one line as `python run.py final:D1`.
