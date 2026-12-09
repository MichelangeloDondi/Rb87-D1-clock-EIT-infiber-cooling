# Index

Where to find each result of the study: the chapters with their pages, the pages that answer common questions, every figure and table with the first sentence of its caption, and every heading of the chapter pages. The lists are generated from the pages by [`core/pages.py`](core/pages.py) and checked by [`core/test_index.py`](core/test_index.py).

## Chapters and pages

<!-- begin chapters -->
- [0. EIT cooling theory](00_theory/README.md): [model](00_theory/details/MODEL.md) · [dark and dressed states](00_theory/details/DRESSED_STATES.md) · [motional coupling](00_theory/details/MOTION.md) · [cooling rates, limit and dynamics](00_theory/details/RATES.md) · [validation](00_theory/details/VALIDATION.md)
- [1. Three-level model](01_three_level/README.md): [model and parameters](01_three_level/details/MODEL.md) · [optimum, tolerances and initial temperatures](01_three_level/details/OPTIMUM.md) · [closed forms against the master equation](01_three_level/details/BENCHMARK.md) · [Fano profile](01_three_level/details/FANO.md) · [appendix](01_three_level/details/APPENDIX.md) · [validation](01_three_level/details/VALIDATION.md)
- [2. Lattice-site motion](02_lattice_motion/README.md): [model and parameters](02_lattice_motion/details/MODEL.md) · [optimum, tolerances and initial temperatures](02_lattice_motion/details/OPTIMUM.md) · [Fano profile](02_lattice_motion/details/FANO.md) · [anharmonic red sidebands](02_lattice_motion/details/SIDEBANDS.md) · [appendix](02_lattice_motion/details/APPENDIX.md) · [validation](02_lattice_motion/details/VALIDATION.md)
- [3. D1 manifold](03_d1_manifold/README.md): [model and parameters](03_d1_manifold/details/MODEL.md) · [optimum, tolerances and initial temperatures](03_d1_manifold/details/OPTIMUM.md) · [Fano profile](03_d1_manifold/details/FANO.md) · [appendix](03_d1_manifold/details/APPENDIX.md) · [validation](03_d1_manifold/details/VALIDATION.md)
- [4. Single-laser tone generation](04_eom_aom/README.md): [model and parameters](04_eom_aom/details/MODEL.md) · [optimum, tolerances and initial temperatures](04_eom_aom/details/OPTIMUM.md) · [Fano profile](04_eom_aom/details/FANO.md) · [appendix](04_eom_aom/details/APPENDIX.md) · [validation](04_eom_aom/details/VALIDATION.md)
- [5. Zeeman and Stark shifts](05_stark_zeeman/README.md): [model and parameters](05_stark_zeeman/details/MODEL.md) · [optimum, tolerances and initial temperatures](05_stark_zeeman/details/OPTIMUM.md) · [Fano profile](05_stark_zeeman/details/FANO.md) · [appendix](05_stark_zeeman/details/APPENDIX.md) · [validation](05_stark_zeeman/details/VALIDATION.md)
- [6. Second dark resonance](06_second_dark_state/README.md): [model and parameters](06_second_dark_state/details/MODEL.md) · [optimum, tolerances and initial temperatures](06_second_dark_state/details/OPTIMUM.md) · [Fano profile and the two Λ systems](06_second_dark_state/details/FANO.md) · [magnetic field](06_second_dark_state/details/FIELD.md) · [appendix](06_second_dark_state/details/APPENDIX.md) · [validation](06_second_dark_state/details/VALIDATION.md)
- [7. F′ = 1 interference](07_f1_interference/README.md): [model and parameters](07_f1_interference/details/MODEL.md) · [optimum, tolerances and initial temperatures](07_f1_interference/details/OPTIMUM.md) · [Fano profile and the two Λ systems](07_f1_interference/details/FANO.md) · [magnetic field](07_f1_interference/details/FIELD.md) · [appendix](07_f1_interference/details/APPENDIX.md) · [validation](07_f1_interference/details/VALIDATION.md)
- [8. Frozen three-dimensional cloud](08_cloud/README.md): [model and parameters](08_cloud/details/MODEL.md) · [optimum, tolerances and cooling dynamics](08_cloud/details/OPTIMUM.md) · [Fano profile](08_cloud/details/FANO.md) · [cooling across the core](08_cloud/details/SITES.md) · [appendix](08_cloud/details/APPENDIX.md) · [validation](08_cloud/details/VALIDATION.md)
- [9. Radial motion](09_radial_motion/README.md): [model and parameters](09_radial_motion/details/MODEL.md) · [optimum, tolerances and cooling dynamics](09_radial_motion/details/OPTIMUM.md) · [Fano profile](09_radial_motion/details/FANO.md) · [cooling along the orbits](09_radial_motion/details/ORBITS.md) · [appendix](09_radial_motion/details/APPENDIX.md) · [validation](09_radial_motion/details/VALIDATION.md)
- [10. Quantum trajectories](10_trajectories/README.md): [model and parameters](10_trajectories/details/MODEL.md) · [optimum, map and cooling beyond 10 ms](10_trajectories/details/OPTIMUM.md) · [the quasi-static description tested](10_trajectories/details/CHECK.md) · [Fano profile](10_trajectories/details/FANO.md) · [trajectories at the optimum](10_trajectories/details/TRAJECTORIES.md) · [appendix](10_trajectories/details/APPENDIX.md) · [validation](10_trajectories/details/VALIDATION.md)
<!-- end chapters -->

## Questions

