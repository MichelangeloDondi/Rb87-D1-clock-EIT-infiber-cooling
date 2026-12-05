# EIT cooling of ⁸⁷Rb on the D1 clock transition in a hollow-core fiber

This repository models electromagnetically induced transparency (EIT) cooling of the axial motion of ⁸⁷Rb atoms held in a 1064 nm optical lattice inside a hollow-core fiber. The cooling runs on the D1 line, on the Λ system formed by the clock states |F = 1, m = −1⟩ and |F = 2, m = +1⟩ of 5S₁/₂ and the state |F′ = 2, m′ = 0⟩ of 5P₁/₂. The figure of merit is the mean axial occupation ⟨n⟩, after 10 ms of cooling from a thermal start and in the stationary state.

Each chapter adds one refinement of the model, places the settings again with that model, and shows how the best configuration and its ⟨n⟩ move.

## Chapters

| chapter | folder | question |
|---|---|---|
| 1 | [`01_three_level`](01_three_level/README.md) | What do the closed forms of EIT cooling predict for a three-level atom with a harmonic axial motion, where do they hold, and which settings give the lowest ⟨n⟩? |
| 2 | `02_eom_aom` | How do one laser, a fiber electro-optic modulator and a 200 MHz acousto-optic modulator double-passed in second order tie the frequencies and powers of the control and the probe together, and which repumpers come with them? |
| 3 | `03_d1_manifold` | How do the sixteen sublevels of the D1 line, driven by these four tones, move the optimum, without Zeeman and Stark shifts and with the dark state through \|2′,0⟩ alone? |
| 4 | `04_stark_zeeman` | What do the Zeeman shifts and the trap's Stark shifts, diagonalized together with the hyperfine structure, change? |
| 5 | `05_second_dark_state` | What changes when the dark state through \|2′,1⟩ joins the one through \|2′,0⟩? |
| 6 | `06_leakage` | Where does the atom leave the clock pair, how do the repumpers bring it back, and what do the dark states through \|1′,0⟩ and \|1′,1⟩ add? |
| 7 | `07_frozen_cloud` | What does a cloud at 200 µK radial and 30 µK axial reach when its atoms sit at fixed radii across the LP01 profiles of the trap and the 795 nm light? |
| 8 | `08_semiclassical_monte_carlo` | What changes when the atoms move radially through these profiles, with quantum internal and axial dynamics? |
| 9 | `09_quantum_monte_carlo` | What changes when each spontaneous emission gives the quantum jump, the axial kick and the radial recoil together? |
| 10 | `10_two_tone_aom` | Can a second radio-frequency tone on the acousto-optic modulator compensate the radial spread of the light shift? |
| 11 | `11_second_eom_sideband` | What does the other first-order sideband of the electro-optic modulator add? |
| 12 | `12_lp02_trap` | What does a 1064 nm trap in the LP02 mode change? |
| 13 | `13_trap_scattering` | What do the photons scattered from the trapping light cost? |
| 14 | `14_trap_wavelength` | What does a trap at 820 to 900 nm, where cheap lasers of several watts exist, change? |

## Notation

Angular frequencies are written as ω, Ω, Γ, Δ and δ and quoted as ω/2π. Each symbol keeps one meaning in every chapter. In the level schemes, the color of an arrow names the sideband of the electro-optic modulator its tone comes from (the carrier blue, the first upper sideband green), a solid arrow is the forward beam and a dashed one the backward beam, and the excited sublevels of the interference are red.

| symbol | meaning |
|---|---|
| \|g₁⟩, \|g₂⟩, \|e⟩ | the clock states \|F = 1, m = −1⟩ and \|F = 2, m = +1⟩, and the excited state \|F′ = 2, m′ = 0⟩ |
| Γ | natural linewidth of 5P₁/₂, Γ/2π = 5.75 MHz |
| Ω_c, Ω_p, Ω | Rabi frequencies of the control (on \|g₂⟩ → \|e⟩) and the probe (on \|g₁⟩ → \|e⟩), and Ω² = Ω_c² + Ω_p² |
| r | probe ratio Ω_p/Ω_c |
| Δ | detuning of the control from \|g₂⟩ → \|e⟩, positive above resonance |
| δ | two-photon detuning: the detuning of the probe less that of the control |
| p | placement Ω²/[4ω_z(Δ + ω_z)]; p = 1 puts the narrow resonance on the red sideband |
| ω_z | axial trap frequency |
| η | Lamb–Dicke parameter of one 795 nm photon along the fiber axis |
| a, a† | annihilation and creation operators of the axial motion |
| ⟨n⟩ | mean axial occupation |
| N | number of axial levels kept |
| δ₊, γ₊ | light shift and width of the narrow dressed state |
| A₋, A₊, W | cooling and heating rates of the closed forms, and the relaxation rate W = A₋ − A₊ |
| b₁, b₂ | branching ratios of the decay of \|e⟩ into \|g₁⟩ and \|g₂⟩ in the three-level model |
| U | ground-state depth of the lattice at an antinode on the axis |

## Reproduction

The code needs Python 3.12 and the packages in [`requirements.txt`](requirements.txt).

```bash
python3.12 -m venv .venv
```

```bash
.venv/bin/pip install -r requirements.txt
```

```bash
.venv/bin/python run_checks.py
```

[`run_checks.py`](run_checks.py) runs the tests of the shared code in [`core/`](core/) and the checks of every chapter, one line per check. Each chapter holds `model.py` (its model), `run.py` (which computes the results and writes them to `results/`), `plots.py` (which draws the figures from those files) and `checks.py`. The shared code is

| module | content |
|---|---|
| [`core/constants.py`](core/constants.py) | physical constants and the atomic data, with their sources |
| [`core/structure.py`](core/structure.py) | the sublevels of 5S₁/₂ and 5P₁/₂: hyperfine, Zeeman and trap Stark terms diagonalized together, and their dipole matrix elements |
| [`core/trap.py`](core/trap.py) | the LP01 mode, the lattice depth, the axial frequency and the Lamb–Dicke parameter, and the Rabi frequency of a guided beam |
| [`core/oscillator.py`](core/oscillator.py) | the axial oscillator and the exact recoil operator |
| [`core/lindblad.py`](core/lindblad.py) | a matrix-free solver of the master equation: stationary state and time evolution |
| [`core/level_scheme.py`](core/level_scheme.py) | the drawing of level schemes, which refuses a drawing that breaks a rule |
| [`core/style.py`](core/style.py) | the figure style, which refuses a figure that breaks a rule |

## License

MIT, see [`LICENSE`](LICENSE).
