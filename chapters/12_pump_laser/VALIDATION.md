# Chapter 12 validation

<!-- begin nav -->
[← 11. The D2 line](../11_d2_line/README.md) · [12. Optical pumping with an additional laser](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [13. Optical pumping by a second tone on the EOM →](../13_second_drive/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The trajectories with fewer levels and radii](#a-the-trajectories-with-fewer-levels-and-radii) · [B. The pump in the trajectories](#b-the-pump-in-the-trajectories) · [C. The search with the pump](#c-the-search-with-the-pump) · [D. The noise of the map](#d-the-noise-of-the-map) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The trajectories with fewer levels and radii

The clouds of this chapter use 20 axial levels, 48 radii and a time step of 2 µs, against 32, 128 and 1 µs in chapter 10 ([`core/ensemble.py`](../../core/ensemble.py)). At the optimum of chapter 10 this cloud gives ⟨n⟩ = <!--v:n0_d1-->(1.73 ± 0.08) × 10⁻²<!--/v--> from 20,000 trajectories, against (1.75 ± 0.04) × 10⁻² from 100,000 in chapter 10. The two values differ by <!--v:fast_z-->0.2<!--/v--> of their combined standard error. The final clouds of the D2 line hold 4,400 trajectories, and 8,800 with an even start over the ground sublevels.

With the pump at the clock field the finer parameters of chapter 10 change ⟨n⟩ between 7 and 10 ms by <!--v:finer_d1-->−4 ± 4<!--/v--> percent on the D1 line. On the D2 line [chapter 28](../28_lattice_map/VALIDATION.md) tests the radii and the time step for the cloud with the second tone on the EOM.

## B. The pump in the trajectories

The tests of the module hold an atom at rest 6 µm from the axis and compare 400 trajectories with the master equation of its site. With a pump on either line and an even start over the ground sublevels, the populations agree within their sampling error on both cooling lines ([`core/test_ensemble.py`](../../core/test_ensemble.py)).

A second model checks the cloud of the D2 line with the pump. The block model of [chapter 11](../11_d2_line/README.md) keeps the part of the tensor light shift that is diagonal in m_J, and it adds the paths of a photon as rates. It gives ⟨n⟩ = <!--v:block_d2-->(2.73 ± 0.06) × 10⁻²<!--/v--> between 7 and 10 ms, compared with <!--v:whole_d2-->(2.46 ± 0.05) × 10⁻²<!--/v--> in the whole model. The two simplifications act in opposite directions. The interference of the paths lowers ⟨n⟩ ([chapter 13](../13_second_drive/README.md#interference-of-the-scattering-paths)), and the rest of the tensor term raises it ([chapter 28](../28_lattice_map/README.md)).

## C. The search with the pump

The rounds of the search begin at the settings without the pump. For one atom on the axis the pump requires a larger detuning and a weaker probe ([optics](../../docs/OPTICS.md#cooling-at-each-optimum)). Fig. V12.1 follows the cloud of the D1 line on the straight way from the settings of this chapter to those of that atom. The latter are moved first by the step that the optimum without the pump takes from the axis to the cloud.

![The mean occupation of the pumped cloud on the way to the settings of one atom on the axis](images/figV1_direction.png)

*__Fig. V12.1. The direction of the search with the pump.__ ⟨n⟩ of the cloud of the D1 line at the clock field, <!--v:way_count-->4,400<!--/v--> trajectories at each point. The part 0 is the end of the search and the part 1 the moved optimum of one atom. Along the way Δ/2π grows from 38 to 55 MHz and Ω_p/Ω_c falls from 0.113 to 0.076.*

⟨n⟩ is lowest at the end of the search and <!--v:way_factor-->1.9<!--/v--> times higher at the other end of the way. The pump thus does not lead the cloud to a larger detuning. The narrow resonance must still meet the red sideband of atoms at many distances from the axis, and a weaker probe cools them more slowly.

## D. The noise of the map

A trajectory is in the ground level for most of the time and leaves it for a short interval after a photon has heated the atom. Its ⟨n⟩ at one time therefore fluctuates strongly. The map and the search rank their points by the mean of ⟨n⟩ between 7 and 10 ms, whose standard error is <!--v:window_sem-->0.6<!--/v--> times that of ⟨n⟩ after 10 ms. The cloud still cools a little in this interval. The mean over the points of the map is <!--v:window_bias-->1.06<!--/v--> times that of ⟨n⟩ after 10 ms, so that the ranking follows the quantity of Fig. 12.3.

The rounding of the computer grows along a trajectory. A repeated run of the same 700 trajectories changed the number of photons in about 7 percent of them after 10 ms. The mean ⟨n⟩ then moves by a small fraction of its standard error. The comparisons of this chapter follow the same atoms with the same random numbers, and their errors come from the differences that the runs show.

## Reproduction

```bash
cd chapters/12_pump_laser
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10 and 11
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A part is read back by its name alone, so that the folder must be deleted after a change of `config.py` or of a setting. A stage runs alone by its name, and for one line as `python run.py final:D1`.
