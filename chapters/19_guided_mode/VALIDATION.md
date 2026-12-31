# Chapter 19 validation

<!-- begin nav -->
[← 18. Initial temperature and a second drive tone](../18_initial_temperature/README.md) · [19. Light in two guided modes](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [20. Loading and transport →](../20_transport/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The atoms](#a-the-atoms) · [B. The light](#b-the-light) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The atoms

The population is that of [chapter 8](../08_cloud/README.md), the bound atoms whose orbits stay inside the cut, in the potential of each phase. Its positions and velocities come from a scrambled Sobol sequence. In one mode it holds <!--v:kept_one-->52<!--/v--> percent of the atoms in the core, as the population of the other chapters.

Each point follows <!--v:count-->2,200<!--/v--> atoms at <!--v:batches-->10<!--/v--> pairs of phases, one for the lattice and one for the cooling light. Each phase takes the middle of an interval between 0 and π, where the intensity takes each of its values once. The pairs join the ten values of either phase in the order that changes ⟨n⟩ least from the mean over independent phases (`phases` in [`core/modes.py`](../../core/modes.py)). All the points hold the same random numbers.

![The mean axial occupation of four clouds with all the light in one mode, from this chapter and from the chapters that introduce them](images/figV1_clouds.png)

*__Fig. V19.1. Clouds with all the light in one mode.__ ⟨n⟩ of the moving cloud from 200/30 µK with its standard error, from the program of this chapter and from chapters [13](../13_second_drive/README.md) and [17](../17_stretched_pair/README.md).*

With all the light in one mode the clouds return those of their chapters (Fig. V19.1).

## B. The light

The two lattice beams have the same profile at every place, the least favorable case. They enter from opposite ends, so that their patterns can also compensate each other. The control and the probe share one profile as well, except in the stages `launch` and `launches`, where the two cooling beams keep the sum of their phases.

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
