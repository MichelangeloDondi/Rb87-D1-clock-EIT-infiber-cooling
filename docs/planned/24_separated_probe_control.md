# 24. Probe and control separated before the fiber

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** One laser, one electro-optic modulator (EOM) and a retro-reflection through an acousto-optic modulator make all four tones. The tones are tied together through f_EOM, f_A and the back-reflection R ≤ 0.5. Separating the probe and the control before the fiber would free their powers and frequencies without the back-reflection. [Design choices](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift) lists the configurations that do so. [Optics on the fiber axis](../OPTICS.md) computes one of them for one atom on the axis, with the probe from an EOM in its own arm. How much of the cost of the tied tones would each recover for the cloud?

**Physical model.** With the tones of [Appendix B of chapter 4](../../chapters/04_eom_aom/APPENDIX.md#b-acousto-optic-modulator-and-back-reflection) and the line strengths 1/12 and 1/4 of the probe and control legs ([Sect. T.17 of the theory](../../theory/d1_line.md#t17-light-along-the-fiber-and-its-selection-rules)), the probe ratio is fixed by the index and the back-reflection,

```math
\frac{\Omega_p}{\Omega_c} \simeq \left(\frac{R}{3}\right)^{1/2}\frac{J_1(\beta)}{J_0(\beta)}, \qquad (P1)
```

and each repumper is a copy of the probe or of the control, displaced by f_EOM or f_A. [Chapter 4](../../chapters/04_eom_aom/README.md) introduced these ties. There ⟨n⟩ after 10 ms rose to 20 times that of chapter 3, whose four tones were free. From chapter 4 on every optimum sits at the bound R = 0.5 ([Fig. 11 of the README](../../README.md#optimal-settings-through-the-chapters)). A grating that reflects the carrier of the modulated beam and transmits its sideband sends the control into one end of the fiber and the probe into the other. Each has its own power, without the back-reflection and the acousto-optic frequency shift ([Design choices](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). The repumpers must then be made separately, by further acousto-optic modulators or a second radio-frequency tone on the EOM. Control light that leaks into the backward beam travels with the probe. A co-propagating pair scatters without cooling ([Sect. T.8](../../theory/motion.md#t8-the-coupling-of-the-dark-state-to-the-motion)). A fiber coupler with the EOM on one arm is a second route. Its splitting ratio, the modulator and each arm's losses set the tone powers. At a zero of J₀(β) the carrier of the modulated arm vanishes, and an error in β restores part of it. The table gives what else enters the fiber in each configuration.

| Configuration | What else enters the fiber |
|---|---|
| Back-reflection | The other orders of the EOM, in both directions |
| EOM at the first zero of J₀ | The other orders of the EOM, and the carrier that an error in β restores |
| Fiber Bragg grating | The other orders of the EOM, and the carrier that the grating transmits |
| Single-sideband modulator | The carrier and the −1 sideband that its finite extinction leaves, and its −3 order |
| Unbalanced Mach–Zehnder interferometer | The other orders of the EOM in each port, and the leak that its visibility sets |
| Filter cavity | The other orders of the EOM that it reflects, and the part of the carrier that it transmits |
| Injection lock | The carrier and the other orders of the EOM that the second laser does not suppress |

**Numerical protocol.** The base is the model of Part IV. The control and the probe have independent powers, and each repumper is a tone of free frequency and power. The settings are Δ, Ω_c and Ω_p. They also include the two-photon detuning, the field and the frequency and power of each repumper. They are searched from the optimum of the base. The search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction in the clock pair, the fraction of atoms lost and the tolerance to a leak of each tone into the other beam. Each configuration is computed with the further tones that the table lists. The coupler is computed with the EOM on either arm. With the tones that the modulators give at the optimum of the base (Eq. (P1)), the code must reproduce the base.

**Experimental decision.** Whether a separation is worth its cost against the back-reflection, and which one. Each needs the launch of the probe into the far end of the fiber and separate repumpers. The grating must be held in temperature so that its reflection band stays on the carrier. The filter cavity and the second laser must each stay locked to the +1 sideband. The test is the extinction of each tone in the wrong beam on a scanning Fabry–Pérot cavity. It also measures ⟨n⟩ against the probe power at a fixed control.
