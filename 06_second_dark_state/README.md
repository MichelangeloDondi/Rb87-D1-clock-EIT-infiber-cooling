# 6. Second dark resonance

<!-- begin nav -->
[← 5. Zeeman and Stark shifts](../05_stark_zeeman/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [7. F′ = 1 interference →](../07_f1_interference/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ falls from 1.680 to 5.0 × 10⁻³ in 10 ms, and 99.6 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 5, this model gives 2.7 × 10⁻², against 2.5 × 10⁻² in the model of chapter 5.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and initial temperatures](details/OPTIMUM.md) · [Fano profile and the two Λ systems](details/FANO.md) · [Magnetic field](details/FIELD.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

The probe and the control drive a second Λ system, |1,0⟩ → |2′,+1⟩ ← |2,+2⟩, which chapters 3 to 5 treat incoherently. This chapter treats it coherently and makes the axial field a setting of either sign. The field moves the second two-photon resonance against that of the clock pair, so that near zero field, at B = <!--v:B-->+52 mG<!--/v-->, the narrow resonances of both Λ systems lie on the red sideband and both pairs cool. Re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain-->5.5<!--/v--> (Table 6.1).

<!-- begin summary -->
| | chapter 5 | chapter 6 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 5 | 2.5 × 10⁻² | — |
| ⟨n⟩ after 10 ms, model of chapter 6 | 2.7 × 10⁻² | 5.0 × 10⁻³ |
| detuning of the control Δ/2π | 23.7 MHz | 49.0 MHz |
| two-photon detuning of the tones δ/2π | +14.7 kHz | +11.6 kHz |
| axial magnetic field B | +3.229 G, held at the clock field | +52 mG |
| EOM: frequency f_EOM, index β | 7735 MHz, 0.451 | 7819 MHz, 0.341 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −900 MHz, 450 MHz | −984 MHz, 492 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.070 µW | 0.129 µW |
<!-- end summary -->

*Table 6.1. The optima of chapters 5 and 6 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The D1 manifold with both dark resonances at the optimum](images/fig1_scheme.png)

*__Fig. 6.1. The D1 manifold with both dark resonances at the optimum.__ The four tones near zero field, with the clock (vermilion) and the second (purple) Λ system coherent.*

![Optimization maps](images/fig2_map.png)

*__Fig. 6.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star).*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 6.3. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time at the optimum and at that of chapter 5, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->1.9<!--/v--> percent.*

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 6.4. Cooling from 100/15, 200/30 and 400/60 µK.__ ⟨n⟩ against time from each initial temperature at its own optimum (a), and the populations P_n of the axial levels from 200/30 µK (b). After 10 ms ⟨n⟩ lies between <!--v:n10_colder-->4.3 × 10⁻³<!--/v--> (100/15 µK) and <!--v:n10_hotter-->5.3 × 10⁻³<!--/v--> (400/60 µK).*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 6.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 0.9 kHz above the red sideband, where S is 1.1 × 10³ times its value at the blue sideband.*
<!-- end fano -->

<!-- begin interference -->
![The two Λ systems](images/fig6_interference.png)

*__Fig. 6.6. The two Λ systems at the optimum.__ The clock (vermilion) and the second (purple) Λ system: moduli (a, b) and phases (c, d) of the amplitudes of the broad and the narrow resonance and of their sum, excitation rates (e), and rates weighted by the populations of the systems (f). Both narrow peaks lie within 2.4 kHz of the red sideband.*
<!-- end interference -->

<!-- begin field -->
![Cooling against the magnetic field](images/fig7_field.png)

*__Fig. 6.7. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms against the axial field B (a, b) and a transverse field B_t (c), and averaged over a quasi-static field noise, against its rms (d). ⟨n⟩ rises by 10 percent at −9 mG and +12 mG from the optimum, and by a factor of 1.23 under an isotropic noise of 10 mG rms.*
<!-- end field -->

<!-- begin highfield -->
![The optimum at high field](images/fig8_highfield.png)

*__Fig. 6.8. The optimum at high field.__ At B = +30.0 G, ⟨n⟩ after 10 ms is 7.8 × 10⁻³. Red marks the transitions out of the leak sublevels that the Zeeman shifts bring near the tones ([details](details/OPTIMUM.md#the-optimum-at-high-field)).*
<!-- end highfield -->

<!-- begin processes -->
![Light shifts and scattering of the clock states](images/fig9_shifts.png)

*__Fig. 6.9. Light shifts and scattering of the clock states by each tone.__ Together the tones shift |1,−1⟩ by −4.0 kHz and |2,+1⟩ by +11.8 kHz.*
<!-- end processes -->

<!-- begin starts -->
![The optimum against the initial temperature](images/fig10_starts.png)

*__Fig. 6.10. The optimum against the initial temperature.__ From 100/15 to 400/60 µK, the probe ratio rises from 0.0509 to 0.0840.*
<!-- end starts -->

[Chapter 7](../07_f1_interference/README.md) adds the paths of both Λ systems through F′ = 1, which interfere with those through F′ = 2.
