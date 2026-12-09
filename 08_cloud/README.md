# 8. Frozen three-dimensional cloud

<!-- begin nav -->
[← 7. F′ = 1 interference](../07_f1_interference/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [9. Radial motion →](../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the default initial temperature, the mean axial occupation ⟨n⟩ falls from 2.497 to 1.04 × 10⁻¹ in 10 ms, and 93 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 7, this model gives 1.08, against 5.17 × 10⁻³ in the model of chapter 7.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and cooling dynamics](details/OPTIMUM.md) · [Fano profile](details/FANO.md) · [Cooling across the core](details/SITES.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Up to chapter 7 every atom sits on the fiber axis. This chapter spreads the atoms of the thermal cloud across the core and freezes them there: an atom at the distance r from the axis sees the LP01 intensity profile p(r) in every beam, a shallower lattice site and weaker cooling beams, while the tones keep the frequencies set on the axis. Optimized for the cloud, the detuning Δ/2π of the control falls from <!--v:Delta_prev-->45.4<!--/v--> to <!--v:Delta-->32.4<!--/v--> MHz and the probe ratio Ω_p/Ω_c rises from <!--v:ratio_prev-->0.0689<!--/v--> to <!--v:ratio-->0.2516<!--/v-->, so that the narrow resonance meets the red sideband away from the axis, where most atoms are (Table 8.1). In the experiment, the powers, the field and the laser and modulator frequencies are common to all atoms of the cloud.

<!-- begin summary -->
| | chapter 7 | chapter 8 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 7 | 5.17 × 10⁻³ | — |
| ⟨n⟩ after 10 ms, model of chapter 8 | 1.08 | 1.04 × 10⁻¹ |
| detuning of the control Δ/2π | 45.4 MHz | 32.4 MHz |
| two-photon detuning of the tones δ/2π | +24.8 kHz | +9.6 kHz |
| axial magnetic field B | +0.059 G | +0.059 G |
| electro-optic modulator: frequency f_EOM, index β | 7809.7 MHz, 0.333 | 7770.6 MHz, 1.053 |
| frequency shift f_A of the acousto-optic modulator, its drive frequency \|f_A\|/2; back-reflection R | −975.0 MHz, 487.5 MHz; 0.50 | −935.9 MHz, 468.0 MHz; 0.50 |
| forward power at the atoms | 0.125 µW | 0.262 µW |
<!-- end summary -->

*Table 8.1. The optima of chapters 7 and 8 for the default initial temperature, <!--v:T_radial-->200<!--/v--> µK radial and <!--v:T_axial-->30<!--/v--> µK axial, with every atom initially in |F = 1, m_F = −1⟩; ⟨n⟩ is the mean over the atoms still trapped within the cut of the cloud.*

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*Figure 8.1. The sixteen D1 sublevels and the four tones at the optimum, on the fiber axis. Each Λ system is coherent through both excited hyperfine levels: the clock system (vermilion) through |2′,0⟩ and |1′,0⟩, the second (purple) through |2′,+1⟩ and |1′,+1⟩.*

![Optimization maps](images/fig2_map.png)

*Figure 8.2. ⟨n⟩ of the cloud after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). At a small probe ratio, ⟨n⟩ does not reach its stationary value within 10 ms.*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 8.3. ⟨n⟩ against time from the default initial temperature, at the optimum and at that of chapter 7, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff between the light-shifted clock states (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.1<!--/v--> percent.*

![Cooling dynamics](images/fig4_dynamics.png)

*Figure 8.4. ⟨n⟩ of the cloud against time from the default initial temperature at its optimum (a), and the populations P_n of the axial levels (b). After 10 ms, ⟨n⟩ lies <!--v:close-->11<!--/v--> percent above its stationary value.*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 8.5. The Fano profile at the optimum: moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 225.0 kHz above the red sideband, where S is 10 times its value at the blue sideband.*
<!-- end fano -->

<!-- begin sites -->
![Cooling across the fiber core](images/fig6_sites.png)

*Figure 8.6. ⟨n⟩ after 10 ms of an atom frozen at the distance r from the axis (a), the offset of its narrow resonance from the local red sideband (b), and the radial distribution of the atoms for the three initial temperatures (c). An atom cools best at r = 10.9 µm, and the narrow resonance reaches the red sideband at r = 10.4 µm.*
<!-- end sites -->

[Chapter 9](../09_radial_motion/README.md) lets the atoms move on their radial orbits, through the weakly lit edge and the region of best cooling.
