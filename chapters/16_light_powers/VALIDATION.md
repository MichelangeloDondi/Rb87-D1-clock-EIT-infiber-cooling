# Chapter 16 validation

<!-- begin nav -->
[← 15. Raman thermometry](../15_raman_thermometry/README.md) · [16. Returned light and lattice power](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [17. A stretched pair in a tilted field →](../17_stretched_pair/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The searches](#a-the-searches) · [B. The lattice power](#b-the-lattice-power) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The searches

Each search starts from the settings of the value next to it, closer to the design, and follows 1100 atoms. A round takes the two neighbors of each setting and the joint step, on the same atoms with the same random numbers. It ends when no point lies below the center by more than the standard error of the paired difference, or after three rounds. The shift of the AOM and the field stay those of the design.

On the D2 line the searches use the block model with the diagonal part of the tensor light shift, whose trajectories are three times faster. The final clouds hold the whole tensor light shift and 2200 atoms, those of the D1 line 4400. The settings of the design are followed on the same atoms.

The diagonal part does not suffice in a deeper lattice. At 1 W per beam a further round of 600 atoms therefore holds the whole tensor light shift, with the field free in steps of 3 G. It takes ⟨n⟩ from <!--v:tensor_full-->0.067<!--/v--> to <!--v:n_d2_tone_P1-->0.051<!--/v-->. At 2 W the search with the diagonal part ends at settings where the whole shift gives <!--v:block_2W-->0.36<!--/v-->, so that no searched cloud is shown there.

## B. The lattice power

The power of the lattice enters the depth of every site, the axial and the radial frequency, the light shift of each excited level and the Lamb–Dicke parameter. The clouds start at 200/30 µK at every power. The searches and the final clouds of the D1 line follow 20 axial levels, those of the D2 line 16.

## Reproduction

```bash
cd chapters/16_light_powers
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10 and 13
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py light:D2_tone`.
