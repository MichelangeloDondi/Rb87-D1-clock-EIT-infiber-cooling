# Chapter 16 validation

<!-- begin nav -->
[← 15. Raman thermometry](../15_raman_thermometry/README.md) · [16. Returned light and lattice power](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [17. A stretched pair in a tilted field →](../17_stretched_pair/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The searches](#a-the-searches) · [B. The lattice power](#b-the-lattice-power) · [C. The lowered lattice](#c-the-lowered-lattice) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The searches

The solid lines of Fig. 16.2 have every setting of the light and of the field free, as for the configurations of [chapter 14](../14_polarization/README.md#every-configuration-optimized-alike). At each R a search starts from the settings of R = 0.5 and from those of chapters 13, 17 and 38. Two further turns start from the settings found at the neighboring values. The search lowers the estimate of `core/optima.py`, and two clouds of 2200 atoms follow at each point.

The design to build now keeps its settings of [chapter 13](../13_second_drive/README.md). Its clouds hold the whole tensor light shift and 2200 atoms.

The settings of this design were also searched near its own at 0.25, 1 and 2 W per beam, with the shift of the AOM and the field held. At 1 W a further round of 600 atoms holds the whole tensor light shift, with the field free in steps of 3 G. It takes ⟨n⟩ from <!--v:tensor_full-->0.065<!--/v--> to <!--v:n_d2_tone_P1-->0.043<!--/v-->. The free search of [chapter 28](../28_lattice_map/README.md) ends lower at every power, so that Fig. 16.4 shows its clouds.

## B. The lattice power

The power of the lattice enters the depth of every site, the axial and the radial frequency, the light shift of each excited level and the Lamb–Dicke parameter. The clouds start at 200/30 µK at every power. The searches and the final clouds of the D1 line follow 20 axial levels, those of the D2 line 16.

## C. The lowered lattice

`core/lowering.py` moves each of the <!--v:captured-->6600<!--/v--> captured atoms across the core as a classical particle while the power falls linearly. The force holds the depth of the site and the energy of the axial level, which the atom keeps. An atom stays when its orbit ends inside the core in the shallower lattice. Ramps of 1 and 10 ms keep the same share of the captured atoms as that of 3 ms, within <!--v:ramp_gap-->2<!--/v--> percent of them.

The cooling then follows <!--v:lowered_count-->2200<!--/v--> of the atoms that stay. Every setting of its light and of the field is that searched at the power of the shallower lattice ([chapter 28](../28_lattice_map/README.md)).

## Reproduction

```bash
cd chapters/16_light_powers
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10, 13 and 28
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py light:D2_tone`.
