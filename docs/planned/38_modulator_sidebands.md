# 38. The other sidebands of the EOM

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

The model keeps the carrier and the upper first-order sideband of the electro-optic modulator (EOM) and omits the other orders. At the optima of the cloud the modulation index is larger than for one atom on the axis, so the omitted orders carry more power. Do they change ⟨n⟩? Does the modulator need a filter?

## Physical model

A phase modulator of index β turns the laser frequency ν_L into a comb of amplitudes J_n(β) ([Appendix A of chapter 4](../../chapters/04_eom_aom/APPENDIX.md#a-phase-modulator-sidebands)). The backward beam returns the comb shifted by f_A with the fraction R of the power ([Appendix B](../../chapters/04_eom_aom/APPENDIX.md#b-acousto-optic-modulator-and-back-reflection)):

```math
\nu^\mathrm{f}_n = \nu_L + n f_\mathrm{EOM}, \qquad \nu^\mathrm{b}_n = \nu_L + f_A + n f_\mathrm{EOM}, \qquad \nu^\mathrm{b}_{n+1} - \nu^\mathrm{f}_n = f_A + f_\mathrm{EOM}, \qquad (P1)
```

with the powers J_n²(β)P forward and RJ_n²(β)P backward, P the forward power at the atoms. A forward order n and a backward order n + 1 are thus two-photon resonant with the clock pair, like the control and the probe, at another single-photon detuning. At the optimum of chapter 7, where β = 0.333, the omitted orders carry 2.7 percent of the power of each beam. They change ⟨n⟩ by +0.03 percent when added incoherently. The largest of their Raman couplings is 0.93 percent of that of the probe and the control ([Design choices](../DESIGN.md#sidebands-of-the-electro-optic-modulator)). Chapter 10 has β = 0.532 and chapter 8 has 1.053. Added coherently, each such pair is a further path. Like the path through F′ = 1, it leaves no exact dark state ([Sect. T.26 of the theory](../../theory/four_paths.md#t26-no-exact-dark-state)). The weight of these paths at the index of the cloud is not computed yet. As for the [pump](../../chapters/13_second_drive/README.md), a second radio-frequency tone of frequency f₂ adds orders m of its own to every line. A forward line of orders n and m and a backward line of orders n′ and m′ then differ by

```math
\nu^\mathrm{b}_{n',m'} - \nu^\mathrm{f}_{n,m} = f_A + (n' - n) f_\mathrm{EOM} + (m' - m) f_2. \qquad (P2)
```

Equal orders of the second tone cancel, and the pair repeats a path of the first tone at another single-photon detuning. Unequal orders add couplings at other two-photon detunings, which f₂ must keep far from resonance.

## Numerical protocol

The base is [chapter 10](../../chapters/10_trajectories/README.md), with the orders n = −1 and ±2 added to both beams. Each pair two-photon resonant with a Λ system enters its block as an eliminated Raman coupling. Every other order acts through its light shifts and rates, as every tone outside the blocks does ([Appendix C of chapter 3](../../chapters/03_d1_manifold/APPENDIX.md#c-adiabatic-elimination-of-off-resonant-couplings)). The search starts at the optimum of chapter 10. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost and ⟨n⟩ against β. With the added orders at zero power the code must reproduce chapter 10. The incoherent addition must return the +0.03 percent at the optimum of chapter 7. For an atom at rest the eliminated couplings are compared with a direct integration with every tone explicit. The results must converge as orders are added. Paths that join the same two sublevels at one two-photon frequency add as amplitudes, with their phases.

## Experimental decision

Whether β may be set by the cooling alone, or the unwanted orders must be removed. The removal could use a filter cavity, the grating of [Probe and control separated before the fiber](../../chapters/32_free_tones/README.md) or a single-sideband modulator. The test is the spectrum of each beam on a scanning Fabry–Pérot cavity, which also calibrates β and R. It also measures ⟨n⟩ against β.
