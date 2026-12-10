# 3. D1 manifold

<!-- begin nav -->
[← 2. Lattice-site motion](../02_lattice_motion/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [4. Single-laser tone generation →](../04_eom_aom/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ falls from 1.680 to 1.7 × 10⁻³ in 10 ms, and 99.9 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 2, this model gives 3.6 × 10⁻³, against 8.3 × 10⁻⁴ in the model of chapter 2.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and initial temperatures](details/OPTIMUM.md) · [Fano profile](details/FANO.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Chapters 1 and 2 treat a closed Λ system, while |2′,0⟩ decays to three further sublevels of 5S₁/₂, so that two thirds of its decays leave the clock pair. This chapter replaces the Λ system with the sixteen sublevels of the D1 line, without field and trap light, and adds two repumping tones, which return the atoms to the clock pair. The dark resonance through |2′,0⟩ stays coherent, and every other coupling enters through its light shift and scattering rate. Re-optimizing the four tones gains most through the repumpers, and the off-resonant scattering of the dark state, mostly by the <!--v:dominant-->control<!--/v-->, heats the motion (Table 3.1).

<!-- begin summary -->
| | chapter 2 | chapter 3 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 2 | 8.3 × 10⁻⁴ | — |
| ⟨n⟩ after 10 ms, model of chapter 3 | 3.6 × 10⁻³ | 1.7 × 10⁻³ |
| detuning of the control Δ/2π | 104.1 MHz | 80.8 MHz |
| two-photon detuning of the tones δ/2π | +25.8 kHz | +58.4 kHz |
| control: Ω_c/2π, power | 11.61 MHz, 0.28 µW | 10.19 MHz, 0.22 µW |
| probe: Ω_p/2π, power | 0.519 MHz, 1.68 nW | 0.537 MHz, 1.80 nW |
| F = 1 repumper: detuning from \|1,+1⟩ → \|1′,0⟩, Ω/2π, power | — | +0.00 MHz, 0.340 MHz, 0.72 nW |
| F = 2 repumper: detuning from \|2,−1⟩ → \|1′,0⟩, Ω/2π, power | — | +10.00 MHz, 0.708 MHz, 1.05 nW |
<!-- end summary -->

*Table 3.1. The optima of chapters 2 and 3 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The D1 manifold with the four tones at the optimum](images/fig1_scheme.png)

*__Fig. 3.1. The D1 manifold with the four tones at the optimum.__ Each of the sixteen D1 sublevels carries its population after 10 ms. The control and the probe drive the clock Λ system through |2′,0⟩ (vermilion), whose dark state is shaded, and every other transition their polarizations allow. The repumpers lie near the transitions to F′ = 1. <!--v:annotations-->Red marks what this chapter adds: (i) the 13 further sublevels and (ii) F′ = 1, where the probe and the control drive the clock states to |1′,0⟩, 817 MHz below |2′,0⟩: a second resonance, through which the dark state is no longer fully dark.<!--/v-->*

![Optimization maps](images/fig2_map.png)

*__Fig. 3.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star).*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 3.3. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time from 200/30 µK, at the optimum and at that of chapter 2, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->8.7<!--/v--> percent.*

![Cooling dynamics from each initial temperature](images/fig4_dynamics.png)

*__Fig. 3.4. Cooling dynamics from 100/15, 200/30 and 400/60 µK.__ ⟨n⟩ against time from each initial temperature at its own optimum (a), and the populations P_n of the axial levels from 200/30 µK (b). After 10 ms ⟨n⟩ lies between <!--v:n10_colder-->1.4 × 10⁻³<!--/v--> (100/15 µK) and <!--v:n10_hotter-->2.3 × 10⁻³<!--/v--> (400/60 µK).*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 3.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 1.4 kHz below the red sideband, where S is 3.5 × 10³ times its value at the blue sideband.*
<!-- end fano -->

<!-- begin processes -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 3.6. Light shifts and scattering of the clock states by each tone.__ Together the tones shift |1,−1⟩ by −7.8 kHz and |2,+1⟩ by +28.8 kHz.*
<!-- end processes -->

<!-- begin starts -->
![The optimum against the initial temperature](images/fig7_starts.png)

*__Fig. 3.7. The optimum against the initial temperature.__ From 100/15 to 400/60 µK, the probe ratio rises from 0.0414 to 0.0731.*
<!-- end starts -->

[Chapter 4](../04_eom_aom/README.md) derives the four tones from one laser, which ties their frequencies and powers together.
