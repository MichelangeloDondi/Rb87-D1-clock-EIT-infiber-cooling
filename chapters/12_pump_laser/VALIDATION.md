# Chapter 12 validation

<!-- begin nav -->
[← 11. The D2 line](../11_d2_line/README.md) · [12. Optical pumping with an additional laser](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [13. Optical pumping by a second tone on the EOM →](../13_second_drive/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The trajectories with fewer levels and radii](#a-the-trajectories-with-fewer-levels-and-radii) · [B. The pump in the trajectories](#b-the-pump-in-the-trajectories) · [C. The search with the pump](#c-the-search-with-the-pump) · [D. The noise of the map](#d-the-noise-of-the-map) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The trajectories with fewer levels and radii

The clouds of this chapter use 20 axial levels, 48 radii and a time step of 2 µs, against 32, 128 and 1 µs in chapter 10 ([`core/ensemble.py`](../../core/ensemble.py)). Table V12.1 compares them at the optimum of chapter 10.

<!-- begin fast -->
| | trajectories | ⟨n⟩ after 10 ms | atoms lost | P₀ | photons per atom |
|---|---|---|---|---|---|
| chapter 10 | 99993 | (1.75 ± 0.04) × 10⁻² | 2.1 percent | 0.985 | 23 |
| this chapter | 20050 | (1.73 ± 0.08) × 10⁻² | 1.8 percent | 0.985 | 23 |
<!-- end fast -->

*Table V12.1. The cloud on the D1 line without a pump, in chapter 10 and in this chapter, each with its own atoms and random numbers.*

The two values of ⟨n⟩ differ by <!--v:fast_z-->0.2<!--/v--> of their combined standard error. A trajectory takes about a quarter of the computing time. The final clouds hold 20,000 trajectories on the D1 line and 8,800 on the D2 line, and the points of Fig. 12.4 hold 2,200 and 1,100.

Table V12.2 tests the parameters with the pump at the clock field. The finer ones are those of chapter 10 on the D1 line. On the D2 line they are 60 radii, 20 levels and a time step of 1 µs, against 40, 16 and 2 µs.

<!-- begin finer -->
| Line | trajectories | ⟨n⟩ in this chapter | ⟨n⟩ with finer parameters | change (percent) | atoms lost (percent) |
|---|---|---|---|---|---|
| D1 | 20050 | (2.32 ± 0.08) × 10⁻² | (2.23 ± 0.06) × 10⁻² | −4 ± 4 | 2.5, 2.3 |
| D2 | 8951 | (3.39 ± 0.05) × 10⁻² | (3.52 ± 0.08) × 10⁻² | +4 ± 3 | 3.1, 3.5 |
<!-- end finer -->

*Table V12.2. The pumped clouds at the clock field with finer numerical parameters. ⟨n⟩ is averaged between 7 and 10 ms. The error of the change adds those of the two clouds in quadrature.*

The finer parameters change ⟨n⟩ by <!--v:finer_d1-->−4 ± 4<!--/v--> percent on the D1 line and by <!--v:finer_d2-->+4 ± 3<!--/v--> percent on the D2 line.

## B. The pump in the trajectories

The tests of the module hold an atom at rest 6 µm from the axis and compare 400 trajectories with the master equation of its site. With a pump on either line and an even start over the ground sublevels, the populations agree within their sampling error on both cooling lines ([`core/test_ensemble.py`](../../core/test_ensemble.py)).

A second model checks the cloud of the D2 line with the pump. The block model of [chapter 11](../11_d2_line/README.md) keeps the part of the tensor light shift that is diagonal in m_J. It gives ⟨n⟩ = <!--v:block_d2-->(2.68 ± 0.05) × 10⁻²<!--/v--> between 7 and 10 ms, against <!--v:whole_d2-->(3.39 ± 0.05) × 10⁻²<!--/v--> with the whole term. The rest of the term thus raises ⟨n⟩ by <!--v:tensor_d2-->27<!--/v--> percent even at the clock field, where the Zeeman shift separates the sublevels that it links.

## C. The search with the pump

The rounds of the search begin at the settings without the pump. For one atom on the axis the pump asks for a larger detuning and a weaker probe ([optics](../../docs/OPTICS.md#cooling-at-each-optimum)). Table V12.3 follows the cloud of the D1 line on the straight way from the settings of this chapter to those of that atom. They are moved first by the step that the optimum without the pump takes from the axis to the cloud.

<!-- begin direction -->
| Part of the way | Δ/2π | Ω_p/Ω_c | δ_eff/2π | ⟨n⟩ between 7 and 10 ms | atoms lost |
|---|---|---|---|---|---|
| −0.33 | 33 MHz | 0.128 | −6 kHz | (2.63 ± 0.12) × 10⁻² | 2.5 percent |
| 0 | 38 MHz | 0.113 | +8 kHz | (2.18 ± 0.11) × 10⁻² | 2.2 percent |
| 0.33 | 43 MHz | 0.099 | +22 kHz | (2.41 ± 0.12) × 10⁻² | 2.8 percent |
| 0.67 | 49 MHz | 0.086 | +37 kHz | (3.02 ± 0.17) × 10⁻² | 3.6 percent |
| 1 | 55 MHz | 0.076 | +51 kHz | (4.19 ± 0.23) × 10⁻² | 4.3 percent |
<!-- end direction -->

*Table V12.3. The cloud of the D1 line with the pump at the clock field, <!--v:way_count-->4,400<!--/v--> trajectories at each point. The part 0 is the end of the search and the part 1 the moved optimum of one atom.*

⟨n⟩ is lowest at the end of the search and <!--v:way_factor-->1.9<!--/v--> times higher at the other end of the way. The pump thus does not lead the cloud to a larger detuning. The narrow resonance must still meet the red sideband of atoms at many distances from the axis, and a weaker probe cools them more slowly.

## D. The noise of the map

A trajectory spends most of the time in the ground level and is hot for a short while after a photon has heated it. Its ⟨n⟩ at one time therefore fluctuates strongly. The map and the search rank their points by the mean of ⟨n⟩ between 7 and 10 ms, whose standard error is <!--v:window_sem-->0.6<!--/v--> times that of ⟨n⟩ after 10 ms. The cloud still cools a little in this interval. The mean over the points of the map is <!--v:window_bias-->1.07<!--/v--> times that of ⟨n⟩ after 10 ms, so that the ranking follows the quantity of Table 12.3.

The rounding of the computer grows along a trajectory. A repeated run of the same 700 trajectories changed the number of photons in about 7 percent of them after 10 ms. The mean ⟨n⟩ then moves by a small fraction of its standard error. The comparisons of this chapter follow the same atoms with the same random numbers, and their errors come from the differences that the runs show.

## Reproduction

```bash
cd chapters/12_pump_laser
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10 and 11
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A part is read back by its name alone, so that the folder must be deleted after a change of `config.py` or of a setting. A stage runs alone by its name, and for one line as `python run.py final:D1`.
