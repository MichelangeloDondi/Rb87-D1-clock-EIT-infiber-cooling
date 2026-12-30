# Chapter 22 validation

<!-- begin nav -->
[← 21. The anti-trapped excited state](../21_anti_trapping/README.md) · [22. The trapping wavelength](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [23. The atomic density →](../23_density/README.md)
<!-- end nav -->

## The polarizabilities

The sum of [Appendix A](APPENDIX.md#a-the-polarizabilities) returns the static polarizabilities of [1] and, within <!--v:equal_most-->0.003<!--/v--> nm, the wavelengths at which a sublevel of 5P has the polarizability of the ground level (Table V22.1). At 1064 nm it differs from the values that the other chapters use by at most <!--v:sum_most-->0.1<!--/v--> percent. The chapter keeps those values at 1064 nm.

<!-- begin equal -->
| Sublevel of 5P | Sum over states | Published |
|---|---|---|
| 5P₁/₂ | 787.632 | 787.633 |
| 5P₁/₂ | 1350.804 | 1350.801 |
| 5P₁/₂ | 761.624 | 761.622 |
| 5P₁/₂ | 727.345 | 727.343 |
| 5P₃/₂, m_J = ±1/2 | 792.021 | 792.022 |
| 5P₃/₂, m_J = ±1/2 | 1414.833 | 1414.830 |
| 5P₃/₂, m_J = ±1/2 | 740.065 | 740.063 |
| 5P₃/₂, m_J = ±3/2 | 790.017 | 790.018 |
<!-- end equal -->

*Table V22.1. Wavelengths (nm) at which 5S₁/₂ and a sublevel of 5P have the same polarizability in linearly polarized light, from the sum and from [1].*

The two D lines alone, with the core, give the polarizability of the ground level within <!--v:two_lines-->0.2<!--/v--> percent between 820 and 1064 nm.

## The clouds

Every cloud follows <!--v:count-->2,200<!--/v--> atoms in the model with every coherence. All the lattices hold the same atoms, at 200/30 µK, with the same random numbers. The profile of the light is that of LP₀₁ at 1064 nm. In a hollow core it does not depend on the wavelength.

The cloud at 1064 nm repeats that of its chapter with other random numbers.

<!-- begin before -->
| ⟨n⟩ from 7 to 10 ms at 1064 nm | this chapter | chapter of the cloud |
|---|---|---|
| D2 line, clock pair, second EOM tone | 0.0271 ± 0.0008 | 0.0277 ± 0.0007 |
| D1 line, clock pair, no pump | 0.0180 ± 0.0009 | 0.0187 ± 0.0009 |
| D1 line, stretched pair | 0.0102 ± 0.0005 | 0.0111 ± 0.0005 |
| D2 line, stretched pair | 0.0134 ± 0.0023 | 0.0115 ± 0.0008 |
<!-- end before -->

The searches follow 1,100 atoms in the block model, which is faster, in two rounds from the settings of 1064 nm. With 0.5 W per beam one more round starts from the settings found at the lower power. The chapter shows there the colder of the two clouds, with these settings or with those of 1064 nm. For the design of [chapter 13](../13_second_drive/README.md) those of 1064 nm are the colder ones, by about a tenth. The block model holds the diagonal part of the tensor light shift alone, which does not suffice on the D2 line in a deep lattice ([chapter 16](../16_light_powers/VALIDATION.md)). At the same settings it gives ⟨n⟩ = <!--v:block_deep-->0.028<!--/v--> and the whole shift <!--v:whole_deep-->0.035<!--/v-->, so that this search gains nothing.

The photons that the atoms scatter from the lattice are counted ([Appendix B](APPENDIX.md#b-the-photons-scattered-from-the-lattice)) but do not move the atoms of these clouds. [Chapter 28](../28_lattice_map/README.md#the-photons-of-the-lattice) follows them.

## Reproduction

```bash
cd chapters/22_trapping_wavelength
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, as `python run.py held`.

## References

1. B. Arora and B. K. Sahoo, Phys. Rev. A **86**, 033416 (2012).
