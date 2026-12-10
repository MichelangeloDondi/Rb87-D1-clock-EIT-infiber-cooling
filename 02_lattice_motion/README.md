# 2. Lattice-site motion

<!-- begin nav -->
[← 1. Three-level model](../01_three_level/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [3. D1 manifold →](../03_d1_manifold/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ falls from 1.680 to 8.3 × 10⁻⁴ in 10 ms, and more than 99.9 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 1, this model gives 9.8 × 10⁻², against 1.0 × 10⁻⁴ in the model of chapter 1.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and initial temperatures](details/OPTIMUM.md) · [Fano profile](details/FANO.md) · [Anharmonic red sidebands](details/SIDEBANDS.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Chapter 1 treats the axial motion as a harmonic oscillator. In the lattice site, the potential U sin²(k_t z) of the standing wave, the level spacing decreases by about one lattice-photon recoil energy, E_r/h = <!--v:recoil-->2.03<!--/v--> kHz, per quantum, so that the red sideband of each level lies at its own frequency, while the narrow resonance is only a few kilohertz wide. This chapter replaces the oscillator with the bound states of the site and re-optimizes the four settings. The optimum moves to a smaller detuning and a stronger probe, which widen the narrow resonance from <!--v:width1-->7.80<!--/v--> to <!--v:width2-->17.73<!--/v--> kHz, so that it covers the red sidebands of more levels, at the cost of a higher limit (Γ/4Δ)² (Table 2.1).

<!-- begin summary -->
| | chapter 1 | chapter 2 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 1 | 1.0 × 10⁻⁴ | — |
| ⟨n⟩ after 10 ms, model of chapter 2 | 9.8 × 10⁻² | 8.3 × 10⁻⁴ |
| detuning of the control Δ/2π | 244.1 MHz | 104.1 MHz |
| two-photon detuning of the tones δ/2π | +30.8 kHz | +25.8 kHz |
| control: Ω_c/2π, power | 18.02 MHz, 0.68 µW | 11.61 MHz, 0.28 µW |
| probe: Ω_p/2π, power | 0.245 MHz, 0.37 nW | 0.519 MHz, 1.68 nW |
<!-- end summary -->

*Table 2.1. The optima of chapters 1 and 2 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![Red sidebands of the lattice site](images/fig1_sidebands.png)

*__Fig. 2.1. Red sidebands of the lattice site.__ The red-sideband frequency of each axial level in the harmonic oscillator and in the lattice site, with the narrow resonance at the optima of chapters 1 and 2 (a), and the cooling rate per quantum that the narrow resonance gives each level of the site (b). The resonance of chapter 1 covers only the lowest red sidebands. <!--v:annotations-->Red marks what this chapter adds: the red sideband of the anharmonic site and the loss above its bound levels.<!--/v-->*

![Optimization maps](images/fig2_map.png)

*__Fig. 2.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star).*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 2.3. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time from 200/30 µK, at the optimum and at that of chapter 1, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->10.7<!--/v--> percent.*

![Cooling dynamics from each initial temperature](images/fig4_dynamics.png)

*__Fig. 2.4. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ ⟨n⟩ against time from each initial temperature at its own optimum (a), and the populations P_n of the axial levels from 200/30 µK (b). After 10 ms ⟨n⟩ lies between <!--v:n10_colder-->2.3 × 10⁻⁴<!--/v--> (100/15 µK) and <!--v:n10_hotter-->1.7 × 10⁻³<!--/v--> (400/60 µK).*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 2.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 2.5 kHz below the red sideband, where S is 5.8 × 10³ times its value at the blue sideband.*
<!-- end fano -->

<!-- begin starts -->
![The optimum against the initial temperature](images/fig6_starts.png)

*__Fig. 2.6. The optimum against the initial temperature.__ From 100/15 to 400/60 µK, the probe ratio rises from 0.0216 to 0.0694.*
<!-- end starts -->

[Chapter 3](../03_d1_manifold/README.md) replaces the Λ system with the sixteen sublevels of the D1 line. From chapter 3 on, the axial motion is that of the site.
