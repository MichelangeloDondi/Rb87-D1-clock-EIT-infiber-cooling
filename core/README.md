# Shared code

Every chapter imports its physics, numerical methods, figures and checks from this folder. [Start here](../START_HERE.md#parameter-changes-and-regression-tests) shows how the files of a chapter use it.

![The files of a chapter in the order in which they are used, and the chapters that read the results of others](../images/workflow.png)

*__Fig. 1. The workflow.__ (a) The files of a chapter in the order in which they are used. (b) The chapters whose results each chapter reads.*

## Physics

- [`constants.py`](constants.py) and [`cesium_levels.py`](cesium_levels.py): constants and atomic data, each with its source.
- [`structure.py`](structure.py): the sublevels and dipole matrix elements of both lines.
- [`trap.py`](trap.py): the guided mode, the lattice and the Rabi frequency of a guided beam.
- [`motion.py`](motion.py) and [`oscillator.py`](oscillator.py): the axial motion and the recoil.
- [`dressed.py`](dressed.py), [`spectrum.py`](spectrum.py) and [`narrow.py`](narrow.py): the closed forms, the Fano profile and the narrow resonance across the core.
- [`ground_shift.py`](ground_shift.py): the light shift of the ground sublevels in the lattice.
- [`polarizability.py`](polarizability.py) and [`tube.py`](tube.py): polarizabilities and mode radii.
- [`storage.py`](storage.py): the coherence of stored light.
- [`parameters.py`](parameters.py): the parameters and their chapters.

![The five steps of the model, from the light to the mean axial occupation of the cloud, each with its equation and its files](../images/model.png)

*__Fig. 2. The model and its files.__ Each step names its equation and the modules that compute it.*

## Models

- [`threelevel.py`](threelevel.py), [`tripod.py`](tripod.py) and [`d1.py`](d1.py): atoms of three and of four levels, and both D lines.
- [`cloud.py`](cloud.py), [`orbits.py`](orbits.py) and [`trajectories.py`](trajectories.py): the clouds of chapters 8 to 10.
- [`ensemble.py`](ensemble.py), [`pumping.py`](pumping.py) and [`stretched.py`](stretched.py): many settings at once, the pump of |1,0⟩ and the stretched pairs.
- [`clouds.py`](clouds.py): the clouds that several chapters compare.
- [`modes.py`](modes.py) and [`launch.py`](launch.py): the guided modes and the launch into them.
- [`collisions.py`](collisions.py) and [`lattice_photons.py`](lattice_photons.py): collisions, photons of the lattice.
- [`interference.py`](interference.py) and [`product_states.py`](product_states.py): the paths of a photon, and a second program for them.
- [`field_noise.py`](field_noise.py) and [`lowering.py`](lowering.py): a changing field and a lowered lattice.
- [`beat.py`](beat.py), [`transport.py`](transport.py) and [`bench.py`](bench.py): two tones on the AOM, the loading and the tolerances.
- [`free.py`](free.py) and [`ramps.py`](ramps.py): free tones, and light that changes during the cooling.
- [`level_rates.py`](level_rates.py) and [`optima.py`](optima.py): a quick estimate of ⟨n⟩ and the configurations that are optimized alike.
- [`aom.py`](aom.py) and [`vapor.py`](vapor.py): the frequency plans with acousto-optic modulators and the lines of a vapor cell.
- [`raman_cooling.py`](raman_cooling.py), [`raman_schemes.py`](raman_schemes.py) and [`raman_apparatus.py`](raman_apparatus.py): pulses that cool a cloud.
- [`one_laser.py`](one_laser.py) and [`lattice_raman.py`](lattice_raman.py): the light of these pulses from one laser, a second one or the lattice.
- [`shelving.py`](shelving.py) and [`band_mapping.py`](band_mapping.py): two ways to count the atoms of each axial level.
- [`sequence.py`](sequence.py) and [`experiment.py`](experiment.py): the sequence of a run as a table, and [the run itself](../docs/TESTING.md#simulation-of-the-experiment) with simulated atoms.
- [`pulses_again.py`](pulses_again.py) and [`full_pulses.py`](full_pulses.py): two further programs for the pulses.
- [`quantum_3d.py`](quantum_3d.py) and [`eit_3d.py`](eit_3d.py): one atom whose whole motion is a wave function, for pulses and for EIT cooling.
- [`waves_and_orbits.py`](waves_and_orbits.py): the same atoms as wave functions and on classical orbits.
- [`lattice_eit.py`](lattice_eit.py) and [`tweezer.py`](tweezer.py): EIT cooling in published experiments, in lattices and in a tweezer.
- [`optics.py`](optics.py) and [`raman.py`](raman.py): the [optics on the fiber axis](../docs/OPTICS.md) and the Raman pulse.

## Numerical methods

- [`lindblad.py`](lindblad.py): the solver of the master equation.
- [`optimize.py`](optimize.py), [`manifold.py`](manifold.py) and [`search.py`](search.py): the searches of the chapters.
- [`lattices.py`](lattices.py): clouds in many lattices and from many starts.
- [`keep.py`](keep.py): slow tables and finished parts of runs.
- [`inputs.py`](inputs.py): the ranges of the inputs of the programs.

## Figures, pages and checks

- [`figures.py`](figures.py), [`overview.py`](overview.py) and [`lattice_maps.py`](lattice_maps.py): the figures.
- [`level_scheme.py`](level_scheme.py), [`style.py`](style.py) and [`curves.py`](curves.py): the level schemes, the style of the figures and smooth curves through computed points.
- [`pages.py`](pages.py), [`prose.py`](prose.py) and [`places.py`](places.py): the generated numbers, the limits of the prose and the folders.
- [`chapter.py`](chapter.py) and [`checks.py`](checks.py): the checks that every chapter shares.
- [`published.py`](published.py): a second master equation, which reproduces two published results.
- `test_*.py`: the tests of [`run_checks.py`](../run_checks.py). [`slow_test_force.py`](slow_test_force.py) runs by hand.
