# Chapter 19 validation

<!-- begin nav -->
[← 18. Initial temperature and a second drive tone](../18_initial_temperature/README.md) · [19. Light in two guided modes](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [20. Loading and transport →](../20_transport/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The atoms](#a-the-atoms) · [B. The light](#b-the-light) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The atoms

The population is that of [chapter 8](../08_cloud/README.md), the bound atoms whose orbits stay inside the cut, in the potential of each phase. Its positions and velocities come from a scrambled Sobol sequence. In one mode it holds <!--v:kept_one-->52<!--/v--> percent of the atoms in the core, as the population of the other chapters.

Each point follows <!--v:count-->2,200<!--/v--> atoms at <!--v:batches-->10<!--/v--> pairs of phases, one for the lattice and one for the cooling light. Each phase takes the middle of an interval between 0 and π, where the intensity takes each of its values once. All the points hold the same random numbers.

With all the light in one mode the clouds return those of their chapters.

<!-- begin pure -->
| ⟨n⟩ from 7 to 10 ms | this chapter | chapter of the cloud |
|---|---|---|
| D2 line, clock pair, second EOM tone | 0.0268 ± 0.0008 | 0.0277 ± 0.0007 |
| D1 line, clock pair, no pump | 0.0209 ± 0.0025 | 0.0187 ± 0.0009 |
| D2 line, stretched pair | 0.0122 ± 0.0018 | 0.0115 ± 0.0008 |
| D1 line, stretched pair | 0.0115 ± 0.0008 | 0.0111 ± 0.0005 |
<!-- end pure -->

## B. The light

The two lattice beams have the same profile at every place, the least favorable case. They enter from opposite ends, so that their patterns can also compensate each other. The control and the probe share one profile as well, except in the stage `launch`, where the two cooling beams keep the sum of their phases.

The two modes also have different wavefronts, which shift the antinodes of the lattice across the core by up to <!--v:bend-->56<!--/v--> nm for a share of 1 percent. The zero-point amplitude is <!--v:x0-->14<!--/v--> nm. An atom crosses the core in about a hundred axial periods, so that it follows this shift, and the model omits it.

The modes are those of a round core, and each keeps its power along the fiber. In a hollow capillary LP₀₂ loses power <!--v:loss_ratio-->5.3<!--/v--> times faster than LP₀₁ [1]. The beam that enters at the far end would then reach the atoms with less of it.

Modes that are not symmetric about the axis displace the light. A share s of the LP11 mode moves the maximum of a beam by <!--v:shift_11-->3<!--/v--> µm × (s / 1 percent)<sup>1/2</sup>. The model does not include them.

## Reproduction

```bash
cd chapters/19_guided_mode
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py shares:D2_tone`.

## References

1. E. A. J. Marcatili and R. A. Schmeltzer, Bell Syst. Tech. J. **43**, 1783 (1964).
