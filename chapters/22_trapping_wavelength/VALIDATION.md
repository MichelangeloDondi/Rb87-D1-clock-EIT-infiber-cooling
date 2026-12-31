# Chapter 22 validation

<!-- begin nav -->
[← 21. The anti-trapped excited state](../21_anti_trapping/README.md) · [22. The trapping wavelength](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [23. The atomic density →](../23_density/README.md)
<!-- end nav -->

## The polarizabilities

The sum of [Appendix A](APPENDIX.md#a-the-polarizabilities) returns the static polarizabilities of [1] and, within <!--v:equal_most-->0.003<!--/v--> nm, the wavelengths at which a sublevel of 5P has the polarizability of the ground level. At 1064 nm it differs from the values that the other chapters use by at most <!--v:sum_most-->0.1<!--/v--> percent. The chapter keeps those values at 1064 nm.

The two D lines alone, with the core, give the polarizability of the ground level within <!--v:two_lines-->0.2<!--/v--> percent between 820 and 1064 nm.

## The clouds

Every cloud follows <!--v:count-->2,200<!--/v--> atoms in the model with every coherence. All the lattices hold the same atoms, at 200/30 µK, with the same random numbers. The profile of the light is that of LP₀₁ at 1064 nm. In a hollow core it does not depend on the wavelength.

At 1064 nm they repeat the clouds of chapters [13](../13_second_drive/README.md) and [17](../17_stretched_pair/README.md) with other random numbers (Fig. V22.1).

![The mean axial occupation of four clouds at 1064 nm, from this chapter and from chapters 13 and 17](images/figV1_clouds.png)

*__Fig. V22.1. Clouds at 1064 nm.__ Simulated ⟨n⟩ of the moving cloud from 200/30 µK with its standard error, in this chapter and in chapters 13 and 17.*

The searches follow 1,100 atoms in the block model, which is faster, in two rounds from the settings of 1064 nm. With 0.5 W per beam one more round starts from the settings found at the lower power. The chapter shows there the cloud with the lower ⟨n⟩, with these settings or with those of 1064 nm. For the design of [chapter 13](../13_second_drive/README.md) those of 1064 nm give the lower ⟨n⟩, by about a tenth. The block model holds the diagonal part of the tensor light shift alone, which does not suffice on the D2 line in a deep lattice ([chapter 16](../16_light_powers/VALIDATION.md)). At the same settings it gives ⟨n⟩ = <!--v:block_deep-->0.028<!--/v--> and the whole shift <!--v:whole_deep-->0.035<!--/v-->, so that this search does not lower ⟨n⟩.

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
