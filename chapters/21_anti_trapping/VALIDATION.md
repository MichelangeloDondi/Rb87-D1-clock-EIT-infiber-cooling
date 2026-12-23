# Chapter 21 validation

<!-- begin nav -->
[← 20. Loading and transport](../20_transport/README.md) · [21. The anti-trapped excited state](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [22. The trapping wavelength →](../22_trapping_wavelength/README.md)
<!-- end nav -->

## The model

The atoms rest at their distance from the axis, and the master equation of the site keeps every coherence that the light creates. It holds <!--v:levels-->14<!--/v--> axial levels for the ground and for the excited sublevels. With <!--v:more-->20<!--/v--> levels the changes on the axis move by at most <!--v:change_levels-->0.1<!--/v--> percentage points. The couplings that the model eliminates, those of the repumpers and of the pump, keep the potential of the ground state. With twice the difference between the excited potential and that of the ground state ⟨n⟩ on the axis changes by at most <!--v:change_two-->8<!--/v--> percent.

The moving clouds follow <!--v:atoms_d1-->8,800<!--/v--> atoms on the D1 line and <!--v:atoms_d2-->4,400<!--/v--> on the D2 line, with and without the excited potential.

The excited level also pushes the atom away from the axis. The share of the time in which an atom is excited is below 10⁻³, so that this force is negligible beside that of the lattice on the ground level.

## Reproduction

```bash
cd chapters/21_anti_trapping
python run.py      # results/*.json, below 1 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each case is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
