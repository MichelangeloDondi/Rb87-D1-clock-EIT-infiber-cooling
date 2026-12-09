# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

[![tests](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml/badge.svg)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/actions/workflows/tests.yml) [![release](https://img.shields.io/github/v/release/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling)](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue) [![license: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

This study designs electromagnetically induced transparency (EIT) cooling of ⁸⁷Rb atoms in a 1064 nm lattice inside a hollow-core fiber, on the D1 line between the clock states |F = 1, m_F = −1⟩ and |F = 2, m_F = +1⟩. One laser and two modulators make every tone, and each chapter refines the model, from a three-level atom to the full D1 structure of a thermal cloud, and optimizes the settings again.

![EIT cooling of an atom in a fiber lattice](images/concept.png)

*__Fig. 1. EIT cooling of an atom in the fiber lattice.__ (a) The control (+z, σ⁻), the probe (−z, σ⁺) and the field B in the fiber lattice. (b) The excitation spectrum at the optimum of chapter <!--v:concept_chapter-->7<!--/v-->: a dark carrier, and a narrow peak on the red sideband. (c) The mean axial occupation ⟨n⟩ there, from the default initial temperature, 200 µK radially and 30 µK axially. The dashed line is its stationary value.*

## Results

* **One atom on the fiber axis** ([chapter <!--v:concept_chapter-->7<!--/v-->](07_f1_interference/README.md)): ⟨n⟩ falls from <!--v:concept_nstart-->1.68<!--/v--> to <!--v:concept_n10-->5.2 × 10⁻³<!--/v--> in 10 ms, with <!--v:concept_clock-->83<!--/v--> percent of the atoms in the clock pair.
* **Two field configurations** along the fiber, a choice of engineering ([Design choices](DESIGN.md#two-field-configurations)). Near zero field, at <!--v:track_B_low-->52<!--/v--> to <!--v:track_B_high-->59<!--/v--> mG, not at the 3.23 G clock field, a second Λ system cools as well and ⟨n⟩ is lowest, but <!--v:noise_clause-->a quasi-static field noise of 14 mG rms along each axis, at fixed laser frequencies, doubles ⟨n⟩<!--/v-->. At <!--v:hf_B-->+30.0 G<!--/v-->, the Zeeman shifts let the cooling tones empty the sublevels into which the atoms leak. There ⟨n⟩ = <!--v:hf_n10-->8.2 × 10⁻³<!--/v-->, <!--v:hf_factor-->1.58<!--/v--> times higher, and it rises by 10 percent only when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G. With the tones held, this configuration is the better choice above about <!--v:hf_cross-->17<!--/v--> mG rms of field noise along the fiber.
* **A thermal cloud** at 200 µK radially and 30 µK axially, as quantum trajectories on radial orbits ([chapter 10](10_trajectories/README.md)): ⟨n⟩ = <!--v:c10_n10-->(1.817 ± 0.033) × 10⁻²<!--/v--> for the atoms trapped after 10 ms, with <!--v:c10_clock-->86<!--/v--> percent in the clock pair. The error is statistical, and the numerical tests resolve changes of about <!--v:c10_num-->7<!--/v--> percent. The model keeps the <!--v:c9_kept-->51.7<!--/v--> percent of the thermal distribution that stays bound in the inner core, and <!--v:c10_trapped-->97.9<!--/v--> percent of them are still trapped after 10 ms ([which atoms](docs/LIMITATIONS.md#the-cloud-of-chapters-8-to-10)).

**Status.** Atoms are trapped in the lattice, and their transport into the core is under test. The first measurement, the axial trap frequency, tests the size of the guided mode, the strongest assumption ([From prediction to measurement](docs/MEASUREMENT.md)).

## The refinements, chapter by chapter

Each chapter adds one refinement to the model and optimizes the settings again (Table 1).

<!-- begin chapters -->
| chapter | what it adds | ⟨n⟩ after 10 ms | P₀ | status |
|---|---|---|---|---|
| [0. EIT cooling theory](00_theory/README.md) | closed forms of EIT cooling |  |  | theory |
| [1. Three-level model](01_three_level/README.md) | three-level atom, master equation | 1.0 × 10⁻⁴ | 0.9999 | optimized |
| [2. Lattice-site motion](02_lattice_motion/README.md) | bound states of the lattice site | 8.3 × 10⁻⁴ | 0.9994 | optimized |
| [3. D1 manifold](03_d1_manifold/README.md) | sixteen D1 sublevels | 1.7 × 10⁻³ | 0.9987 | optimized |
| [4. Single-laser tone generation](04_eom_aom/README.md) | one laser and two modulators | 3.3 × 10⁻² | 0.9778 | optimized |
| [5. Zeeman and Stark shifts](05_stark_zeeman/README.md) | Zeeman and Stark shifts | 2.5 × 10⁻² | 0.9823 | optimized |
| [6. Second dark resonance](06_second_dark_state/README.md) | second dark resonance, field as a setting | 5.0 × 10⁻³ | 0.9955 | optimized |
| [7. F′ = 1 interference](07_f1_interference/README.md) | coherent paths through F′ = 1 | 5.2 × 10⁻³ | 0.9953 | optimized |
| [8. Frozen three-dimensional cloud](08_cloud/README.md) | thermal cloud, frozen | 1.0 × 10⁻¹ | 0.9285 | optimized |
| [9. Radial motion](09_radial_motion/README.md) | radial orbits | 2.9 × 10⁻² | 0.9787 | optimized |
| [10. Quantum trajectories](10_trajectories/README.md) | quantum trajectories with photon recoil | (1.817 ± 0.033) × 10⁻² | 0.9846 | optimized |
| Transverse stretched Λ system | field across the fiber, stretched states, acousto-optic tones only | | | planned |
| Flat profile of one 795 nm beam | forward or backward cooling beam flat | | | planned |
| Fiber with a 10 µm mode | smaller mode at 500 mW per lattice beam | | | planned |
| Flat profiles of both 795 nm beams | both cooling beams flat | | | planned |
| Flat lattice | 1064 nm lattice flat as well | | | planned |
| Degenerate Raman sideband cooling | Raman transitions between Zeeman sublevels | | | planned |
| Anti-trapped excited state | excited sublevels in their repulsive potential | | | planned |
| Optical pumping with the cooling | preparation of \|1,−1⟩ optimized with the cooling | | | planned |
| Elliptical polarization | opposite circular polarization in each beam | | | planned |
| Interference of the decay channels | decays of \|2′⟩ and \|1′⟩ into one sublevel | | | planned |
| Radial cooling with LP11 and LP21 | higher-order modes of the fiber | | | planned |
<!-- end chapters -->

*Table 1. The chapters, done and planned. ⟨n⟩ after 10 ms from the default initial temperature at the optimum of each chapter, and P₀, the population of the axial ground level there. Up to chapter 7 one atom sits on the fiber axis. Chapters 8 to 10 give means over the cloud, chapter 10 with its standard error and at the settings of chapter 9, which its search kept.*

![⟨n⟩ after 10 ms through the chapters](images/headline.png)

*__Fig. 2. What each refinement costs, and what optimizing again recovers.__ ⟨n⟩ after 10 ms from the default initial temperature at the optimum of each chapter (filled circles) and at the optimum of the previous chapter in the model of the chapter (open squares). The arrow and its factor give the gain from optimizing again, and the step from a filled circle to the next open square the cost of the refinement at fixed settings.*

The settings of each optimum and the cloud in three descriptions: [The optimum through the chapters](docs/CHAPTERS.md). New readers begin with [`START_HERE.md`](START_HERE.md).

## Apparatus

The atoms are cooled in a magneto-optical trap and a molasses, loaded into the 1064 nm lattice above the fiber tip and carried by the moving lattice into the hollow core. The author operates this apparatus and built the microscope that images the end face of the fiber for the alignment of the launch.

![The loading of the atoms into the fiber and the path of the cooling light](images/setup.png)

*__Fig. 3. The loading of the atoms into the fiber and the path of the cooling light.__ (a) The molasses (radius 1.5 mm) above the fiber tip and the lattice beams (shaded cone, 1/e² radius w(z)) along which the moving lattice carries the atoms into the core, to scale. (b) The 795 nm light. The forward beam carries the carrier and the upper sideband of a fiber electro-optic modulator. After a double pass through an acousto-optic modulator and a quarter-wave plate, a fraction R of its power returns. (c) The fiber cross section to scale, with the 1/e² diameter of the mode that the model assumes (dashed).*

![The fiber face under the microscope, beside the manufacturer's cross section](images/apparatus/fiber_face.png)

*__Fig. 4. The fiber face, by the manufacturer and under the author's microscope.__ (a) The cross section by M. Popenda (GLOphotonics). (b) The end face under the microscope that the author built for this apparatus, at the scale of (a), set by the 158 µm radius of the cladding. (c) The core, lit by LED light coupled into the far end of the fiber at about 20°, which shows the negative-curvature contour of the core and the kagome cells, with fringes of this imaging arrangement. The circle inscribed in the core is (49 ± 1) µm in diameter. Images (b, c): M. Dondi.*

<p><img src="images/apparatus/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, with the kagome cells lit around it, in the false colors of the camera" width="45%"> <img src="images/apparatus/guided_mode_closeup.jpg" alt="A closer image of the 1064 nm light guided in the core" width="45%"></p>

*__Fig. 5. 1064 nm light guided in the hollow core.__ The end face under the same microscope. Left, with the kagome region lit around the core, the brightest part in the false colors of the camera. Right, a closer image. A Fourier notch filter suppresses the fringes of a reflecting surface in the imaging path ([before and after](docs/APPARATUS.md#the-images-of-the-guided-light)). The profile at 795 nm has not been measured. Images: M. Dondi.*

<img src="images/apparatus/mot_chamber_viewport.jpg" alt="The magneto-optical trap in the vacuum chamber, seen through a viewport" width="340">

*__Fig. 6. The magneto-optical trap, through a viewport of the vacuum chamber.__ The photograph shows the ⁸⁷Rb fluorescence in the chamber and the magneto-optical trap (MOT), light scattered on the viewports, and the back-reflection mirror, which is the large bright spot above the MOT. The author operates this MOT, from which the atoms are loaded into the lattice. Image: M. Dondi.*

The lattice, the loading and the guided mode that the model assumes, the strongest assumption of the study, are described in [The apparatus and the guided mode](docs/APPARATUS.md).

## The model, its limits and its reproduction

* **The model:** [Approximations and initial temperatures](docs/APPROXIMATIONS.md), and the [Design choices](DESIGN.md) behind the settings.
* **Limitations:** [Known limitations](docs/LIMITATIONS.md), with the effect of each where it has been computed.
* **Measurements:** [From prediction to measurement](docs/MEASUREMENT.md), the measurement that tests each prediction.
* **Applications:** [Cold atoms in a hollow-core fiber](docs/APPLICATIONS.md), and what axial ground-state cooling gives them.
* **Reproduction:** `.venv/bin/python run_checks.py` runs every check, and [Reproduction](docs/REPRODUCTION.md) gives the commands, run times and memory of each chapter.
* **Index:** [`INDEX.md`](INDEX.md) lists every page, figure and table.

## Author

Michelangelo Dondi, PhD candidate in experimental cold-atom physics at the University of Bologna (EU project CRYST³), working on transporting and cooling cold ⁸⁷Rb atoms in hollow-core fibers.

This repository was developed with the assistance of Claude Code for coding, documentation and workflow support. The modeling and the scientific decisions are my own.

## Acknowledgments

I thank Francesco Minardi for PhD supervision and scientific discussions.

## Citation

Cite the version used, through [`CITATION.cff`](CITATION.cff) or the [releases](https://github.com/MichelangeloDondi/Rb87-D1-clock-EIT-infiber-cooling/releases). [`CHANGELOG.md`](CHANGELOG.md) lists what each version contains.

michelangelo.dondi@unibo.it · [ORCID 0009-0006-9050-2881](https://orcid.org/0009-0006-9050-2881)

## License

MIT, see [`LICENSE`](LICENSE).
