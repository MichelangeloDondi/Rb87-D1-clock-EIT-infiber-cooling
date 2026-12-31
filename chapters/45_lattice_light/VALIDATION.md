# Chapter 45 validation

<!-- begin nav -->
[← 44. Tripods and double EIT](../44_tripods/README.md) · [45. Raman pulses with the light of the lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [46. Cesium in the same lattice →](../46_cesium/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The strength of the transition](#a-the-strength-of-the-transition) · [B. The atoms of n = 0](#b-the-atoms-of-n--0) · [C. The sweep](#c-the-sweep) · [D. The turned lattice](#d-the-turned-lattice) · [E. The sweeps in a whole run](#e-the-sweeps-in-a-whole-run) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The strength of the transition

The program takes κ from the light shift of every sublevel, with the hyperfine structure of both lines and with the terms that rotate against the light. It finds <!--v:kappa_five-->0.02087<!--/v-->. The two D lines with their fine structure alone give <!--v:kappa_closed-->0.02065<!--/v-->.

The whole Hamiltonian of 5S₁/₂ in the light of two turned beams places |1,−1⟩ and |2,−2⟩ 2.69 nm apart at 45°, against 2.65 nm from Eq. (45.4).

The Hamiltonian of the ground level with its hyperfine structure gives the elements of Eq. (A45.7). In a field of 3 G across the fiber it moves |1,−1⟩ → |2,−2⟩ by <!--v:across_whole-->6.2<!--/v--> kHz for C = 0.8, and Eq. (A45.8) by <!--v:across_formula-->6.3<!--/v--> kHz.

## B. The atoms of n = 0

An atom crosses from one radius of the model to the next at once, and the strength of the pulse jumps with it. These jumps excite the carrier. With 64 radii a sweep of 2 ms at 10 mW moves 2.2 × 10⁻⁴ of the atoms in n = 0, with 128 radii 6.5 × 10⁻⁵ and with 256 radii 1.4 × 10⁻⁵. The number falls with the square of the distance between the radii, so that it belongs to the model. The page therefore gives an upper limit.

The atoms in n = 1 do not depend on the radii. Their share is 22.3, 22.4 and 22.3 percent.

## C. The sweep

For an atom at rest the steps of the pulse move the share of Eq. (A45.3),

```math
P = 1 - \exp\left(-\frac{\pi \Omega_\mathrm{s}^2}{2 \alpha}\right),
```

within 0.1 percent.

A second program follows an atom of two levels on classical orbits across the core. It shares only the starting points of the cloud with the first one. For 10 mW in 2 ms it finds <!--v:route_10-->22.9<!--/v--> percent of n = 1, compared with <!--v:known_10-->22.4<!--/v--> percent. For 20 and 100 mW in 1 ms it finds <!--v:route_20-->23.7<!--/v--> and <!--v:route_100-->49.4<!--/v--> percent, compared with <!--v:known_20-->23.1<!--/v--> and <!--v:known_100-->51.6<!--/v--> percent.

With the modulator in a lattice beam (Fig. 45.6b) the atoms near the axis are also shifted by the ellipse. The second program finds <!--v:route_red-->23.4<!--/v--> percent of n = 1 on the red side and <!--v:route_blue-->23.8<!--/v--> percent of n = 0 on the blue side. The first one finds <!--v:known_red-->23.5<!--/v--> and <!--v:known_blue-->23.5<!--/v--> percent.

## D. The turned lattice

With parallel polarizations the clouds of Fig. 45.5c repeat the values of [chapter 14](../14_polarization/README.md) within their standard errors.

## E. The sweeps in a whole run

The program [`experiment.py`](../../experiment.py) uses the modulator in a lattice beam to count atoms that it has carried into the core and cooled. The elliptical light of the lattice acts during the cooling as well. The counts N<sub>r</sub>, N<sub>b</sub> and N₀ after a sweep on the red and on the blue side and without a sweep give

```math
\langle n\rangle = \frac{N_\mathrm{r} - N_0}{N_\mathrm{b} - N_\mathrm{r}}.
```

In light of 20 dB this gives <!--v:run_read_20-->0.039 ± 0.002<!--/v--> for a cloud with ⟨n⟩ = <!--v:run_n_20-->0.045 ± 0.002<!--/v-->. At 15 dB the two values are <!--v:run_read_15-->0.045 ± 0.002<!--/v--> and <!--v:run_n_15-->0.049 ± 0.002<!--/v-->, and at 10 dB <!--v:run_read_10-->0.068 ± 0.003<!--/v--> and <!--v:run_n_10-->0.086 ± 0.002<!--/v-->. The atoms of one run share its field and the polarization of its light, so that the errors come from whole runs drawn again.

The counts read too low because the hotter atoms are more often in other sublevels and farther from the axis. A factor from the model corrects this. The file `results/calibration.json` holds the axial levels of <!--v:run_clouds-->24<!--/v--> clouds at every distance from the axis, each cooled in an apparatus of its own as in [chapter 24](../24_tolerances/README.md#unmeasured-properties-of-the-apparatus). The same analysis of their counts gives a reading for each. The ratio of ⟨n⟩ to this reading rises with the impurity of the light. At the extinction ratio E in dB it is <!--v:run_line-->1.09 + 1.6<!--/v--> × 10<sup>−E/10</sup>. The clouds scatter about this line by <!--v:run_spread-->6<!--/v--> percent. The factors <!--v:run_factor_20-->1.11<!--/v-->, <!--v:run_factor_15-->1.14<!--/v--> and <!--v:run_factor_10-->1.25<!--/v--> turn the readings into <!--v:run_true_20-->0.043 ± 0.002<!--/v-->, <!--v:run_true_15-->0.052 ± 0.003<!--/v--> and <!--v:run_true_10-->0.085 ± 0.004<!--/v-->. The whole runs took no part in the line and therefore test it. With one atom in a site two further runs give corrected readings that are <!--v:run_off_20-->16 ± 7<!--/v--> percent too high at 20 dB and <!--v:run_off_10-->10 ± 5<!--/v--> percent at 10 dB. The factor is therefore uncertain by about 15 percent, more than the scatter about the line.

The program leaves out the collisions between the end of the cooling and the counts. In an estimate with <!--v:run_partners-->1.4<!--/v--> partners they raise the slope of the readings from <!--v:run_slope-->28<!--/v--> to <!--v:run_slope_hit-->41<!--/v--> quanta per second. The straight line through the readings at once and after the wait removes them as well, within <!--v:run_hit-->1<!--/v--> percent of ⟨n⟩.

[Testing the simulation](../../docs/TESTING.md#simulation-of-the-experiment) shows these runs. `python run.py quarter` searches the light for them, and `python run.py experiment` computes them in two hours with eight processes. It takes 1.5 GB of memory for each process.

## Reproduction

```bash
cd chapters/45_lattice_light
python run.py                       # results/*.json
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```
