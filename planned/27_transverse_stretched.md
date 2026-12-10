# 27. Transverse stretched Λ system

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** With the field across the fiber, a control polarized along the field drives π on |2,+2⟩ → |2′,+2⟩, and a probe polarized across it drives |1,+1⟩ → |2′,+2⟩. Can this stretched Λ system, made with two tones from acousto-optic modulators only, cool the cloud as well as the clock scheme, and what field stability does it ask?

**The physics.** The excited sublevel |2′,+2⟩ has no partner in F′ = 1, so that the system has one excited state and an exact dark state, without the second path of [chapter 0, Sect. 0.26](../00_theory/details/TWO_PATHS.md#026-no-exact-dark-state). Its legs have the dipole factors 1/2 and 1/3 ([Stretched states](../DESIGN.md#stretched-states)). Across the field the probe is σ⁺ and σ⁻ in equal parts, and its σ⁻ half also drives |1,+1⟩ → |F′,0⟩ and the mirror system |1,−1⟩, |2,−2⟩ through |2′,−2⟩ ([A field across the fiber](../DESIGN.md#a-field-across-the-fiber)). With the field at the angle θ_B from the axis ([Sect. 0.17](../00_theory/details/SUBLEVELS.md#017-light-along-the-fiber-and-its-selection-rules)), a probe circularly polarized about the axis carries the fractions

```math
\frac{(1 + \cos\theta_B)^2}{4}, \qquad \frac{(1 - \cos\theta_B)^2}{4}, \qquad \frac{\sin^2\theta_B}{2} \qquad (P1)
```

of its intensity as σ⁺, σ⁻ and π about the field, which favors the system at m = +2 over its mirror. The pair moves with the field by 2.10 kHz/mG, where the clock pair moves at second order ([Sect. 0.16](../00_theory/details/SUBLEVELS.md#016-the-clock-pair-and-the-clock-field)). Two tones 6.83 GHz apart, from two double passes near 1.71 GHz in opposite orders, with the probe launched into the far end of the fiber, remove the electro-optic modulator (EOM) and the bound R ≤ 0.5.

**The plan.** From the model completed in Part IV, the tones become coherent on all sixteen sublevels about a field of any direction, with the dipole patterns about the field. One atom on the axis comes first, then the cloud from the default initial temperature, each optimized with its own settings, θ_B and the ellipticity of the probe among them, with a repumper only if atoms remain outside the system. The search reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction of atoms lost and the tolerances to the field, its noise and the polarizations. With the field along the fiber and the clock tones, the coherent model must reproduce chapter 7, and turning the field and the polarizations together about the axis must change nothing.

**What it will tell the experiment.** Whether simpler optics are worth a field held in magnitude and direction, by transverse coils homogeneous over the atoms, and linear polarizations held along or across it through the fiber. The test is the two-photon resonance of the pair against the field, which also calibrates the field and its noise, and ⟨n⟩ against θ_B. The cost is two gigahertz acousto-optic modulators, transverse coils and a second launch.
