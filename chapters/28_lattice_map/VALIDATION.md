# Chapter 28 validation

<!-- begin nav -->
[← 27. Dark states and standing waves](../27_dark_states/README.md) · [28. Wavelength and power of the lattice](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [29. Magnetic noise and lattice polarization →](../29_field_noise/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [The photons of the lattice](#the-photons-of-the-lattice) · [The map](#the-map) · [Reproduction](#reproduction)
<!-- end contents -->

## The photons of the lattice

[`core/test_lattice_photons.py`](../../core/test_lattice_photons.py) follows 4,000 atoms at rest without cooling light and compares them with closed forms. The number of the photons agrees within three standard errors. The axial occupation that a photon adds agrees with Eq. (A3) within 15 percent, and the radial energy with three fifths of the recoil energy within 5 percent. Atoms that scatter through the spin alone move between the sublevels as the Markov chain of Eq. (A2) does.

The rate that Fig. 28.1b raises is the one variable of that figure. A thousand times the photons of the lattice still leave most of the light at the atoms to the cooling beams, which scatter some <!--v:cooling_photons-->20<!--/v--> photons per atom in 10 ms.

## The map

The clouds take 24 radii within the cut and steps of 4 µs. The other chapters take 40 radii and steps of 2 µs. For the same atoms in the lattice of the study this changes ⟨n⟩ of the design to build now from <!--v:coarse_d2_tone-->0.026<!--/v--> to <!--v:fine_d2_tone-->0.026<!--/v-->. That of the stretched pair on the D2 line changes from <!--v:coarse_d2_stretched-->0.011<!--/v--> to <!--v:fine_d2_stretched-->0.012<!--/v-->. The statistical errors are about 5 percent. Independent clouds of the stretched pair on the D2 line scatter by about 10 percent, since a few hot atoms carry much of its ⟨n⟩. The surfaces of the maps are smooth functions of the wavelength and of the logarithm of the power, fitted to the lattices computed within their errors.

The settings between the eight searched lattices are not optimal, so that the map gives an upper limit of ⟨n⟩ there. In <!--v:near_better-->38 percent<!--/v--> of the lattices the settings of the nearest searched lattice are the better ones. At 1064 nm no cloud of the map lies significantly above those that [chapter 16](../16_light_powers/README.md) and [chapter 17](../17_stretched_pair/README.md) searched at the same power.

## Reproduction

```bash
cd chapters/28_lattice_map
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 10, 13, 17 and 22
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. `START_UK=400/60 python run.py anchors lattices` computes the map from another initial temperature.
