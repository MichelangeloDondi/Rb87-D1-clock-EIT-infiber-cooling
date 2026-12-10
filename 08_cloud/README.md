# 8. Frozen three-dimensional cloud

<!-- begin nav -->
[← 7. F′ = 1 interference](../07_f1_interference/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [9. Radial motion →](../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ falls from 2.497 to 1.0 × 10⁻¹ in 10 ms, and 93 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 7, this model gives 1.1, against 5.2 × 10⁻³ in the model of chapter 7.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and cooling dynamics](details/OPTIMUM.md) · [Fano profile](details/FANO.md) · [Cooling across the core](details/SITES.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Up to chapter 7 every atom sits on the fiber axis. This chapter spreads the atoms of the thermal cloud across the core and freezes them there: an atom at the distance r from the axis sees the LP01 intensity profile p(r) in every beam, a shallower lattice site and weaker cooling beams, while the tones keep the frequencies set on the axis. Optimized for the cloud, the detuning Δ/2π of the control falls from <!--v:Delta_prev-->45.4<!--/v--> to <!--v:Delta-->32.4<!--/v--> MHz and the probe ratio Ω_p/Ω_c rises from <!--v:ratio_prev-->0.0689<!--/v--> to <!--v:ratio-->0.252<!--/v-->, so that the narrow resonance meets the red sideband away from the axis, where most atoms are (Table 8.1). In the experiment, the powers, the field and the laser and modulator frequencies are common to all atoms of the cloud.

<!-- begin summary -->
| | chapter 7 | chapter 8 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 7 | 5.2 × 10⁻³ | — |
| ⟨n⟩ after 10 ms, model of chapter 8 | 1.1 | 1.0 × 10⁻¹ |
| detuning of the control Δ/2π | 45.4 MHz | 32.4 MHz |
| two-photon detuning of the tones δ/2π | +24.8 kHz | +9.6 kHz |
| axial magnetic field B | +59 mG | +59 mG |
| EOM: frequency f_EOM, index β | 7810 MHz, 0.333 | 7771 MHz, 1.053 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −975 MHz, 487 MHz | −936 MHz, 468 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.125 µW | 0.262 µW |
<!-- end summary -->

*Table 8.1. The optima of chapters 7 and 8 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩. ⟨n⟩ is the mean over the atoms still trapped within the cut of the cloud.*

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 8.1. The sixteen D1 sublevels and the four tones at the optimum, on the fiber axis.__ Each Λ system is coherent through both excited hyperfine levels: the clock system (vermilion) through |2′,0⟩ and |1′,0⟩, the second (purple) through |2′,+1⟩ and |1′,+1⟩.*

![Optimization maps](images/fig2_map.png)

*__Fig. 8.2. Optimization maps.__ ⟨n⟩ of the cloud after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). At a small probe ratio, ⟨n⟩ does not reach its stationary value within 10 ms.*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 8.3. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time at the optimum and at that of chapter 7, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.1<!--/v--> percent.*

![Cooling dynamics](images/fig4_dynamics.png)

*__Fig. 8.4. Cooling dynamics.__ ⟨n⟩ of the cloud against time from 200/30 µK at its optimum (a), and the populations P_n of the axial levels (b). After 10 ms, ⟨n⟩ lies <!--v:close-->11<!--/v--> percent above its stationary value.*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 8.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 225.0 kHz above the red sideband, where S is 10 times its value at the blue sideband.*
<!-- end fano -->

<!-- begin sites -->
![Cooling across the fiber core](images/fig6_sites.png)

*__Fig. 8.6. Cooling across the fiber core.__ ⟨n⟩ after 10 ms of an atom frozen at the distance r from the axis (a), the offset of its narrow resonance from the local red sideband (b), and the radial distribution of the atoms for each initial temperature (c). An atom cools best at r = 10.9 µm, and the narrow resonance reaches the red sideband at r = 10.4 µm.*
<!-- end sites -->

<!-- begin processes -->
![Light shifts and scattering of the clock states](images/fig7_shifts.png)

*__Fig. 8.7. Light shifts and scattering of the clock states by each tone.__ Together the tones shift |1,−1⟩ by +7.7 kHz and |2,+1⟩ by −4.5 kHz.*
<!-- end processes -->

<!-- begin start_states -->
![Four initial internal states](images/fig8_start_states.png)

*__Fig. 8.8. Four initial internal states.__ Mixtures over several ground sublevels lower ⟨n⟩ after 10 ms by 0.8 to 1.0 percent.*
<!-- end start_states -->

[Chapter 9](../09_radial_motion/README.md) lets the atoms move on their radial orbits, through the weakly lit edge and the region of best cooling.
