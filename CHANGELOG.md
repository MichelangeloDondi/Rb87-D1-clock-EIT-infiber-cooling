# Changelog

## 0.2.2 (2026-12-08)

Chapters 9 and 10 recomputed with two descriptions of the radial motion; their results in 0.2.0 and 0.2.1 are superseded.

* The bound states of a lattice site carry a fixed sign, set by their value or slope at the center of the site, which is smooth in
  the depth. Chapter 9 adds the generators of sites of different depth level by level, and its result had depended on the arbitrary
  signs of the diagonalization, so that it differed between platforms. Chapters 1 to 8 do not mix sites and are unchanged.
* Chapter 9 describes the radial motion quasi-statically: each atom follows its classical orbit, and its ⟨n⟩ relaxes at every instant
  as that of an atom at rest at its present radius would. Searched again, the cloud reaches ⟨n⟩ = 0.021 after 10 ms.
* Chapter 10 follows each atom as a quantum trajectory along its orbit, with the transverse recoil of the spontaneous photons. The
  trajectories reproduce the master equation for atoms at rest; at the optimum of chapter 9 they give ⟨n⟩ = (1.444 ± 0.045) × 10⁻²
  after 10 ms, which the quasi-static description overestimates by 47 percent. Every neighboring setting in a search from there raises
  ⟨n⟩, so that the optimum of chapter 9 is kept, where 10⁵ trajectories give ⟨n⟩ = (1.454 ± 0.029) × 10⁻² after 10 ms.
* The stationary ⟨n⟩ of a cloud uses the radial distribution of its own start.
* Where the light is weak, at the edge of the beam with a weak probe, the stationary state of a site relaxes in about a second, and its
  inverse iterations continue at a shift of that time scale to the precision of their solves. The map of chapter 9 is complete, and the
  check of every map requires both of its values at every point.
* Every optimum table gives the acousto-optic shift f_A with the drive frequency |f_A|/2 and the diffraction order of the double pass,
  states when the back-reflection R sits at its bound of 0.5, and marks the settings that a chapter holds at the values of the previous
  one. A figure in the README follows the optimal settings from chapter to chapter.
* The level schemes give one color to each of the four tones, the settings of the modulators, the population of every sublevel after
  10 ms, and for every transition its line strength, Rabi frequency, detuning and saturation parameter; the cuts carry the transition
  frequency and the hyperfine splitting to the digits of the literature, and the enlarged panels draw the arrows of the tones.
* Chapters 11, the elliptical polarization of the cooling light, and 12, the initial internal state and its optical pumping, are added
  to the plan of the study, and the later chapters are renumbered.
* Images of the light guided in the hollow core, and a tool that removes interference fringes from camera images by a Fourier notch
  filter ([`tools/fringe_filter.py`](tools/fringe_filter.py)).
* The fiber core diameter is 49 µm, from the manufacturer's image of the cross section; the attributions of the applications are made precise.

## 0.2.1 (2026-12-07)

Corrections to the pages and the code of 0.2.0; no stored optimum changes.

* The README lists every chapter from 0 to 10 with its folder, reports the frozen cloud (chapter 8) and the cloud with radial motion
  (chapter 9) side by side with their ground-state fractions and exclusions, adds chapter 10 to the table of results, and states the
  loading sequence as the one the model assumes: trapping in the lattice is demonstrated, the transport into the hollow core is under
  test.
* The scans in the two-photon detuning are labeled as scans along the search coordinates, in which the optical powers change, and the
  shielding estimate as computed with the tones following the field.
* The fiber face under the microscope and the alignment of the fluorescence readout have their own sections.
* Chapter 10 combines its orbits over the atoms still trapped, as chapters 8 and 9 do; the Krylov propagation handles a space that
  closes early; the loading estimate uses the mode radius it is given; the summary figure takes its open squares from the stored
  evaluations of the previous settings.
* The continuous integration runs every test and every check.

## 0.2.0 (2026-12-07)

The three-dimensional cloud, Part III, for the default initial temperature, 200/30 µK.

* Chapter 8: the cloud frozen at its thermal radial positions, each atom in the site and the light of its local intensity; the
  optimum places the narrow resonance for the atoms away from the axis.
* Chapter 9: the radial motion, each radial energy averaged over the region of the core it reaches.
* Chapter 10: quantum trajectories of single atoms, which reproduce the master equation of chapter 9 and give the radial heating
  by the transverse recoil of the scattered photons.
* The colder and hotter initial temperatures of chapters 8 to 10 are computed with the same code and will follow.

## 0.1.0 (2026-12-07)

The theory and the single atom on the fiber axis, Parts I and II.

* Chapter 0: EIT cooling in the dressed-state picture, the Lamb–Dicke condition and why the radial motion is not cooled.
* Chapters 1 and 2: the three-level model with the master equation, and the bound states of the lattice site.
* Chapters 3 to 7: the sixteen sublevels of the D1 line, the four tones of one laser with an electro-optic and an acousto-optic
  modulator, the Zeeman and Stark shifts diagonalized together, the second coherent Λ system with the magnetic field as a setting, and
  the interference through F′ = 1. Each chapter re-optimizes the settings and reports the Fano profile of its dark state; chapters 6 and
  7 report the cooling against the axial and transverse field and averaged over field noise.
* Every number on a page is generated from the stored results, and `run_checks.py` verifies the pages, the figures and the results.

Open questions are listed under Known limitations in the README.
