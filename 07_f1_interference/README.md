# 7. F′ = 1 interference

<!-- begin nav -->
[← 6. Second dark resonance](../06_second_dark_state/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [8. Frozen three-dimensional cloud →](../08_cloud/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the default initial temperature, the mean axial occupation ⟨n⟩ falls from 1.680 to 5.17 × 10⁻³ in 10 ms, and 99.5 percent of the atoms end in the axial ground level. With the tones and the field of the optimum of chapter 6, this model gives 5.38 × 10⁻³, against 4.97 × 10⁻³ in the model of chapter 6.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and initial temperatures](details/OPTIMUM.md) · [Fano profile and the two Λ systems](details/FANO.md) · [Magnetic field](details/FIELD.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Chapters 3 to 6 eliminate the couplings to F′ = 1 adiabatically. This chapter adds the paths through |1′,0⟩ and |1′,+1⟩ coherently to those through |2′,0⟩ and |2′,+1⟩, in both Λ systems: the two paths of each system interfere, and neither system keeps an exact dark state. The paths through F′ = 1 lie <!--v:hfs-->816.66<!--/v--> MHz further from resonance than those through F′ = 2, and re-optimizing lowers the detuning Δ/2π of the control from <!--v:Delta_prev-->49.0<!--/v--> to <!--v:Delta-->45.4<!--/v--> MHz and raises the axial field from <!--v:B_prev-->+0.052<!--/v--> to <!--v:B-->+0.059<!--/v--> G (Table 7.1).

<!-- begin summary -->
| | chapter 6 | chapter 7 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 6 | 4.97 × 10⁻³ | — |
| ⟨n⟩ after 10 ms, model of chapter 7 | 5.38 × 10⁻³ | 5.17 × 10⁻³ |
| detuning of the control Δ/2π | 49.0 MHz | 45.4 MHz |
| two-photon detuning of the tones δ/2π | +11.6 kHz | +24.8 kHz |
| axial magnetic field B | +0.052 G | +0.059 G |
| electro-optic modulator: frequency f_EOM, index β | 7819.1 MHz, 0.341 | 7809.7 MHz, 0.333 |
| frequency shift f_A of the acousto-optic modulator, its drive frequency \|f_A\|/2; back-reflection R | −984.4 MHz, 492.2 MHz; 0.50 | −975.0 MHz, 487.5 MHz; 0.50 |
| forward power at the atoms | 0.129 µW | 0.125 µW |
<!-- end summary -->

*Table 7.1. The optima of chapters 6 and 7 for the default initial temperature, <!--v:T_radial-->200<!--/v--> µK radial and <!--v:T_axial-->30<!--/v--> µK axial.*

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*Figure 7.1. The sixteen D1 sublevels and the four tones at the optimum. Each Λ system is coherent through both excited hyperfine levels: the clock system (vermilion) through |2′,0⟩ and |1′,0⟩, the second (purple) through |2′,+1⟩ and |1′,+1⟩. <!--v:annotations-->Red marks what this chapter adds: the paths through |1′,0⟩ and |1′,+1⟩, now coherent.<!--/v-->*

![Optimization maps](images/fig2_map.png)

*Figure 7.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). At a small probe ratio, ⟨n⟩ does not reach its stationary value within 10 ms.*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 7.3. ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 6, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->2.2<!--/v--> percent.*

![Cooling from the three initial temperatures](images/fig4_dynamics.png)

*Figure 7.4. ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). After 10 ms ⟨n⟩ lies between <!--v:n10_colder-->4.53 × 10⁻³<!--/v--> (colder) and <!--v:n10_hotter-->5.50 × 10⁻³<!--/v--> (hotter).*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 7.5. The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 0.1 kHz below the red sideband, where S is 834 times its value at the blue sideband.*
<!-- end fano -->

<!-- begin interference -->
![The two Λ systems](images/fig6_interference.png)

*Figure 7.6. The clock (vermilion) and the second (purple) Λ system at the optimum: moduli (a, b) and phases (c, d) of the amplitudes through F′ = 2, through F′ = 1 and of their sum, excitation rates (e), and rates weighted by the populations of the systems (f). The path through F′ = 1 leaves neither system an exact dark state.*
<!-- end interference -->

<!-- begin field -->
![Cooling against the magnetic field](images/fig7_field.png)

*Figure 7.7. ⟨n⟩ after 10 ms against the axial field B (a, b), and averaged over a quasi-static axial field noise, against its rms (c). ⟨n⟩ rises by 10 percent at −10 mG and +10 mG from the optimum, and by a factor of 1.11 under an axial noise of 10 mG rms.*
<!-- end field -->


[Chapter 8](../08_cloud/README.md) spreads the atoms across the fiber core, where the lattice and the cooling beams are weaker.
