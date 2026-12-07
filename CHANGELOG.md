# Changelog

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