<!-- begin questions -->
| question | chapters |
|---|---|
| Optimum settings | [1](01_three_level/details/OPTIMUM.md#optimum) · [2](02_lattice_motion/details/OPTIMUM.md#optimum) · [3](03_d1_manifold/details/OPTIMUM.md#optimum) · [4](04_eom_aom/details/OPTIMUM.md#optimum) · [5](05_stark_zeeman/details/OPTIMUM.md#optimum) · [6](06_second_dark_state/details/OPTIMUM.md#optimum) · [7](07_f1_interference/details/OPTIMUM.md#optimum) · [8](08_cloud/details/OPTIMUM.md#optimum) · [9](09_radial_motion/details/OPTIMUM.md#optimum) · [10](10_trajectories/details/OPTIMUM.md#optimum) |
| Rabi frequencies and detunings of every transition | [1](01_three_level/details/OPTIMUM.md#optimum) · [2](02_lattice_motion/details/OPTIMUM.md#optimum) · [3](03_d1_manifold/details/MODEL.md#level-scheme-and-transitions) · [4](04_eom_aom/details/MODEL.md#level-scheme-and-transitions) · [5](05_stark_zeeman/details/MODEL.md#level-scheme-and-transitions) · [6](06_second_dark_state/details/MODEL.md#level-scheme-and-transitions) · [7](07_f1_interference/details/MODEL.md#level-scheme-and-transitions) · [8](08_cloud/details/MODEL.md#level-scheme-and-transitions) · [9](09_radial_motion/details/MODEL.md#level-scheme-and-transitions) · [10](10_trajectories/details/MODEL.md#level-scheme-and-transitions) |
| Light shifts and scattering rates | [3](03_d1_manifold/details/MODEL.md#clock-state-light-shifts-and-scattering) · [4](04_eom_aom/details/MODEL.md#clock-state-light-shifts-and-scattering) · [5](05_stark_zeeman/details/MODEL.md#clock-state-light-shifts-and-scattering) · [6](06_second_dark_state/details/MODEL.md#clock-state-light-shifts-and-scattering) · [7](07_f1_interference/details/MODEL.md#clock-state-light-shifts-and-scattering) · [8](08_cloud/details/MODEL.md#clock-state-light-shifts-and-scattering) · [9](09_radial_motion/details/MODEL.md#clock-state-light-shifts-and-scattering) |
| Fano profile and the two Λ systems | [0](00_theory/details/VALIDATION.md#excitation-spectrum) · [1](01_three_level/details/FANO.md#fano-profile) · [2](02_lattice_motion/details/FANO.md#fano-profile) · [3](03_d1_manifold/details/FANO.md#fano-profile) · [4](04_eom_aom/details/FANO.md#fano-profile) · [5](05_stark_zeeman/details/FANO.md#fano-profile) · [6](06_second_dark_state/details/FANO.md#fano-profile) · [7](07_f1_interference/details/FANO.md#fano-profile) · [8](08_cloud/details/FANO.md#fano-profile) · [9](09_radial_motion/details/FANO.md#fano-profile) · [10](10_trajectories/details/FANO.md#fano-profile) |
| Magnetic field and field noise | [6](06_second_dark_state/details/FIELD.md#magnetic-field-robustness) · [7](07_f1_interference/details/FIELD.md#magnetic-field-robustness) |
| Initial temperatures and initial states | [1](01_three_level/details/OPTIMUM.md#initial-temperature) · [2](02_lattice_motion/details/OPTIMUM.md#initial-temperature) · [3](03_d1_manifold/details/OPTIMUM.md#initial-temperature) · [4](04_eom_aom/details/OPTIMUM.md#initial-temperature) · [5](05_stark_zeeman/details/OPTIMUM.md#initial-temperature) · [6](06_second_dark_state/details/OPTIMUM.md#initial-temperature) · [7](07_f1_interference/details/OPTIMUM.md#initial-temperature) · [8](08_cloud/details/OPTIMUM.md#cooling-dynamics) · [9](09_radial_motion/details/OPTIMUM.md#cooling-dynamics) · [approximations](README.md#approximations-and-initial-temperatures) |
| Convergence and numerical checks | [1](01_three_level/details/VALIDATION.md#axial-motion-truncation) · [2](02_lattice_motion/details/VALIDATION.md#axial-motion-truncation) · [3](03_d1_manifold/details/VALIDATION.md#axial-motion-truncation) · [4](04_eom_aom/details/VALIDATION.md#axial-motion-truncation) · [5](05_stark_zeeman/details/VALIDATION.md#axial-motion-truncation) · [6](06_second_dark_state/details/VALIDATION.md#axial-motion-truncation) · [7](07_f1_interference/details/VALIDATION.md#axial-motion-truncation) · [8](08_cloud/details/VALIDATION.md#axial-motion-truncation) · [9](09_radial_motion/details/VALIDATION.md#numerical-parameters) |
| Reproduction commands | [0](00_theory/details/VALIDATION.md#reproduction) · [1](01_three_level/details/VALIDATION.md#reproduction) · [2](02_lattice_motion/details/VALIDATION.md#reproduction) · [3](03_d1_manifold/details/VALIDATION.md#reproduction) · [4](04_eom_aom/details/VALIDATION.md#reproduction) · [5](05_stark_zeeman/details/VALIDATION.md#reproduction) · [6](06_second_dark_state/details/VALIDATION.md#reproduction) · [7](07_f1_interference/details/VALIDATION.md#reproduction) · [8](08_cloud/details/VALIDATION.md#reproduction) · [9](09_radial_motion/details/VALIDATION.md#reproduction) · [10](10_trajectories/details/VALIDATION.md#reproduction) · [all chapters](README.md#reproduction) |
| Apparatus parameters | [1](01_three_level/details/MODEL.md#parameters) · [2](02_lattice_motion/details/MODEL.md#parameters) · [3](03_d1_manifold/details/MODEL.md#parameters) · [4](04_eom_aom/details/MODEL.md#parameters) · [5](05_stark_zeeman/details/MODEL.md#parameters) · [6](06_second_dark_state/details/MODEL.md#parameters) · [7](07_f1_interference/details/MODEL.md#parameters) · [8](08_cloud/details/MODEL.md#parameters) · [9](09_radial_motion/details/MODEL.md#parameters) · [10](10_trajectories/details/MODEL.md#parameters) · [apparatus](README.md#apparatus) |
<!-- end questions -->

## Figures

<!-- begin figures -->
| figure | caption |
|---|---|
| [0.1](00_theory/README.md#0-eit-cooling-theory) | The excitation rate of an atom in \|g₁⟩ by a weak probe against the two-photon detuning δ, in units of S₀ = Ω_p²/Γ, at the settings of Table 0.1: the broad and the narrow resonance (a), and the motional sidebands (b). |
| [0.2](00_theory/README.md#0-eit-cooling-theory) | The light shift δ₊ of the narrow state (a) and the widths of the two dressed states (b) against the Rabi frequency, at Δ/2π = 250 MHz. |
| [0.3](00_theory/README.md#0-eit-cooling-theory) | The cooling and heating rates (a) and the stationary ⟨n⟩ (b) against Ω²/[4ω_z(Δ + ω_z)], and the stationary ⟨n⟩ and the ratio γ₊/ω_z at the cooling condition against the detuning (c). |
| [0.4](00_theory/README.md#0-eit-cooling-theory) | ⟨n⟩ against time from the three initial temperatures (a), and the populations P_n of the axial levels from the default one (b), from the rate equation at the settings of Table 0.1. |
| [1.1](01_three_level/README.md#1-three-level-model) | The three levels of the model and the two tones at the optimum, with the dipole factor, Rabi frequency, detuning and saturation parameter of each transition in the table below the scheme. |
| [1.2](01_three_level/README.md#1-three-level-model) | The closed forms (dashed) against the master equation at η = 0.110 (circles) and at η/10 (triangles): the stationary ⟨n⟩ (a) and the relaxation rate (b) against the probe ratio, and the stationary ⟨n⟩ against the detuning (c). |
| [1.3](01_three_level/README.md#1-three-level-model) | ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c at δ = 0, around the optimum (star). |
| [1.4](01_three_level/README.md#1-three-level-model) | ⟨n⟩ against time at the optimum, at the best settings with δ = 0 and from the closed forms at those settings (a), against a common change of the two powers (b) and against δ (c). |
| [1.5](01_three_level/README.md#1-three-level-model) | ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). |
| [1.6](01_three_level/README.md#1-three-level-model) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. |
| [2.1](02_lattice_motion/README.md#2-lattice-site-motion) | The red sideband of each axial level in the harmonic oscillator and in the lattice site, with the narrow resonance at the optima of chapters 1 and 2 (a), and the cooling rate per quantum that the narrow resonance gives each level of the site (b). |
| [2.2](02_lattice_motion/README.md#2-lattice-site-motion) | ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [2.3](02_lattice_motion/README.md#2-lattice-site-motion) | ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 1, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ (c). |
| [2.4](02_lattice_motion/README.md#2-lattice-site-motion) | ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). |
| [2.5](02_lattice_motion/README.md#2-lattice-site-motion) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. |
| [3.1](03_d1_manifold/README.md#3-d1-manifold) | The sixteen D1 sublevels and the four tones at the optimum, with the population of each sublevel after 10 ms. |
| [3.2](03_d1_manifold/README.md#3-d1-manifold) | ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [3.3](03_d1_manifold/README.md#3-d1-manifold) | ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 2, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). |
| [3.4](03_d1_manifold/README.md#3-d1-manifold) | ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). |
| [3.5](03_d1_manifold/README.md#3-d1-manifold) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. |
| [4.1](04_eom_aom/README.md#4-single-laser-tone-generation) | The sixteen D1 sublevels and the four tones of one laser at the optimum: the control and the F = 1 repumper in the forward beam (solid), the F = 2 repumper and the probe in the backward beam (dashed). |
| [4.2](04_eom_aom/README.md#4-single-laser-tone-generation) | ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [4.3](04_eom_aom/README.md#4-single-laser-tone-generation) | ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 3, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). |
| [4.4](04_eom_aom/README.md#4-single-laser-tone-generation) | ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). |
| [4.5](04_eom_aom/README.md#4-single-laser-tone-generation) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. |
| [5.1](05_stark_zeeman/README.md#5-zeeman-and-stark-shifts) | The sixteen D1 sublevels at the clock field and in the lattice light, with the four tones of one laser at the optimum. |
| [5.2](05_stark_zeeman/README.md#5-zeeman-and-stark-shifts) | ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [5.3](05_stark_zeeman/README.md#5-zeeman-and-stark-shifts) | ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 4, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). |
| [5.4](05_stark_zeeman/README.md#5-zeeman-and-stark-shifts) | ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). |
| [5.5](05_stark_zeeman/README.md#5-zeeman-and-stark-shifts) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. |
| [6.1](06_second_dark_state/README.md#6-second-dark-resonance) | The D1 sublevels and the four tones at the optimum near zero field, with both Λ systems coherent: the clock system (vermilion) and the second (purple). |
| [6.2](06_second_dark_state/README.md#6-second-dark-resonance) | ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [6.3](06_second_dark_state/README.md#6-second-dark-resonance) | ⟨n⟩ against time at the optimum and at that of chapter 5, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff (c). |
| [6.4](06_second_dark_state/README.md#6-second-dark-resonance) | ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). |
| [6.5](06_second_dark_state/README.md#6-second-dark-resonance) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. |
| [6.6](06_second_dark_state/README.md#6-second-dark-resonance) | The clock (vermilion) and the second (purple) Λ system at the optimum: moduli (a, b) and phases (c, d) of the amplitudes of the broad and the narrow resonance and of their sum, excitation rates (e), and rates weighted by the populations of the systems (f). |
| [6.7](06_second_dark_state/README.md#6-second-dark-resonance) | ⟨n⟩ after 10 ms against the axial field B (a, b) and a transverse field B_t (c), and averaged over a quasi-static field noise, against its rms (d). |
| [6.8](06_second_dark_state/README.md#6-second-dark-resonance) | The optimum at high field, B = +30.0 G, ⟨n⟩ after 10 ms = 7.8 × 10⁻³: red marks the transitions out of the leak sublevels that the Zeeman shifts bring near the tones (details). |
| [7.1](07_f1_interference/README.md#7-f--1-interference) | The sixteen D1 sublevels and the four tones at the optimum. |
| [7.2](07_f1_interference/README.md#7-f--1-interference) | ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [7.3](07_f1_interference/README.md#7-f--1-interference) | ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 6, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). |
| [7.4](07_f1_interference/README.md#7-f--1-interference) | ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). |
| [7.5](07_f1_interference/README.md#7-f--1-interference) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. |
| [7.6](07_f1_interference/README.md#7-f--1-interference) | The clock (vermilion) and the second (purple) Λ system at the optimum: moduli (a, b) and phases (c, d) of the amplitudes through F′ = 2, through F′ = 1 and of their sum, excitation rates (e), and rates weighted by the populations of the systems (f). |
| [7.7](07_f1_interference/README.md#7-f--1-interference) | ⟨n⟩ after 10 ms against the axial field B (a, b) and a transverse field B_t (c), and averaged over a quasi-static field noise, against its rms (d). |
| [8.1](08_cloud/README.md#8-frozen-three-dimensional-cloud) | The sixteen D1 sublevels and the four tones at the optimum, on the fiber axis. |
| [8.2](08_cloud/README.md#8-frozen-three-dimensional-cloud) | ⟨n⟩ of the cloud after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [8.3](08_cloud/README.md#8-frozen-three-dimensional-cloud) | ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 7, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). |
| [8.4](08_cloud/README.md#8-frozen-three-dimensional-cloud) | ⟨n⟩ of the cloud against time from the default initial temperature at its optimum (a), and the populations P_n of the axial levels (b). |
| [8.5](08_cloud/README.md#8-frozen-three-dimensional-cloud) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. |
| [8.6](08_cloud/README.md#8-frozen-three-dimensional-cloud) | ⟨n⟩ after 10 ms of an atom frozen at the distance r from the axis (a), the offset of its narrow resonance from the local red sideband (b), and the radial distribution of the atoms for the three initial temperatures (c). |
| [9.1](09_radial_motion/README.md#9-radial-motion) | The sixteen D1 sublevels and the four tones at the optimum, on the fiber axis. |
| [9.2](09_radial_motion/README.md#9-radial-motion) | ⟨n⟩ of the moving cloud after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). |
| [9.3](09_radial_motion/README.md#9-radial-motion) | ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 8, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). |
| [9.4](09_radial_motion/README.md#9-radial-motion) | ⟨n⟩ of the moving cloud against time from the default initial temperature (a), and the populations P_n of the axial levels (b). |
| [9.5](09_radial_motion/README.md#9-radial-motion) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. |
| [9.6](09_radial_motion/README.md#9-radial-motion) | The stationary ⟨n⟩ of an atom at rest against its distance from the axis (a), and ⟨n⟩ of the cloud against time (b), of one atom along its orbit (c) and of the atoms of each orbit after 10 ms (d), moving and at rest. |
| [10.1](10_trajectories/README.md#10-quantum-trajectories) | The sixteen D1 sublevels and the four tones at the optimum, on the fiber axis, with the clock (vermilion) and the second (purple) Λ system, each coherent through both excited hyperfine levels. |
| [10.2](10_trajectories/README.md#10-quantum-trajectories) | Trajectories of atoms at rest against the master equation of chapter 8 (a), and the cloud at the optimum of chapter 9, quasi-static and as trajectories, against time (b) and orbit by orbit (c). |
| [10.3](10_trajectories/README.md#10-quantum-trajectories) | ⟨n⟩ after 10 ms of the trajectories against the detuning Δ of the control and the probe ratio Ω_p/Ω_c around the optimum (star) (a), and against the quasi-static description of chapter 9 at the same settings (b). |
| [10.4](10_trajectories/README.md#10-quantum-trajectories) | ⟨n⟩ against time at the optimum, as trajectories and in the quasi-static description of chapter 9 (a), and the change of ⟨n⟩ after 10 ms one step from the optimum in each coordinate of the search (b). |
| [10.5](10_trajectories/README.md#10-quantum-trajectories) | The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. |
| [10.6](10_trajectories/README.md#10-quantum-trajectories) | ⟨n⟩ against time of single trajectories and of the cloud (a), the number of spontaneous photons that an atom scatters in 10 ms (b), and the radial energy gained by the atoms still trapped (c). |
<!-- end figures -->

## Tables

<!-- begin tables -->
| table | caption |
|---|---|
| [0.1](00_theory/README.md#0-eit-cooling-theory) | The closed forms of this chapter at Δ/2π = 250 MHz and Ω_p/Ω_c = 0.015, at the cooling condition, for an atom in the dark state \|D⟩, Eq. (0.3), which at this probe ratio is \|g₁⟩ = \|F = 1, m_F = −1⟩ but for a population r²/(1 + r²) in \|g₂⟩. |
| [0.2](00_theory/details/RATES.md#010-validity-and-outlook) | The approximations of the closed forms, the condition of each, its value at the settings of Table 0.1, and the chapter that removes or tests it. |
| [1.1](01_three_level/README.md#1-three-level-model) | The optimum of chapter 1 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩. |
| [1.2](01_three_level/details/MODEL.md#parameters) | The parameters of the apparatus and of the study. |
| [1.3](01_three_level/details/OPTIMUM.md#optimum) | The optimum of the three-level model for the default initial temperature. |
| [1.4](01_three_level/details/OPTIMUM.md#initial-temperature) | The optimum for each initial temperature, radial/axial. |
| [2.1](02_lattice_motion/README.md#2-lattice-site-motion) | The optima of chapters 1 and 2 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩. |
| [2.2](02_lattice_motion/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [2.3](02_lattice_motion/details/OPTIMUM.md#optimum) | The optimum of the three-level model with the axial motion of the lattice site, for the default initial temperature. |
| [2.4](02_lattice_motion/details/OPTIMUM.md#initial-temperature) | The optimum for each initial temperature, radial/axial. |
| [3.1](03_d1_manifold/README.md#3-d1-manifold) | The optima of chapters 2 and 3 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩. |
| [3.2](03_d1_manifold/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 3.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [3.3](03_d1_manifold/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [3.4](03_d1_manifold/details/MODEL.md#clock-state-light-shifts-and-scattering) | The light shift and the rate at which each tone empties each clock state, through the couplings eliminated from the coherent block, at the optimum. |
| [3.5](03_d1_manifold/details/OPTIMUM.md#optimum) | The optimum with the sixteen sublevels and four independent tones, for the default initial temperature. |
| [3.6](03_d1_manifold/details/OPTIMUM.md#initial-temperature) | The optimum for each initial temperature, radial/axial. |
| [4.1](04_eom_aom/README.md#4-single-laser-tone-generation) | The optima of chapters 3 and 4 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩. |
| [4.2](04_eom_aom/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 4.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [4.3](04_eom_aom/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [4.4](04_eom_aom/details/MODEL.md#clock-state-light-shifts-and-scattering) | The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum. |
| [4.5](04_eom_aom/details/OPTIMUM.md#optimum) | The optimum for the default initial temperature, and the settings of the apparatus that realize it. |
| [4.6](04_eom_aom/details/OPTIMUM.md#initial-temperature) | The optimum for each initial temperature, radial/axial. |
| [5.1](05_stark_zeeman/README.md#5-zeeman-and-stark-shifts) | The optima of chapters 4 and 5 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩. |
| [5.2](05_stark_zeeman/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 5.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [5.3](05_stark_zeeman/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [5.4](05_stark_zeeman/details/MODEL.md#clock-state-light-shifts-and-scattering) | The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum. |
| [5.5](05_stark_zeeman/details/OPTIMUM.md#optimum) | The optimum for the default initial temperature, and the settings of the apparatus that realize it. |
| [5.6](05_stark_zeeman/details/OPTIMUM.md#initial-temperature) | The optimum for each initial temperature, radial/axial. |
| [6.1](06_second_dark_state/README.md#6-second-dark-resonance) | The optima of chapters 5 and 6 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩. |
| [6.2](06_second_dark_state/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 6.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [6.3](06_second_dark_state/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [6.4](06_second_dark_state/details/MODEL.md#clock-state-light-shifts-and-scattering) | The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum. |
| [6.5](06_second_dark_state/details/OPTIMUM.md#optimum) | The optimum for the default initial temperature, with both dark resonances and the field as a setting, and the settings of the apparatus that realize it. |
| [6.6](06_second_dark_state/details/OPTIMUM.md#initial-temperature) | The optimum for each initial temperature, radial/axial. |
| [7.1](07_f1_interference/README.md#7-f--1-interference) | The optima of chapters 6 and 7 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩. |
| [7.2](07_f1_interference/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 7.1, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [7.3](07_f1_interference/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [7.4](07_f1_interference/details/MODEL.md#clock-state-light-shifts-and-scattering) | The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum. |
| [7.5](07_f1_interference/details/OPTIMUM.md#optimum) | The optimum for the default initial temperature, and the settings of the apparatus that realize it. |
| [7.6](07_f1_interference/details/OPTIMUM.md#initial-temperature) | The optimum for each initial temperature, radial/axial. |
| [7.7](07_f1_interference/details/OPTIMUM.md#initial-internal-state) | ⟨n⟩ after 10 ms at the default optimum from four internal states, each a mixture without coherence with the thermal axial distribution of the default initial temperature (`python run.py start_states`, core.manifold.run_start_states). |
| [8.1](08_cloud/README.md#8-frozen-three-dimensional-cloud) | The optima of chapters 7 and 8 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩; ⟨n⟩ is the mean over the atoms still trapped within the cut of the cloud. |
| [8.2](08_cloud/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 8.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [8.3](08_cloud/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [8.4](08_cloud/details/MODEL.md#clock-state-light-shifts-and-scattering) | The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum, for an atom on the fiber axis. |
| [8.5](08_cloud/details/OPTIMUM.md#optimum) | The optimum for the cloud from the default initial temperature, and the settings of the apparatus that realize it. |
| [8.6](08_cloud/details/OPTIMUM.md#cooling-dynamics) | The optimum for the default initial temperature, radial/axial. |
| [8.7](08_cloud/details/OPTIMUM.md#initial-internal-state) | ⟨n⟩ after 10 ms at the default optimum from four internal states, each a mixture without coherence with the thermal distribution of the cloud of the default initial temperature (`python run.py start_states`, core.manifold.run_start_states). |
| [9.1](09_radial_motion/README.md#9-radial-motion) | ⟨n⟩ after 10 ms and the settings of chapters 8 and 9 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩; ⟨n⟩ is the mean over the atoms still trapped. |
| [9.2](09_radial_motion/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 9.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [9.3](09_radial_motion/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [9.4](09_radial_motion/details/MODEL.md#clock-state-light-shifts-and-scattering) | The light shift of each clock state by each tone, and the rate at which the tone excites it, through the couplings that the master equation eliminates, at the optimum, for an atom on the fiber axis. |
| [9.5](09_radial_motion/details/OPTIMUM.md#optimum) | The optimum for the moving cloud from the default initial temperature, and the settings of the apparatus that realize it. |
| [9.6](09_radial_motion/details/OPTIMUM.md#cooling-dynamics) | The optimum for the default initial temperature, radial/axial. |
| [10.1](10_trajectories/README.md#10-quantum-trajectories) | ⟨n⟩ after 10 ms and the settings of chapters 9 and 10 for the default initial temperature, 200 µK radial and 30 µK axial, with every atom initially in \|F = 1, m_F = −1⟩; ⟨n⟩ is the mean over the atoms still trapped, for the trajectories with its standard error. |
| [10.2](10_trajectories/details/MODEL.md#level-scheme-and-transitions) | The transitions of Fig. 10.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range. |
| [10.3](10_trajectories/details/MODEL.md#parameters) | The parameters that this chapter adds or changes; every other parameter keeps its value from the previous chapters, beginning with Table 1.2. |
| [10.4](10_trajectories/details/OPTIMUM.md#optimum) | The optimum of the trajectories, and the settings of the apparatus that realize it. |
| [V0.1](00_theory/details/VALIDATION.md#dressed-states) | The narrow dressed state against the Rabi frequency. |
| [V0.2](00_theory/details/VALIDATION.md#excitation-spectrum) | The excitation spectrum of a weak probe. |
| [V0.3](00_theory/details/VALIDATION.md#cooling-and-heating-rates) | The cooling and heating rates against Ω²/[4ω_z(Δ + ω_z)], which is 1 at the cooling condition, Eq. (0.19), at Δ/2π = 250 MHz. |
| [V0.4](00_theory/details/VALIDATION.md#weak-probe-rates) | The rates of Eq. (0.15) over (2η)² times the excitation spectrum of Eq. (0.10) at δ = ±ω_z. |
| [V1.1](01_three_level/details/VALIDATION.md#closed-forms-versus-master-equation) | The stationary ⟨n⟩ and the three slowest decay rates of the populations against the probe ratio. |
| [V1.2](01_three_level/details/VALIDATION.md#closed-forms-versus-master-equation) | The stationary ⟨n⟩ and the relaxation rate against the detuning, at η/10. |
| [V1.3](01_three_level/details/VALIDATION.md#slowest-relaxation-rate) | The slowest relaxation rate against the number N of axial levels. |
| [V1.4](01_three_level/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms and in the stationary state against the number of axial levels. |
| [V1.5](01_three_level/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V2.1](02_lattice_motion/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms against the number of axial levels. |
| [V2.2](02_lattice_motion/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V3.1](03_d1_manifold/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms against the number of axial levels. |
| [V3.2](03_d1_manifold/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V4.1](04_eom_aom/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms against the number of axial levels. |
| [V4.2](04_eom_aom/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V5.1](05_stark_zeeman/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms against the number of axial levels. |
| [V5.2](05_stark_zeeman/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V6.1](06_second_dark_state/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms against the number of axial levels. |
| [V6.2](06_second_dark_state/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V7.1](07_f1_interference/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms against the number of axial levels. |
| [V7.2](07_f1_interference/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V8.1](08_cloud/details/VALIDATION.md#axial-motion-truncation) | ⟨n⟩ after 10 ms against the number of axial levels. |
| [V8.2](08_cloud/details/VALIDATION.md#numerical-routes) | Independent numerical routes at the optimum. |
| [V9.1](09_radial_motion/details/VALIDATION.md#numerical-parameters) | The numerical parameters of the moving cloud at the optimum. |
| [V10.1](10_trajectories/details/VALIDATION.md#atoms-at-rest) | ⟨n⟩ of the trajectories of an atom at rest, with its standard error, against the master equation of chapter 8 (trajectories / master equation); the fraction lost in 10 ms; and the largest deviation along the curve, in standard errors, with its time. p is the intensity of the guided mode relative to its value on the axis. |
| [V10.2](10_trajectories/details/VALIDATION.md#numerical-parameters) | ⟨n⟩ after 10 ms of the subset at the optimum with each change, and its paired difference from the reference, with their standard errors. |
<!-- end tables -->

## Headings

<!-- begin headings -->
- A. Hyperfine, Zeeman and Stark terms: [5](05_stark_zeeman/details/APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)
- A. Local parameters: [8](08_cloud/details/APPENDIX.md#a-local-parameters)
- A. Phase-modulator sidebands: [4](04_eom_aom/details/APPENDIX.md#a-phase-modulator-sidebands)
- A. Site spectrum: [2](02_lattice_motion/details/APPENDIX.md#a-site-spectrum)
- A. Sublevels and couplings: [3](03_d1_manifold/details/APPENDIX.md#a-sublevels-and-couplings)
- A. The quasi-static equation: [9](09_radial_motion/details/APPENDIX.md#a-the-quasi-static-equation)
- A. Trap, recoil and branching ratio: [1](01_three_level/details/APPENDIX.md#a-trap-recoil-and-branching-ratio)
- A. Two coherent blocks: [6](06_second_dark_state/details/APPENDIX.md#a-two-coherent-blocks)
- A. Two excited sublevels per block: [7](07_f1_interference/details/APPENDIX.md#a-two-excited-sublevels-per-block)
- A. Unraveling of the block generator: [10](10_trajectories/details/APPENDIX.md#a-unraveling-of-the-block-generator)
- Anharmonic red sidebands: [2](02_lattice_motion/details/SIDEBANDS.md#anharmonic-red-sidebands)
- Appendix 1. Model specification: [1](01_three_level/details/APPENDIX.md#appendix-1-model-specification)
- Appendix 10. Quantum trajectories: [10](10_trajectories/details/APPENDIX.md#appendix-10-quantum-trajectories)
- Appendix 2. Axial motion in a lattice site: [2](02_lattice_motion/details/APPENDIX.md#appendix-2-axial-motion-in-a-lattice-site)
- Appendix 3. D1-manifold model: [3](03_d1_manifold/details/APPENDIX.md#appendix-3-d1-manifold-model)
- Appendix 4. Modulators and tones: [4](04_eom_aom/details/APPENDIX.md#appendix-4-modulators-and-tones)
- Appendix 5. Shifted sublevels: [5](05_stark_zeeman/details/APPENDIX.md#appendix-5-shifted-sublevels)
- Appendix 6. Second dark resonance: [6](06_second_dark_state/details/APPENDIX.md#appendix-6-second-dark-resonance)
- Appendix 7. F′ = 1 interference: [7](07_f1_interference/details/APPENDIX.md#appendix-7-f--1-interference)
- Appendix 8. Frozen cloud: [8](08_cloud/details/APPENDIX.md#appendix-8-frozen-cloud)
- Appendix 9. Radial motion: [9](09_radial_motion/details/APPENDIX.md#appendix-9-radial-motion)
- Atoms at rest: [10](10_trajectories/details/VALIDATION.md#atoms-at-rest)
- Axial-motion truncation: [1](01_three_level/details/VALIDATION.md#axial-motion-truncation) · [2](02_lattice_motion/details/VALIDATION.md#axial-motion-truncation) · [3](03_d1_manifold/details/VALIDATION.md#axial-motion-truncation) · [4](04_eom_aom/details/VALIDATION.md#axial-motion-truncation) · [5](05_stark_zeeman/details/VALIDATION.md#axial-motion-truncation) · [6](06_second_dark_state/details/VALIDATION.md#axial-motion-truncation) · [7](07_f1_interference/details/VALIDATION.md#axial-motion-truncation) · [8](08_cloud/details/VALIDATION.md#axial-motion-truncation)
- B. Acousto-optic modulator and back-reflection: [4](04_eom_aom/details/APPENDIX.md#b-acousto-optic-modulator-and-back-reflection)
- B. Clock field: [5](05_stark_zeeman/details/APPENDIX.md#b-clock-field)
- B. Coherent block: [3](03_d1_manifold/details/APPENDIX.md#b-coherent-block)
- B. Dark state on F′ = 1: [7](07_f1_interference/details/APPENDIX.md#b-dark-state-on-f--1)
- B. Diagonalization: [2](02_lattice_motion/details/APPENDIX.md#b-diagonalization)
- B. Magnetic field as a setting: [6](06_second_dark_state/details/APPENDIX.md#b-magnetic-field-as-a-setting)
- B. Rabi frequencies and powers: [1](01_three_level/details/APPENDIX.md#b-rabi-frequencies-and-powers)
- B. Radial motion and transverse recoil: [10](10_trajectories/details/APPENDIX.md#b-radial-motion-and-transverse-recoil)
- B. Thermal distribution and quadrature: [8](08_cloud/details/APPENDIX.md#b-thermal-distribution-and-quadrature)
- B. Thermal orbits: [9](09_radial_motion/details/APPENDIX.md#b-thermal-orbits)
- C. Adiabatic elimination of off-resonant couplings: [3](03_d1_manifold/details/APPENDIX.md#c-adiabatic-elimination-of-off-resonant-couplings)
- C. Apparatus settings: [4](04_eom_aom/details/APPENDIX.md#c-apparatus-settings)
- C. Losses: [10](10_trajectories/details/APPENDIX.md#c-losses)
- C. Numerical method: [1](01_three_level/details/APPENDIX.md#c-numerical-method)
- C. Search: [6](06_second_dark_state/details/APPENDIX.md#c-search) · [7](07_f1_interference/details/APPENDIX.md#c-search) · [8](08_cloud/details/APPENDIX.md#c-search) · [9](09_radial_motion/details/APPENDIX.md#c-search)
- C. Search coordinates: [2](02_lattice_motion/details/APPENDIX.md#c-search-coordinates)
- C. Settings: [5](05_stark_zeeman/details/APPENDIX.md#c-settings)
- Chapter 0 validation: [0](00_theory/details/VALIDATION.md#chapter-0-validation)
- Chapter 1 validation: [1](01_three_level/details/VALIDATION.md#chapter-1-validation)
- Chapter 10 validation: [10](10_trajectories/details/VALIDATION.md#chapter-10-validation)
- Chapter 2 validation: [2](02_lattice_motion/details/VALIDATION.md#chapter-2-validation)
- Chapter 3 validation: [3](03_d1_manifold/details/VALIDATION.md#chapter-3-validation)
- Chapter 4 validation: [4](04_eom_aom/details/VALIDATION.md#chapter-4-validation)
- Chapter 5 validation: [5](05_stark_zeeman/details/VALIDATION.md#chapter-5-validation)
- Chapter 6 validation: [6](06_second_dark_state/details/VALIDATION.md#chapter-6-validation)
- Chapter 7 validation: [7](07_f1_interference/details/VALIDATION.md#chapter-7-validation)
- Chapter 8 validation: [8](08_cloud/details/VALIDATION.md#chapter-8-validation)
- Chapter 9 validation: [9](09_radial_motion/details/VALIDATION.md#chapter-9-validation)
- Clock-state light shifts and scattering: [3](03_d1_manifold/details/MODEL.md#clock-state-light-shifts-and-scattering) · [4](04_eom_aom/details/MODEL.md#clock-state-light-shifts-and-scattering) · [5](05_stark_zeeman/details/MODEL.md#clock-state-light-shifts-and-scattering) · [6](06_second_dark_state/details/MODEL.md#clock-state-light-shifts-and-scattering) · [7](07_f1_interference/details/MODEL.md#clock-state-light-shifts-and-scattering) · [8](08_cloud/details/MODEL.md#clock-state-light-shifts-and-scattering) · [9](09_radial_motion/details/MODEL.md#clock-state-light-shifts-and-scattering)
- Closed forms versus master equation: [1](01_three_level/details/VALIDATION.md#closed-forms-versus-master-equation)
- Closed-form validity: [1](01_three_level/details/BENCHMARK.md#closed-form-validity)
- Cloud model: [8](08_cloud/details/MODEL.md#cloud-model)
- Comparison with chapter 1, and tolerances: [2](02_lattice_motion/details/OPTIMUM.md#comparison-with-chapter-1-and-tolerances)
- Comparison with chapter 2, and tolerances: [3](03_d1_manifold/details/OPTIMUM.md#comparison-with-chapter-2-and-tolerances)
- Comparison with chapter 3, and tolerances: [4](04_eom_aom/details/OPTIMUM.md#comparison-with-chapter-3-and-tolerances)
- Comparison with chapter 4, and tolerances: [5](05_stark_zeeman/details/OPTIMUM.md#comparison-with-chapter-4-and-tolerances)
- Comparison with chapter 5, and tolerances: [6](06_second_dark_state/details/OPTIMUM.md#comparison-with-chapter-5-and-tolerances)
- Comparison with chapter 6, and tolerances: [7](07_f1_interference/details/OPTIMUM.md#comparison-with-chapter-6-and-tolerances)
- Comparison with chapter 7, and tolerances: [8](08_cloud/details/OPTIMUM.md#comparison-with-chapter-7-and-tolerances)
- Comparison with chapter 8, and tolerances: [9](09_radial_motion/details/OPTIMUM.md#comparison-with-chapter-8-and-tolerances)
- Cooling across the core: [8](08_cloud/details/SITES.md#cooling-across-the-core)
- Cooling along the orbits: [9](09_radial_motion/details/ORBITS.md#cooling-along-the-orbits)
- Cooling and heating rates: [0](00_theory/details/RATES.md#06-cooling-and-heating-rates) · [0](00_theory/details/VALIDATION.md#cooling-and-heating-rates)
- Cooling beyond 10 ms: [10](10_trajectories/details/OPTIMUM.md#cooling-beyond-10-ms)
- Cooling condition and cooling limit: [0](00_theory/details/RATES.md#07-cooling-condition-and-cooling-limit)
- Cooling dynamics: [0](00_theory/details/RATES.md#09-cooling-dynamics) · [8](08_cloud/details/OPTIMUM.md#cooling-dynamics) · [9](09_radial_motion/details/OPTIMUM.md#cooling-dynamics)
- D. Block-diagonal density matrix: [3](03_d1_manifold/details/APPENDIX.md#d-block-diagonal-density-matrix)
- D. Optimum search: [4](04_eom_aom/details/APPENDIX.md#d-optimum-search)
- D. Statistics: [10](10_trajectories/details/APPENDIX.md#d-statistics)
- D1 manifold: [3](03_d1_manifold/README.md#3-d1-manifold)
- D1 manifold: Fano profile: [3](03_d1_manifold/details/FANO.md#3-d1-manifold-fano-profile)
- D1 manifold: model and parameters: [3](03_d1_manifold/details/MODEL.md#3-d1-manifold-model-and-parameters)
- D1 manifold: optimum, tolerances and initial temperatures: [3](03_d1_manifold/details/OPTIMUM.md#3-d1-manifold-optimum-tolerances-and-initial-temperatures)
- Dark and dressed states: [0](00_theory/details/DRESSED_STATES.md#03-dark-and-dressed-states)
- Discussion: [1](01_three_level/details/OPTIMUM.md#discussion) · [2](02_lattice_motion/details/OPTIMUM.md#discussion) · [3](03_d1_manifold/details/OPTIMUM.md#discussion)
- Dressed states: [0](00_theory/details/VALIDATION.md#dressed-states)
- E. Optimum search: [3](03_d1_manifold/details/APPENDIX.md#e-optimum-search)
- EIT cooling theory: [0](00_theory/README.md#0-eit-cooling-theory)
- EIT cooling theory: cooling rates, limit and dynamics: [0](00_theory/details/RATES.md#0-eit-cooling-theory-cooling-rates-limit-and-dynamics)
- EIT cooling theory: dark and dressed states: [0](00_theory/details/DRESSED_STATES.md#0-eit-cooling-theory-dark-and-dressed-states)
- EIT cooling theory: model: [0](00_theory/details/MODEL.md#0-eit-cooling-theory-model)
- EIT cooling theory: motional coupling: [0](00_theory/details/MOTION.md#0-eit-cooling-theory-motional-coupling)
- Excitation spectrum: [0](00_theory/details/DRESSED_STATES.md#04-excitation-spectrum) · [0](00_theory/details/VALIDATION.md#excitation-spectrum)
- F. Atomic data: [3](03_d1_manifold/details/APPENDIX.md#f-atomic-data)
- Fano profile: [1](01_three_level/details/FANO.md#fano-profile) · [2](02_lattice_motion/details/FANO.md#fano-profile) · [3](03_d1_manifold/details/FANO.md#fano-profile) · [4](04_eom_aom/details/FANO.md#fano-profile) · [5](05_stark_zeeman/details/FANO.md#fano-profile) · [6](06_second_dark_state/details/FANO.md#fano-profile) · [7](07_f1_interference/details/FANO.md#fano-profile) · [8](08_cloud/details/FANO.md#fano-profile) · [9](09_radial_motion/details/FANO.md#fano-profile) · [10](10_trajectories/details/FANO.md#fano-profile)
- Frozen three-dimensional cloud: [8](08_cloud/README.md#8-frozen-three-dimensional-cloud)
- Frozen three-dimensional cloud: cooling across the core: [8](08_cloud/details/SITES.md#8-frozen-three-dimensional-cloud-cooling-across-the-core)
- Frozen three-dimensional cloud: Fano profile: [8](08_cloud/details/FANO.md#8-frozen-three-dimensional-cloud-fano-profile)
- Frozen three-dimensional cloud: model and parameters: [8](08_cloud/details/MODEL.md#8-frozen-three-dimensional-cloud-model-and-parameters)
- Frozen three-dimensional cloud: optimum, tolerances and cooling dynamics: [8](08_cloud/details/OPTIMUM.md#8-frozen-three-dimensional-cloud-optimum-tolerances-and-cooling-dynamics)
- F′ = 1 excitation paths: [7](07_f1_interference/details/MODEL.md#f--1-excitation-paths)
- F′ = 1 interference: [7](07_f1_interference/README.md#7-f--1-interference)
- F′ = 1 interference: Fano profile and the two Λ systems: [7](07_f1_interference/details/FANO.md#7-f--1-interference-fano-profile-and-the-two-λ-systems)
- F′ = 1 interference: magnetic field: [7](07_f1_interference/details/FIELD.md#7-f--1-interference-magnetic-field)
- F′ = 1 interference: model and parameters: [7](07_f1_interference/details/MODEL.md#7-f--1-interference-model-and-parameters)
- F′ = 1 interference: optimum, tolerances and initial temperatures: [7](07_f1_interference/details/OPTIMUM.md#7-f--1-interference-optimum-tolerances-and-initial-temperatures)
- Initial internal state: [7](07_f1_interference/details/OPTIMUM.md#initial-internal-state) · [8](08_cloud/details/OPTIMUM.md#initial-internal-state)
- Initial temperature: [1](01_three_level/details/OPTIMUM.md#initial-temperature) · [2](02_lattice_motion/details/OPTIMUM.md#initial-temperature) · [3](03_d1_manifold/details/OPTIMUM.md#initial-temperature) · [4](04_eom_aom/details/OPTIMUM.md#initial-temperature) · [5](05_stark_zeeman/details/OPTIMUM.md#initial-temperature) · [6](06_second_dark_state/details/OPTIMUM.md#initial-temperature) · [7](07_f1_interference/details/OPTIMUM.md#initial-temperature)
- Lattice parameters: [0](00_theory/details/RATES.md#08-lattice-parameters)
- Lattice-site motion: [2](02_lattice_motion/README.md#2-lattice-site-motion)
- Lattice-site motion: anharmonic red sidebands: [2](02_lattice_motion/details/SIDEBANDS.md#2-lattice-site-motion-anharmonic-red-sidebands)
- Lattice-site motion: Fano profile: [2](02_lattice_motion/details/FANO.md#2-lattice-site-motion-fano-profile)
- Lattice-site motion: model and parameters: [2](02_lattice_motion/details/MODEL.md#2-lattice-site-motion-model-and-parameters)
- Lattice-site motion: optimum, tolerances and initial temperatures: [2](02_lattice_motion/details/OPTIMUM.md#2-lattice-site-motion-optimum-tolerances-and-initial-temperatures)
- Level scheme: [1](01_three_level/details/MODEL.md#level-scheme)
- Level scheme and transitions: [3](03_d1_manifold/details/MODEL.md#level-scheme-and-transitions) · [4](04_eom_aom/details/MODEL.md#level-scheme-and-transitions) · [5](05_stark_zeeman/details/MODEL.md#level-scheme-and-transitions) · [6](06_second_dark_state/details/MODEL.md#level-scheme-and-transitions) · [7](07_f1_interference/details/MODEL.md#level-scheme-and-transitions) · [8](08_cloud/details/MODEL.md#level-scheme-and-transitions) · [9](09_radial_motion/details/MODEL.md#level-scheme-and-transitions) · [10](10_trajectories/details/MODEL.md#level-scheme-and-transitions)
- Magnetic-field robustness: [6](06_second_dark_state/details/FIELD.md#magnetic-field-robustness) · [7](07_f1_interference/details/FIELD.md#magnetic-field-robustness)
- Map: [1](01_three_level/details/OPTIMUM.md#map) · [2](02_lattice_motion/details/OPTIMUM.md#map) · [3](03_d1_manifold/details/OPTIMUM.md#map) · [4](04_eom_aom/details/OPTIMUM.md#map) · [5](05_stark_zeeman/details/OPTIMUM.md#map) · [6](06_second_dark_state/details/OPTIMUM.md#map) · [7](07_f1_interference/details/OPTIMUM.md#map) · [8](08_cloud/details/OPTIMUM.md#map) · [9](09_radial_motion/details/OPTIMUM.md#map) · [10](10_trajectories/details/OPTIMUM.md#map)
- Model: [0](00_theory/details/MODEL.md#02-model) · [1](01_three_level/details/MODEL.md#model) · [2](02_lattice_motion/details/MODEL.md#model) · [3](03_d1_manifold/details/MODEL.md#model)
- Model approximations: [3](03_d1_manifold/details/VALIDATION.md#model-approximations) · [4](04_eom_aom/details/VALIDATION.md#model-approximations) · [5](05_stark_zeeman/details/VALIDATION.md#model-approximations) · [6](06_second_dark_state/details/VALIDATION.md#model-approximations) · [7](07_f1_interference/details/VALIDATION.md#model-approximations) · [8](08_cloud/details/VALIDATION.md#model-approximations)
- Modulator sidebands as tones: [4](04_eom_aom/details/MODEL.md#modulator-sidebands-as-tones)
- Motional coupling, and why the fields counter-propagate: [0](00_theory/details/MOTION.md#05-motional-coupling-and-why-the-fields-counter-propagate)
- Motivation: [0](00_theory/details/MODEL.md#01-motivation)
- Numerical parameters: [9](09_radial_motion/details/VALIDATION.md#numerical-parameters) · [10](10_trajectories/details/VALIDATION.md#numerical-parameters)
- Numerical routes: [1](01_three_level/details/VALIDATION.md#numerical-routes) · [2](02_lattice_motion/details/VALIDATION.md#numerical-routes) · [3](03_d1_manifold/details/VALIDATION.md#numerical-routes) · [4](04_eom_aom/details/VALIDATION.md#numerical-routes) · [5](05_stark_zeeman/details/VALIDATION.md#numerical-routes) · [6](06_second_dark_state/details/VALIDATION.md#numerical-routes) · [7](07_f1_interference/details/VALIDATION.md#numerical-routes) · [8](08_cloud/details/VALIDATION.md#numerical-routes)
- Optimum: [1](01_three_level/details/OPTIMUM.md#optimum) · [2](02_lattice_motion/details/OPTIMUM.md#optimum) · [3](03_d1_manifold/details/OPTIMUM.md#optimum) · [4](04_eom_aom/details/OPTIMUM.md#optimum) · [5](05_stark_zeeman/details/OPTIMUM.md#optimum) · [6](06_second_dark_state/details/OPTIMUM.md#optimum) · [7](07_f1_interference/details/OPTIMUM.md#optimum) · [8](08_cloud/details/OPTIMUM.md#optimum) · [9](09_radial_motion/details/OPTIMUM.md#optimum) · [10](10_trajectories/details/OPTIMUM.md#optimum)
- Parameters: [1](01_three_level/details/MODEL.md#parameters) · [2](02_lattice_motion/details/MODEL.md#parameters) · [3](03_d1_manifold/details/MODEL.md#parameters) · [4](04_eom_aom/details/MODEL.md#parameters) · [5](05_stark_zeeman/details/MODEL.md#parameters) · [6](06_second_dark_state/details/MODEL.md#parameters) · [7](07_f1_interference/details/MODEL.md#parameters) · [8](08_cloud/details/MODEL.md#parameters) · [9](09_radial_motion/details/MODEL.md#parameters) · [10](10_trajectories/details/MODEL.md#parameters)
- Quantum jumps, recoil and survival: [10](10_trajectories/details/MODEL.md#quantum-jumps-recoil-and-survival)
- Quantum trajectories: [10](10_trajectories/README.md#10-quantum-trajectories)
- Quantum trajectories: Fano profile: [10](10_trajectories/details/FANO.md#10-quantum-trajectories-fano-profile)
- Quantum trajectories: model and parameters: [10](10_trajectories/details/MODEL.md#10-quantum-trajectories-model-and-parameters)
- Quantum trajectories: optimum, map and cooling beyond 10 ms: [10](10_trajectories/details/OPTIMUM.md#10-quantum-trajectories-optimum-map-and-cooling-beyond-10-ms)
- Quantum trajectories: the quasi-static description tested: [10](10_trajectories/details/CHECK.md#10-quantum-trajectories-the-quasi-static-description-tested)
- Quantum trajectories: trajectories at the optimum: [10](10_trajectories/details/TRAJECTORIES.md#10-quantum-trajectories-trajectories-at-the-optimum)
- Quasi-static radial motion: [9](09_radial_motion/details/MODEL.md#quasi-static-radial-motion)
- Radial energy: [10](10_trajectories/details/VALIDATION.md#radial-energy)
- Radial motion: [9](09_radial_motion/README.md#9-radial-motion)
- Radial motion: cooling along the orbits: [9](09_radial_motion/details/ORBITS.md#9-radial-motion-cooling-along-the-orbits)
- Radial motion: Fano profile: [9](09_radial_motion/details/FANO.md#9-radial-motion-fano-profile)
- Radial motion: model and parameters: [9](09_radial_motion/details/MODEL.md#9-radial-motion-model-and-parameters)
- Radial motion: optimum, tolerances and cooling dynamics: [9](09_radial_motion/details/OPTIMUM.md#9-radial-motion-optimum-tolerances-and-cooling-dynamics)
- References: [0](00_theory/details/MODEL.md#references) · [0](00_theory/details/DRESSED_STATES.md#references) · [0](00_theory/details/RATES.md#references) · [1](01_three_level/details/APPENDIX.md#references) · [2](02_lattice_motion/details/APPENDIX.md#references) · [3](03_d1_manifold/details/APPENDIX.md#references) · [5](05_stark_zeeman/details/APPENDIX.md#references) · [10](10_trajectories/details/APPENDIX.md#references)
- Reproduction: [0](00_theory/details/VALIDATION.md#reproduction) · [1](01_three_level/details/VALIDATION.md#reproduction) · [2](02_lattice_motion/details/VALIDATION.md#reproduction) · [3](03_d1_manifold/details/VALIDATION.md#reproduction) · [4](04_eom_aom/details/VALIDATION.md#reproduction) · [5](05_stark_zeeman/details/VALIDATION.md#reproduction) · [6](06_second_dark_state/details/VALIDATION.md#reproduction) · [7](07_f1_interference/details/VALIDATION.md#reproduction) · [8](08_cloud/details/VALIDATION.md#reproduction) · [9](09_radial_motion/details/VALIDATION.md#reproduction) · [10](10_trajectories/details/VALIDATION.md#reproduction)
- Search around the optimum of chapter 9: [10](10_trajectories/details/OPTIMUM.md#search-around-the-optimum-of-chapter-9)
- Search with the opposite sign of f_A: [7](07_f1_interference/details/OPTIMUM.md#search-with-the-opposite-sign-of-f_a)
- Second dark resonance: [6](06_second_dark_state/README.md#6-second-dark-resonance)
- Second dark resonance: Fano profile and the two Λ systems: [6](06_second_dark_state/details/FANO.md#6-second-dark-resonance-fano-profile-and-the-two-λ-systems)
- Second dark resonance: magnetic field: [6](06_second_dark_state/details/FIELD.md#6-second-dark-resonance-magnetic-field)
- Second dark resonance: model and parameters: [6](06_second_dark_state/details/MODEL.md#6-second-dark-resonance-model-and-parameters)
- Second dark resonance: optimum, tolerances and initial temperatures: [6](06_second_dark_state/details/OPTIMUM.md#6-second-dark-resonance-optimum-tolerances-and-initial-temperatures)
- Shifted sublevels: [5](05_stark_zeeman/details/MODEL.md#shifted-sublevels)
- Single-laser tone generation: [4](04_eom_aom/README.md#4-single-laser-tone-generation)
- Single-laser tone generation: Fano profile: [4](04_eom_aom/details/FANO.md#4-single-laser-tone-generation-fano-profile)
- Single-laser tone generation: model and parameters: [4](04_eom_aom/details/MODEL.md#4-single-laser-tone-generation-model-and-parameters)
- Single-laser tone generation: optimum, tolerances and initial temperatures: [4](04_eom_aom/details/OPTIMUM.md#4-single-laser-tone-generation-optimum-tolerances-and-initial-temperatures)
- Site spectrum: [2](02_lattice_motion/details/VALIDATION.md#site-spectrum)
- Slowest relaxation rate: [1](01_three_level/details/VALIDATION.md#slowest-relaxation-rate)
- The dressed states across the core: [8](08_cloud/details/MODEL.md#the-dressed-states-across-the-core)
- The dressed states along an orbit: [9](09_radial_motion/details/MODEL.md#the-dressed-states-along-an-orbit)
- The model: [9](09_radial_motion/details/VALIDATION.md#the-model)
- The optimum at high field: [6](06_second_dark_state/details/OPTIMUM.md#the-optimum-at-high-field) · [7](07_f1_interference/details/OPTIMUM.md#the-optimum-at-high-field)
- The quasi-static description tested: [10](10_trajectories/details/CHECK.md#the-quasi-static-description-tested)
- The second Λ system: [4](04_eom_aom/details/MODEL.md#the-second-λ-system)
- The two paths of each Λ system: [7](07_f1_interference/details/FANO.md#the-two-paths-of-each-λ-system)
- The two Λ systems: [6](06_second_dark_state/details/FANO.md#the-two-λ-systems)
- Three-level model: [1](01_three_level/README.md#1-three-level-model)
- Three-level model: closed forms against the master equation: [1](01_three_level/details/BENCHMARK.md#1-three-level-model-closed-forms-against-the-master-equation)
- Three-level model: Fano profile: [1](01_three_level/details/FANO.md#1-three-level-model-fano-profile)
- Three-level model: model and parameters: [1](01_three_level/details/MODEL.md#1-three-level-model-model-and-parameters)
- Three-level model: optimum, tolerances and initial temperatures: [1](01_three_level/details/OPTIMUM.md#1-three-level-model-optimum-tolerances-and-initial-temperatures)
- Trajectories along the orbits: [10](10_trajectories/details/MODEL.md#trajectories-along-the-orbits)
- Trajectories at the optimum: [10](10_trajectories/details/TRAJECTORIES.md#trajectories-at-the-optimum)
- Two basins of the search: [4](04_eom_aom/details/OPTIMUM.md#two-basins-of-the-search)
- Two dark resonances: [6](06_second_dark_state/details/MODEL.md#two-dark-resonances)
- Two-photon detuning and tolerances: [1](01_three_level/details/OPTIMUM.md#two-photon-detuning-and-tolerances)
- Validity and outlook: [0](00_theory/details/RATES.md#010-validity-and-outlook)
- Weak-probe rates: [0](00_theory/details/VALIDATION.md#weak-probe-rates)
- Zeeman and Stark shifts: [5](05_stark_zeeman/README.md#5-zeeman-and-stark-shifts)
- Zeeman and Stark shifts: Fano profile: [5](05_stark_zeeman/details/FANO.md#5-zeeman-and-stark-shifts-fano-profile)
- Zeeman and Stark shifts: model and parameters: [5](05_stark_zeeman/details/MODEL.md#5-zeeman-and-stark-shifts-model-and-parameters)
- Zeeman and Stark shifts: optimum, tolerances and initial temperatures: [5](05_stark_zeeman/details/OPTIMUM.md#5-zeeman-and-stark-shifts-optimum-tolerances-and-initial-temperatures)
<!-- end headings -->
