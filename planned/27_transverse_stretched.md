# 27. Transverse stretched Λ system

[← All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** With the field across the fiber, a control polarized along the field drives π on |2,+2⟩ → |2′,+2⟩, and a probe polarized across it drives |1,+1⟩ → |2′,+2⟩. Can this stretched Λ system, made with two tones from acousto-optic modulators only, cool the cloud as well as the clock scheme? What field stability does it ask?

**Physical model.** The excited sublevel |2′,+2⟩ has no partner in F′ = 1. The system therefore has one excited state and an exact dark state, without the second path of [Sect. 0.26 of chapter 0](../00_theory/README.md#026-no-exact-dark-state). Its legs have the dipole factors 1/2 and 1/3 ([Stretched states](../DESIGN.md#stretched-states)). Across the field the probe is σ⁺ and σ⁻ in equal parts. Its σ⁻ half also drives |1,+1⟩ → |F′,0⟩ and the mirror system |1,−1⟩, |2,−2⟩ through |2′,−2⟩ ([Transverse magnetic field](../DESIGN.md#transverse-magnetic-field)). With the field at the angle θ_B from the axis ([Sect. 0.17](../00_theory/README.md#017-light-along-the-fiber-and-its-selection-rules)), a probe circularly polarized about the axis carries the fractions

```math
\frac{(1 + \cos\theta_B)^2}{4}, \qquad \frac{(1 - \cos\theta_B)^2}{4}, \qquad \frac{\sin^2\theta_B}{2} \qquad (P1)
```

of its intensity as σ⁺, σ⁻ and π about the field. This favors the system at m = +2 over its mirror. The pair moves with the field by 2.10 kHz/mG, where the clock pair moves at second order ([Sect. 0.16](../00_theory/README.md#016-the-clock-pair-and-the-clock-field)). Two tones 6.83 GHz apart come from two double passes near 1.71 GHz in opposite orders. The probe is launched into the far end of the fiber. Together they remove the electro-optic modulator (EOM) and the bound R ≤ 0.5.

**Numerical protocol.** From the model of Part IV, the tones become coherent on all sixteen sublevels about a field of any direction, with the dipole patterns about the field. One atom on the axis comes first. Then comes the cloud from the default initial temperature. Each is optimized with its own settings, among them θ_B and the ellipticity of the probe. A repumper is added only if atoms remain outside the system. The search reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost and the tolerances to the field, its noise and the polarizations. With the field along the fiber and the clock tones, the coherent model must reproduce chapter 7. Turning the field and the polarizations together about the axis must change nothing.

**Experimental decision.** Whether simpler optics are worth a field held in magnitude and direction by transverse coils homogeneous over the atoms. They also need linear polarizations held along or across it through the fiber. The test is the two-photon resonance of the pair against the field, which also calibrates the field and its noise. It also measures ⟨n⟩ against θ_B. The cost is two gigahertz acousto-optic modulators, transverse coils and a second launch.
