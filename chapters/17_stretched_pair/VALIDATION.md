# Chapter 17 validation

<!-- begin nav -->
[← 16. Returned light and lattice power](../16_light_powers/README.md) · [17. Stretched pair in a tilted field](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [18. Initial temperature and a second drive tone →](../18_initial_temperature/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The model of the searches](#a-the-model-of-the-searches) · [B. The closed forms](#b-the-closed-forms) · [C. The parameters of the trajectories](#c-the-parameters-of-the-trajectories) · [D. The plane of the tilt](#d-the-plane-of-the-tilt) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The model of the searches

![The block model over the model with every coherence, for the searches on the axis](images/figV1_models.png)

*__Fig. V17.1. The two models on the axis.__ ⟨n⟩ of the block model over that of the model with every coherence, at the end of each search on the axis.*

The searches use a model that keeps the coherence of the pair and treats every other coupling as a rate and a light shift. Its trajectories are eight times faster. The final clouds keep the coherences among all sublevels that the light connects.

## B. The closed forms

[Section T.36](../../theory/stretched_pairs.md#t36-the-sublevel-that-collects-the-atoms) derives ⟨n⟩ of the pair on the axis from the rate at which the π part of the control empties |2,+2⟩. It agrees with the master equation of the closed set of sublevels within 30 percent, and its check runs with the theory.

## C. The parameters of the trajectories

The final clouds follow <!--v:num_count-->4,400<!--/v--> atoms with 16 axial levels, a time step of 2 µs and 40 distances from the axis. On the D1 line ⟨n⟩ changes by <!--v:num_levels-->less than 1<!--/v--> percent with 24 levels and by <!--v:num_nodes-->+8<!--/v--> percent with 64 distances, with a standard error of <!--v:num_sem-->7<!--/v--> percent. A time step of 1 µs changes ⟨n⟩ by <!--v:step_along-->+3 ± 4<!--/v--> percent there and by <!--v:step_D2_along-->+1 ± 8<!--/v--> percent on the D2 line, from pairs of runs of <!--v:step_count_along-->17,600<!--/v--> and <!--v:step_count_D2_along-->8,800<!--/v--> atoms.

## D. The plane of the tilt

The model tilts the field in the plane that contains the polarization of the lattice light. The tensor light shift of the D2 line depends on this choice. With the field in the plane across the polarization ⟨n⟩ of the D2 cloud is <!--v:plane_across-->0.013 ± 0.001<!--/v-->, compared with <!--v:plane_in-->0.011 ± 0.001<!--/v-->.

## Reproduction

```bash
cd chapters/17_stretched_pair
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 7, 10, 13, 14 and 15
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one pair as `python run.py final:along`.
