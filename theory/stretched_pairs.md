# Theory: The stretched pairs in a tilted field

<!-- begin nav -->
[← Cooling across the core and two probe tones](two_probe_tones.md) · [Theory](README.md) · [All chapters](../chapters/README.md) · [Index](../docs/INDEX.md) · [1. Three-level model →](../chapters/01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [T.34 The Λ systems of |2′,+2⟩](#t34-the-λ-systems-of-22) · [T.35 Light along the fiber in a tilted field](#t35-light-along-the-fiber-in-a-tilted-field) · [T.36 The sublevel that collects the atoms](#t36-the-sublevel-that-collects-the-atoms) · [T.37 The field sensitivity](#t37-the-field-sensitivity) · [T.38 The strength and the sign of the field](#t38-the-strength-and-the-sign-of-the-field)
<!-- end contents -->

## T.34 The Λ systems of |2′,+2⟩

The clock pair reaches its excited states through F′ = 2 and F′ = 1, which leaves no exact dark state (Sect. T.26). The excited sublevel |2′,+2⟩ of the D1 line has no partner, since F′ = 1 ends at m′ = +1. A Λ system through it has one excitation path and an exact dark state.

The probe drives |1,+1⟩ → |2′,+2⟩ with σ⁺ light. The control has two choices (Fig. T.14a and b). It drives |2,+1⟩ with σ⁺ light or |2,+2⟩ with π light. The three transitions have the dipole factors

```math
|1,+1\rangle: \tfrac12\ (\sigma^+), \qquad |2,+1\rangle: \tfrac16\ (\sigma^+), \qquad |2,+2\rangle: \tfrac13\ (\pi). \qquad (T.53)
```

They are also the probabilities with which |2′,+2⟩ decays into the three sublevels. The decays therefore stay among three ground sublevels, while two thirds of the decays of |2′,0⟩ leave the clock pair (Sect. T.18).

![The two stretched pairs as level schemes, the polarization of the light about the field and the mean occupation against the angle of the field](images/fig14_stretched.png)

*__Fig. T.14. The stretched pairs.__ (a) The pair |1,+1⟩, |2,+1⟩ with circular light in a field 10° from the fiber. (b) The pair |1,+1⟩, |2,+2⟩ in a field 60° from the fiber, with light that has no σ⁻ part about the field. Blue solid arrows are the control and green dashed ones the probe, with every part of their polarization above one percent. The shaded arrows form the Λ system. (c) The shares of σ⁺, σ⁻ and π light about the field. (d) ⟨n⟩ of one atom on the axis for the pair of (a) in a field of <!--v:sp_field-->3<!--/v--> G at Δ/2π = <!--v:sp_delta-->38<!--/v--> MHz.*

On the D2 line σ⁺ light takes |1,+1⟩ to |2′,+2⟩ alone as well, since F′ = 0 and F′ = 1 end at a smaller m′ and F′ = 3 is not reached from F = 1. The control also takes |2,+1⟩ to |3′,+2⟩. The dark state is then exposed through its component in |2,+1⟩ alone, whose weight is (Ω_p/Ω_c)².

## T.35 Light along the fiber in a tilted field

The sublevels are quantized along the magnetic field **B**, and the light in the fiber travels along z with its electric field across z. Let θ_B be the angle between the two axes. A beam with σ⁺ polarization about the fiber axis has the shares

```math
\sigma^+: \frac{(1 + \cos\theta_B)^2}{4}, \qquad \sigma^-: \frac{(1 - \cos\theta_B)^2}{4}, \qquad \pi: \frac{\sin^2\theta_B}{2} \qquad (T.54)
```

of its intensity about the field (Fig. T.14c). A beam with linear polarization in the plane of **B** and z has the share sin²θ_B as π light, and the rest is half σ⁺ and half σ⁻. A beam polarized across that plane is half σ⁺ and half σ⁻ at every angle.

Near the fiber axis circular light is almost pure σ⁺ with a small π part. The first pair requires this polarization. The second pair requires a strong π part of the control, and thus a field nearly across the fiber. At 90° every polarization has equal shares of σ⁺ and σ⁻ light. No light then drives the atoms toward m = +2, and the mirror sublevels |1,−1⟩ and |2,−2⟩ fill as well. The polarization

```math
\mathbf{e} \propto \hat{\mathbf{x}} + i\cos\theta_B\hat{\mathbf{y}} \qquad (T.55)
```

has no σ⁻ part about a field in the plane of x and z. It is circular at 0° and linear at 90°. Between the two it keeps the optical pumping toward m = +2 and gives the probe a π part.

## T.36 The sublevel that collects the atoms

With both beams σ⁺ the light drives every atom toward larger m. The sublevel |2,+2⟩ has no σ⁺ transition on the D1 line and collects the atoms. The π part of the control empties it through |2′,+2⟩. Its Rabi frequency Ω_π and the rate of this pumping are

```math
\frac{\Omega_\pi}{\Omega_c} = 2\tan\frac{\theta_B}{2}, \qquad W_{22} \simeq \frac{\Gamma\Omega_\pi^2}{4\Delta^2} \simeq 4\gamma_+\tan^2\frac{\theta_B}{2}, \qquad (T.56)
```

with γ₊ the width of the narrow resonance (Eq. T.11). At 10° this is <!--v:sp_w10-->7.8 × 10³<!--/v--> s⁻¹ at the settings of Fig. T.14d.

An excited atom reaches |2,+2⟩ before |1,+1⟩ with the probability 2/5. By the same branching it returns there after 2/5 of the photons that empty it. The mean time in |2,+2⟩ per excitation is therefore 2/(3W₂₂). An atom heated by the blue sideband waits there with its quantum before it can be cooled. In the steady state this wait adds to the cooling time 1/A₋ of Eq. (T.22), so that

```math
\langle n\rangle \simeq \left(\frac{\Gamma}{4\Delta}\right)^2\left(1 + \frac{2A_-}{3W_{22}}\right). \qquad (T.57)
```

The first factor is the limit of the Λ system alone (Eq. T.27). Fig. T.14d compares this form with the master equation of the sixteen sublevels. With the transitions of |2′,+2⟩ alone the two agree within <!--v:sp_closed_dev-->28<!--/v--> percent between 4° and 24°.

The tilt also gives the probe a π part, which excites |1,+1⟩ → |F′,+1⟩ out of the dark state, and the same for the control on |2,+1⟩. These excitations grow as θ_B² and lead to |1,0⟩ and |2,0⟩. With every transition ⟨n⟩ is lowest near <!--v:sp_best-->12<!--/v-->°.

**Discussion.** The wait multiplies the limit by the cooling rate. A weaker probe therefore lowers ⟨n⟩ of an atom at rest, as long as the cooling is complete within the time available. In the moving cloud the cooling must act during the short crossings of Sect. T.30, and a weaker probe slows it. The same argument holds for any pair whose decays lead to sublevels outside it.

## T.37 The field sensitivity

The two-photon resonance of a stretched pair moves with the field at first order,

```math
\frac{\partial\nu}{\partial B} \simeq \frac{\mu_B}{h}\left(g_2m_2 - g_1m_1\right), \qquad g_2 = -g_1 = \tfrac12. \qquad (T.58)
```

This is <!--v:sp_slope_along-->1.40<!--/v--> kHz/mG for |1,+1⟩, |2,+1⟩ and <!--v:sp_slope_across-->2.10<!--/v--> kHz/mG for |1,+1⟩, |2,+2⟩. The cooling tolerates a shift of about half the width γ₊/2π. This width is <!--v:sp_width-->46<!--/v--> kHz at the settings of Fig. T.14d, so that the field may deviate by about <!--v:sp_tol_along-->16<!--/v--> and <!--v:sp_tol_across-->11<!--/v--> mG.

The clock pair is far less sensitive, but without a pump it needs the second Λ system near zero field (Sect. T.20). That system moves by <!--v:sp_slope_second-->1.40<!--/v--> kHz/mG as well. The first stretched pair therefore requires the same field stability as the clock scheme without a pump. It works at any field of a few gauss, since a common shift of the two-photon resonance is taken up by the frequency of the modulator. The field must then be uniform over the atoms to <!--v:sp_uniform_low-->0.5<!--/v--> percent at 3 G and to <!--v:sp_uniform_high-->0.03<!--/v--> percent at 50 G.

The lattice light acts like a field when it is not linear. A Stokes parameter S₃/S₀ = 0.1 of this light shifts the pair as <!--v:sp_vector_mG-->17<!--/v--> mG along the fiber would, and the shift varies with the depth across the core ([limitations](../docs/LIMITATIONS.md#polarization-purity)).

## T.38 The strength and the sign of the field

The field also sets how far the cooling tones lie from the transitions that empty the other sublevels. Let B be positive along the axis about which the light is σ⁺. With the pair at the detuning Δ, the π part of the control has the detuning Δ₂₂ from |2,+2⟩ → |2′,+2⟩. The σ⁺ part of the probe has the detuning Δ₁₀ from |1,0⟩ → |2′,+1⟩. To first order in the field

```math
\frac{\Delta_{22}}{2\pi} \simeq \frac{\Delta}{2\pi} + \frac{\mu_BB}{2h}, \qquad \frac{\Delta_{10}}{2\pi} \simeq \frac{\Delta}{2\pi} + \frac{2\mu_BB}{3h}. \qquad (T.59)
```

On the D2 line the second slope is 7μ_B/6h, since the g-factor of F′ = 2 is 2/3 there, compared with 1/6. A field along the axis moves both tones away from these transitions. A field against it moves them closer, while the pair keeps its detuning and its dark state. At −50 G and the settings of Fig. T.14d the two tones lie only <!--v:sp_d22-->2<!--/v--> and <!--v:sp_d10-->9<!--/v--> MHz from resonance. The control and the probe then empty |2,+2⟩ and |1,0⟩ fast (Fig. T.15a).

![The rates at which the cooling tones empty two sublevels and the mean occupation against the field](images/fig15_strong_field.png)

*__Fig. T.15. The pair along the fiber in a strong field,__ 10° from the fiber. (a) The rates at which the π part of the control empties |2,+2⟩ and the σ⁺ part of the probe empties |1,0⟩. (b) ⟨n⟩ of one atom on the axis, from Eq. (T.57) with the detuning Δ₂₂ and from the master equation. The tones keep their Rabi frequencies and their detunings from the pair.*

The wait in |2,+2⟩ of Eq. (T.57) becomes short, and ⟨n⟩ falls to <!--v:sp_n_strong-->3.1 × 10⁻³<!--/v--> at −50 G. This is <!--v:sp_ratio-->5<!--/v--> times less than at +50 G. The cooling light thus pumps the atoms back by itself, without a further tone.
