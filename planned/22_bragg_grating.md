# 22. Probe and control separated by a fiber Bragg grating

[← All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** One laser, one electro-optic modulator (EOM) and a retro-reflection through an acousto-optic modulator make all four tones. The tones are tied together through f_EOM, f_A and the back-reflection R ≤ 0.5. A fiber Bragg grating that separates the probe from the control would free their powers and frequencies. How much of the cost of the tied tones would it recover for the cloud?

**Physical model.** With the tones of [Appendix B of chapter 4](../04_eom_aom/APPENDIX.md#b-acousto-optic-modulator-and-back-reflection) and the line strengths 1/12 and 1/4 of the probe and control legs ([Sect. 0.17 of chapter 0](../00_theory/README.md#017-light-along-the-fiber-and-its-selection-rules)), the probe ratio is fixed by the index and the back-reflection,

```math
\frac{\Omega_p}{\Omega_c} \simeq \left(\frac{R}{3}\right)^{1/2}\frac{J_1(\beta)}{J_0(\beta)}, \qquad (P1)
```

and each repumper is a copy of the probe or of the control, displaced by f_EOM or f_A. [Chapter 4](../04_eom_aom/README.md) introduced these ties. There ⟨n⟩ after 10 ms rose to 20 times that of chapter 3, whose four tones were free. From chapter 4 on every optimum sits at the bound R = 0.5. The bound, and not the cooling, sets the back-reflection ([The optimum through the chapters](../docs/CHAPTERS.md#optimized-control-parameters)). A grating that reflects the carrier of the modulated beam and transmits its sideband sends the control into one end of the fiber and the probe into the other. Each has its own power, without the back-reflection and the acousto-optic frequency shift ([Design choices](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). The repumpers must then be made separately, by further acousto-optic modulators or a second radio-frequency tone on the EOM. Control light that leaks into the backward beam travels with the probe. A co-propagating pair scatters without cooling ([Sect. 0.8](../00_theory/README.md#08-the-coupling-of-the-dark-state-to-the-motion)).

**Numerical protocol.** The base is the model of Part IV. The control and the probe have independent powers, and each repumper is a tone of free frequency and power. The settings are Δ, Ω_c and Ω_p. They also include the two-photon detuning, the field and the frequency and power of each repumper. They are searched from the optimum of the base. The search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction in the clock pair, the fraction of atoms lost and the tolerance to a leak of each tone into the other beam. With the tones that the modulators give at the optimum of the base (Eq. (P1)), the code must reproduce the base.

**Experimental decision.** Whether the grating, the further modulators and the launch of the probe into the far end of the fiber are worth their cost. The grating must be held in temperature so that its reflection band stays on the carrier. The test is the extinction of each tone in the wrong beam on a scanning Fabry–Pérot cavity. It also measures ⟨n⟩ against the probe power at a fixed control.
