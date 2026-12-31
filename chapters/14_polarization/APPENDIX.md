# Appendix 14. Elliptical light

<!-- begin nav -->
[← 13. Optical pumping by a second tone on the EOM](../13_second_drive/README.md) · [14. Polarization purity](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [15. Raman thermometry →](../15_raman_thermometry/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. One tone with two circular components](#a-one-tone-with-two-circular-components) · [B. The settings of elliptical light](#b-the-settings-of-elliptical-light) · [C. The coherent model](#c-the-coherent-model) · [D. The search](#d-the-search) · [E. The common search](#e-the-common-search) · [F. The direction of the ellipses](#f-the-direction-of-the-ellipses)
<!-- end contents -->

## A. One tone with two circular components

A tone of amplitude Ω₀ whose polarization is an ellipse about the field has the two circular components

```math
\boldsymbol{\Omega} = \Omega_0\left(\hat{e}_{q} + \sqrt{\varepsilon} e^{i\varphi} \hat{e}_{-q}\right), \qquad \varepsilon = 10^{-X/10}, \qquad (14.1)
```

where q = ±1 is the intended polarization and X the extinction ratio in decibels. The phase φ is 2qα, with α the angle of the long axis of the ellipse from the linear polarization of the lattice. The amplitude of a transition |F, m⟩ → |F′, m′⟩ is the sum of both components.

The forward and the returned beam have an ellipse each. On the D1 line no term singles out a direction across the fiber, so that ⟨n⟩ depends on the angle between the two ellipses alone. On the D2 line the polarization of the lattice does. The tensor light shift mixes excited sublevels whose m differ by two, and both components may reach the same eigenstate. Their amplitudes then interfere, which gives the effect of the opposite component a part linear in √ε. This part changes its sign when the ellipse turns by 90 degrees.

The angles are not known in an apparatus, and the clouds of this chapter are means over them. A cloud on the D2 line is the mean over both ellipses along the polarization of the lattice and both across it. Near zero field each beam takes the two directions independently. [`VALIDATION.md`](VALIDATION.md#b-the-angles-of-the-ellipses) compares these means with those over a finer grid of angles, and [Appendix F](#f-the-direction-of-the-ellipses) treats the angle between the two ellipses.

## B. The settings of elliptical light

The settings keep the meaning that they have in the earlier chapters. The two-photon detuning δ_eff refers to the light-shifted clock states ([Eq. (A5) of chapter 3](../03_d1_manifold/APPENDIX.md)),

```math
\delta_\mathrm{eff} = \delta + \frac{\delta E_{|1,-1\rangle} - \delta E_{|2,+1\rangle}}{\hbar}, \qquad (14.2)
```

and the light shifts δE now hold both components of every tone. The opposite component of the control shifts |2,+1⟩ through |2′,+2⟩, for instance. At 10 dB the frequency of the probe follows by up to <!--v:shift-->70<!--/v--> kHz. All the powers are scaled so that the control keeps its Rabi frequency on |2,+1⟩ → |2′,0⟩. The intended component thus keeps its power, and the total power is higher by the share ε, 1 percent at 20 dB and 10 percent at 10 dB. A laboratory does the same when it tunes the modulator and the power for the lowest ⟨n⟩.

## C. The coherent model

Both components of one tone have the same frequency. They link two ground sublevels of one hyperfine level whose m differ by two through one excited sublevel. The σ⁻ part of the probe also forms a further Λ system with the control, |1,−1⟩ and |2,−1⟩ through |2′,−2⟩. The model of the earlier chapters holds the coherence of the first two Λ systems alone and would lose these. This chapter therefore uses on both lines the model that keeps every sublevel in one density matrix ([Appendix 11](../11_d2_line/APPENDIX.md)). The probe acts on every sublevel of F = 1 and the control on every sublevel of F = 2, with both components in the Hamiltonian. Every other tone is eliminated. Its light shift and its decay are matrices between the sublevels that it links,

```math
S_{gg'} = \tfrac{1}{4}\left(\Omega_g^* c_{g'} + c_g^*\Omega_{g'}\right), \qquad K_{gg'} = \Gamma c_g^* c_{g'}, \qquad c_g = \frac{\Omega_g/2}{D_g + i\Gamma_g/2}, \qquad (14.3)
```

with D_g the detuning of the transition out of g and Γ_g its saturated width. The trajectories follow the same model at every distance from the axis.

A pump on the other line of the doublet acts through its rates and light shifts alone. The coherence between two sublevels that it links is left out. At the clock field these sublevels lie 4.5 MHz apart, far more than the rate of the pump.

## D. The search

A round of the search evaluates the two neighbors of every setting that moves, and the joint step that the parabola through each three points predicts ([`core/ensemble.py`](../../core/ensemble.py)). All points follow the same atoms with the same random numbers, at the same angles of the ellipses. Their value is ⟨n⟩ averaged between 7 and 10 ms and over the angles. The round moves to its lowest point when that lies below the center by more than the standard error of the paired difference. The search ends when it stays, or after two rounds. It starts at the lowest point of Figs. 14.2 and 14.5 at 20 dB, or at the settings of chapters 10 and 11 for a cloud without a pump.

## E. The common search

In Fig. 14.6 every setting of the tones and of the field moves, eight to eleven for each configuration, and the returned fraction stays at its limit. The search lowers the fast estimate of [chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate). It starts from the settings that chapters 17, 28, 32 and 38 found in pure and in impure light and from those that it finds at the other ratios, and it passes twice through the four ratios. A further search on the D2 line starts from the settings that chapters 24 and 33 found for the same conditions. At the end the settings of each ratio are tried at the three others once more.

Where two families of settings have nearly the same estimate, the clouds with the lowest ⟨n⟩ decide. This choice lowers the value. For k families with the same true n and clouds of the standard error s the lowest of the k values is on average

```math
\langle \min(n_1, \ldots, n_k) \rangle = n - e_k s, \qquad e_2 = 0.56, \quad e_3 = 0.85. \qquad (14.4)
```

The ⟨n⟩ of the pages therefore comes from <!--v:fresh_clouds-->24<!--/v--> further clouds of 1100 atoms, half of them for each of the two phases of the ellipse. They hold other atoms and took no part in the choice. Their ⟨n⟩ is <!--v:fresh_ratio-->1.01<!--/v--> ± <!--v:fresh_ratio_error-->0.01<!--/v--> times that of the clouds that chose, on average over the configurations and the ratios. Their spread gives the error.

For sites with several atoms the estimate and the clouds hold the collisions of [chapter 23](../23_density/README.md). The partners of an atom keep their radial temperature of 200 µK. The search starts again for 1.4 and for 14 partners, as in clouds of 10⁴ and of 10⁵ atoms. Eight clouds with 24 axial levels give ⟨n⟩ for each of them, since a collision can give several quanta.

The module [`core/optima.py`](../../core/optima.py) holds the nine configurations, which chapters 25, 26 and 28 use as well.

## F. The direction of the ellipses

The control and the probe couple |1,0⟩ and |2,0⟩ on two paths. The first one leads through m′ = +1, with the intended component of the probe and the opposite one of the control. The second one leads through m′ = −1, with the opposite component of the probe and the intended one of the control. For each F′ the products of the dipole factors of the two paths are equal, with opposite signs. With the phases of Eq. (14.1) their sum is

```math
\Omega_2 \propto \sqrt{\varepsilon} \Omega_p \Omega_c \left(e^{2i\alpha_c} - e^{2i\alpha_p}\right), \qquad |\Omega_2|^2 \propto 4\varepsilon \Omega_p^2 \Omega_c^2 \sin^2(\alpha_p - \alpha_c), \qquad (14.5)
```

where α_c and α_p are the angles of the long axes of the ellipses of the forward and of the returned beam. The coupling vanishes for ellipses in the same direction and is largest for crossed ones. The transition |1,0⟩ → |2,0⟩ depends on the field in second order only, as that of the clock pair does. In the light for 10 dB near <!--v:opp_field_near-->7<!--/v--> G the probe lies <!--v:zero_below-->163 to 223<!--/v--> kHz below the resonance of this transition, with the light shifts by every tone, for atoms up to 12 µm from the axis. The red sideband lies <!--v:zero_sideband-->216 to 301<!--/v--> kHz below this resonance. The light therefore cools the atoms in |1,0⟩ while they wait for the pump. At 25 G the probe is <!--v:zero_below_high-->347 to 434<!--/v--> kHz below this resonance, and the coupling has no effect.

The returned beam passes the quarter-wave plate in front of the mirror twice, so that the plate acts as a half-wave plate. With its axis at the angle α_w it returns an ellipse at α_p = 2α_w − α_c, with the same extinction ratio. A plate along the long axis of the forward ellipse gives ellipses in the same direction, and one turned by 45° from there gives crossed ones.
