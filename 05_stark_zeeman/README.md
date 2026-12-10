# 5. Zeeman and Stark shifts

<!-- begin nav -->
[← 4. Single-laser tone generation](../04_eom_aom/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [6. Second dark resonance →](../06_second_dark_state/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ falls from 1.680 to 2.5 × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 4, this model gives 2.6 × 10⁻², against 3.3 × 10⁻² in the model of chapter 4.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and initial temperatures](details/OPTIMUM.md) · [Fano profile](details/FANO.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Chapters 1 to 4 take the sublevels without magnetic field and lattice light. This chapter adds both, and diagonalizes the hyperfine, Zeeman and Stark terms together. A field of B = <!--v:B-->3.229<!--/v--> G along the fiber axis makes the frequency of the clock pair |1,−1⟩ ↔ |2,+1⟩ in the lattice stationary in B, and the lattice of depth U/h = <!--v:U-->11.19<!--/v--> MHz shifts the ground and excited sublevels by different amounts. The optimum of chapter 4 stays nearly in place: re-optimizing lowers the detuning Δ/2π of the control from <!--v:Delta_prev-->28.5<!--/v--> to <!--v:Delta-->23.7<!--/v--> MHz, and ⟨n⟩ after 10 ms by a further factor of <!--v:gain-->1.05<!--/v--> (Table 5.1).

<!-- begin summary -->
| | chapter 4 | chapter 5 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 4 | 3.3 × 10⁻² | — |
| ⟨n⟩ after 10 ms, model of chapter 5 | 2.6 × 10⁻² | 2.5 × 10⁻² |
| detuning of the control Δ/2π | 28.5 MHz | 23.7 MHz |
| two-photon detuning of the tones δ/2π | +15.7 kHz | +14.7 kHz |
| axial magnetic field B | none | +3.229 G, held at the clock field |
| EOM: frequency f_EOM, index β | 7760 MHz, 0.550 | 7735 MHz, 0.451 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −925 MHz, 462 MHz | −900 MHz, 450 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.088 µW | 0.070 µW |
<!-- end summary -->

*Table 5.1. The optima of chapters 4 and 5 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The D1 manifold with the Zeeman and Stark shifts at the optimum](images/fig1_scheme.png)

*__Fig. 5.1. The D1 manifold with the Zeeman and Stark shifts at the optimum.__ The scheme shows all sixteen D1 sublevels at the clock field and in the lattice light, with the four tones of one laser. Each level stands at its shifted energy beside its light-free position, and the enlarged panels show the Zeeman splitting and the Stark shift of each hyperfine level. <!--v:annotations-->Red marks what this chapter adds: the Stark shift of F′ = 1 in panel (c) and the Zeeman splitting of its sublevels.<!--/v-->*

![Optimization maps](images/fig2_map.png)

*__Fig. 5.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). With a weak probe far from resonance, ⟨n⟩ does not reach its stationary value within 10 ms.*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 5.3. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time from 200/30 µK, at the optimum and at that of chapter 4, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.5<!--/v--> percent.*

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 5.4. Cooling from 100/15, 200/30 and 400/60 µK.__ ⟨n⟩ against time from each initial temperature at its own optimum (a), and the populations P_n of the axial levels from 200/30 µK (b). After 10 ms ⟨n⟩ lies between <!--v:n10_colder-->2.3 × 10⁻²<!--/v--> (100/15 µK) and <!--v:n10_hotter-->2.7 × 10⁻²<!--/v--> (400/60 µK).*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 5.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 6.7 kHz above the red sideband, where S is 282 times its value at the blue sideband.*
<!-- end fano -->

<!-- begin processes -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 5.6. Light shifts and scattering of the clock states by each tone.__ Together the tones shift |1,−1⟩ by −1.6 kHz and |2,+1⟩ by +6.3 kHz.*
<!-- end processes -->

<!-- begin starts -->
![The optimum against the initial temperature](images/fig7_starts.png)

*__Fig. 5.7. The optimum against the initial temperature.__ From 100/15 to 400/60 µK, the probe ratio rises from 0.0719 to 0.115.*
<!-- end starts -->

[Chapter 6](../06_second_dark_state/README.md) treats the second Λ system of the probe and the control coherently, with the magnetic field as a further setting of either sign.
