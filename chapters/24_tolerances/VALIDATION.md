# Chapter 24 validation

<!-- begin nav -->
[← 23. The atomic density](../23_density/README.md) · [24. Tolerances and tuning](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [25. Lattice in the LP₀₂ mode →](../25_lp02_lattice/README.md)
<!-- end nav -->

## The knobs

Without errors the knobs return every tone of the two designs, within 1 Hz and one part in 10⁹ of its amplitude. The clouds without errors agree with those of [chapter 13](../13_second_drive/README.md) and of [chapter 17](../17_stretched_pair/README.md) within three standard errors.

Every cloud of Fig. 24.1 follows the same <!--v:count-->880<!--/v--> atoms with the same random numbers, so that the error bars are those of paired differences. The scans of Fig. 24.3 follow <!--v:tune_count-->660<!--/v--> atoms per point, which gives each ⟨n⟩ within about ten percent. A laboratory reads it with a similar uncertainty in a few shots ([chapter 15](../15_raman_thermometry/README.md#counting-statistics-and-occupation-sensitivity)).

## The apparatus

Each draw follows <!--v:atoms-->440<!--/v--> atoms at two phases of the guided modes, with 28 radii and 16 axial levels. The statistical error of a single ⟨n⟩ is about ten percent in the clock pair and up to 25 percent in the stretched pair, less than the spread over the <!--v:draws-->32<!--/v--> draws. The median over the draws has a statistical error of about <!--v:median_error-->14<!--/v--> percent, from draws picked again at random. At the best end of every range the fit of Eq. (24.3) gives <!--v:law_n0_tone-->0.041<!--/v--> and <!--v:law_n0_stretched-->0.010<!--/v-->, close to the designs.

The tones set again keep the settings of the design relative to the lines and to the axial frequency. A search in each apparatus could lower ⟨n⟩ further. With half of the returned light it does so by ten percent ([chapter 16](../16_light_powers/README.md)).

## Reproduction

```bash
cd chapters/24_tolerances
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 13 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, as `python run.py knobs`.
