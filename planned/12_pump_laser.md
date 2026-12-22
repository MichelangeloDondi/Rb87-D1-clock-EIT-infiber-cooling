# 12. Optical pumping with an additional laser

[← All chapters](../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** After 10 ms part of the atoms sit in |1,0⟩ and |1,+1⟩, where they stay hotter than in |1,−1⟩. Can light from an additional laser return them to |1,−1⟩ in the moving cloud? How much does it lower ⟨n⟩ on the D1 and the D2 line? How pure must its polarization be?

**Physical model.** The pump is σ⁻ light on F = 1 → F′ = 1, which leaves |1,−1⟩ dark ([Optics on the fiber axis](../docs/OPTICS.md#dark-state-pump-on-f--1--f--1)). Its frequency and its power are free of the modulators that make the cooling tones. It may drive the cooling line or the other line of the doublet. On the other line a filter can remove its reflection. The lattice moves the pump transition by about 30 MHz between the axis and the edge of the cloud, so that a pump of one frequency is resonant only at some distances from the axis.

**Numerical protocol.** The quantum trajectories of [chapter 10](../10_trajectories/README.md) gain the pump as one more tone. A map of its detuning and its power comes first, at the settings without the pump. A search of all the settings follows from the best point of the map. Each comparison uses the same atoms and the same random numbers.

**Experimental decision.** Whether an additional laser is worth its hardware, at which wavelength and power, and with which polarization purity. The test is ⟨n⟩ and the population of each ground sublevel with the pump on and off.
