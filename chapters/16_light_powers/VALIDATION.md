# Chapter 16 validation

<!-- begin nav -->
[← 15. Raman thermometry](../15_raman_thermometry/README.md) · [16. Returned light and lattice power](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [17. A stretched pair in a tilted field →](../17_stretched_pair/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The searches](#a-the-searches) · [B. The lattice power](#b-the-lattice-power) · [C. The lowered lattice](#c-the-lowered-lattice) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The searches

Each search starts from the settings of the value next to it, closer to the design, and follows 1100 atoms. A round takes the two neighbors of each setting and the joint step, on the same atoms with the same random numbers. It ends when no point lies below the center by more than the standard error of the paired difference, or after three rounds. The shift of the AOM and the field stay those of the design.

On the D2 line the searches use the block model with the diagonal part of the tensor light shift, whose trajectories are three times faster. The final clouds hold the whole tensor light shift and 2200 atoms, those of the D1 line 4400. The settings of the design are followed on the same atoms.

The diagonal part does not suffice in a deeper lattice. At 1 W per beam a further round of 600 atoms therefore holds the whole tensor light shift, with the field free in steps of 3 G. It takes ⟨n⟩ from <!--v:tensor_full-->0.065<!--/v--> to <!--v:n_d2_tone_P1-->0.043<!--/v-->. At 0.25 and 2 W the settings are those of [chapter 28](../28_lattice_map/README.md), whose clouds at both powers are colder than those of this search.

## B. The lattice power

The power of the lattice enters the depth of every site, the axial and the radial frequency, the light shift of each excited level and the Lamb–Dicke parameter. The clouds start at 200/30 µK at every power. The searches and the final clouds of the D1 line follow 20 axial levels, those of the D2 line 16.

## C. The lowered lattice

`core/lowering.py` moves each of the <!--v:captured-->6600<!--/v--> captured atoms across the core as a classical particle while the power falls linearly. The force holds the depth of the site and the energy of the axial level, which the atom keeps. An atom stays when its orbit ends inside the core in the shallower lattice. Ramps of 1 and 10 ms keep the same share of the captured atoms as that of 3 ms, within <!--v:ramp_gap-->2<!--/v--> percent of them.

The cooling then follows <!--v:lowered_count-->2200<!--/v--> of the atoms that stay. Its settings are those of [chapter 28](../28_lattice_map/README.md) at 0.5, 0.25 and 0.125 W, interpolated between these powers.

## Reproduction

```bash
cd chapters/16_light_powers
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10, 13 and 28
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py light:D2_tone`.
