# 4. Single-laser tone generation

<!-- begin nav -->
[← 3. D1 manifold](../03_d1_manifold/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [5. Zeeman and Stark shifts →](../05_stark_zeeman/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ falls from 1.680 to 3.3 × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 3, this model gives 1.5 × 10⁻¹, against 1.7 × 10⁻³ in the model of chapter 3.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and initial temperatures](details/OPTIMUM.md) · [Fano profile](details/FANO.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

One laser supplies the four tones of chapter 3: a fiber electro-optic modulator (EOM) adds a sideband at the frequency f_EOM to the forward beam, which returns through an acousto-optic modulator (AOM) passed twice, shifted in frequency by f_A, with the fraction R of its power. The probe and the control then fix the two repumpers, and the eight settings of chapter 3 reduce to six. Re-optimizing moves the detuning Δ/2π of the control from <!--v:Delta_prev-->80.8<!--/v--> to <!--v:Delta-->28.5<!--/v--> MHz and takes R at its bound. With these settings, ⟨n⟩ after 10 ms is <!--v:factor-->20<!--/v--> times that of chapter 3 (Table 4.1).

<!-- begin summary -->
| | chapter 3 | chapter 4 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 3 | 1.7 × 10⁻³ | — |
| ⟨n⟩ after 10 ms, model of chapter 4 | 1.5 × 10⁻¹ | 3.3 × 10⁻² |
| detuning of the control Δ/2π | 80.8 MHz | 28.5 MHz |
| two-photon detuning of the tones δ/2π | +58.4 kHz | +15.7 kHz |
| EOM: frequency f_EOM, index β | — | 7760 MHz, 0.550 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | — | −925 MHz, 462 MHz |
| back-reflection R | — | 0.50 |
| forward power at the atoms | — | 0.088 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +0.0 MHz, +10.0 MHz | +1770.2 MHz, −79.8 MHz |
<!-- end summary -->

*Table 4.1. The optima of chapters 3 and 4 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The D1 manifold with the four tones of one laser at the optimum](images/fig1_scheme.png)

*__Fig. 4.1. The D1 manifold with the four tones of one laser at the optimum.__ The scheme shows all sixteen D1 sublevels, with the control and the F = 1 repumper in the forward beam (solid) and the F = 2 repumper and the probe in the backward beam (dashed). The F = 1 repumper, tied to the probe, lies <!--v:rep1-->+1770.2<!--/v--> MHz from |1,+1⟩ → |1′,0⟩. <!--v:annotations-->Red marks what this chapter adds: the F = 1 repumper, now tied to the probe by the EOM and the AOM of one laser.<!--/v-->*

![Optimization maps](images/fig2_map.png)

*__Fig. 4.2. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). With a weak probe far from resonance, ⟨n⟩ does not reach its stationary value within 10 ms.*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 4.3. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time from 200/30 µK, at the optimum and at that of chapter 3, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.4<!--/v--> percent.*

![Cooling from each initial temperature](images/fig4_dynamics.png)

*__Fig. 4.4. Cooling from 100/15, 200/30 and 400/60 µK.__ ⟨n⟩ against time from each initial temperature at its own optimum (a), and the populations P_n of the axial levels from 200/30 µK (b). After 10 ms ⟨n⟩ lies between <!--v:n10_colder-->3.0 × 10⁻²<!--/v--> (100/15 µK) and <!--v:n10_hotter-->3.6 × 10⁻²<!--/v--> (400/60 µK).*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 4.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 8.2 kHz above the red sideband, where S is 394 times its value at the blue sideband.*
<!-- end fano -->

<!-- begin processes -->
![Light shifts and scattering of the clock states](images/fig6_shifts.png)

*__Fig. 4.6. Light shifts and scattering of the clock states by each tone.__ Together the tones shift |1,−1⟩ by −1.4 kHz and |2,+1⟩ by +7.6 kHz.*
<!-- end processes -->

<!-- begin starts -->
![The optimum against the initial temperature](images/fig7_starts.png)

*__Fig. 4.7. The optimum against the initial temperature.__ From 100/15 to 400/60 µK, the probe ratio rises from 0.0878 to 0.142.*
<!-- end starts -->

[Chapter 5](../05_stark_zeeman/README.md) adds the Zeeman and Stark shifts of the sublevels, at the field where the frequency of the clock transition is stationary.
