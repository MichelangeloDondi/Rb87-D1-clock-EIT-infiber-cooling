# Chapter 20 validation

<!-- begin nav -->
[← 19. Light in two guided modes](../19_guided_mode/README.md) · [20. Loading and transport](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [21. The anti-trapped excited state →](../21_anti_trapping/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The atoms of the molasses](#a-the-atoms-of-the-molasses) · [B. The trajectories](#b-the-trajectories) · [C. The cooling of the carried atoms](#c-the-cooling-of-the-carried-atoms) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The atoms of the molasses

The molasses has a Gaussian density with an rms width of <!--v:sigma-->1.2<!--/v--> mm. Its temperature is the same everywhere. It cools the atoms into the antinodes of the lattice, so that they start thermal within each site. The lattice gathers no atoms from the side, so that the numbers are lower bounds. If the lattice is switched on only after the molasses, the atoms start spread evenly along it. They then arrive at <!--v:late_T_r-->122<!--/v--> µK across the fiber and <!--v:late_T_z-->20<!--/v--> µK along it.

The model has no intensity noise and no phase noise of the lattice. Both heat the atoms during the transport. The reflection has the profile of the beam everywhere, so that its power in Fig. 20.3 is that of the light in the mode of the beam. The atoms do not collide.

## B. The trajectories

The equations of motion are integrated with the velocity Verlet method at <!--v:steps-->25<!--/v--> steps for each axial period of the deepest site. Every case follows <!--v:count-->2,000<!--/v--> captured atoms. An adiabatic compression conserves the ratio of the energy to the frequency of each motion. At <!--v:low_height-->4<!--/v--> mm the atoms arrive within <!--v:adiabatic_r-->12<!--/v--> percent of this law across the fiber and within <!--v:adiabatic_z-->7<!--/v--> percent along it.

The cases with a reflection follow <!--v:shaken-->1,000<!--/v--> atoms each, and the axial level of an atom is the integer part of the action of its motion in the anharmonic site over h. With half of the time step or another phase of the reflection the values at 10⁻⁴ change within their errors. If the lattice at rest is left out and only the change of the depth stays, the transport at 5.3 cm/s loses no atoms. The lattice at rest is therefore the cause of the loss.

The entry of the fiber is sharp in the model. The Gaussian beam at its waist and the guided mode have the same 1/e² radius and depths that differ by <!--v:entry-->1.6<!--/v--> percent.

## C. The cooling of the carried atoms

The clouds start at the positions and velocities of the carried atoms in the plane of the core. The axial level of an atom is the integer part of its classical action over ħ, which returns the thermal populations of a harmonic site. The clouds follow <!--v:atoms-->2,200<!--/v--> atoms.

## Reproduction

```bash
cd chapters/20_transport
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, as `python run.py clouds`.
