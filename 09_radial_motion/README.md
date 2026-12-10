# 9. Radial motion

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../08_cloud/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [10. Quantum trajectories →](../10_trajectories/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ falls from 2.498 to 2.9 × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. At the settings of the optimum of chapter 8, this model gives 7.0 × 10⁻², against 1.0 × 10⁻¹ in the model of chapter 8.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and cooling dynamics](details/OPTIMUM.md) · [Fano profile](details/FANO.md) · [Cooling along the orbits](details/ORBITS.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Chapter 8 freezes the atoms at their radial positions, but the radial motion, a hundred times slower than the axial one, carries an atom across the core many times during the cooling. This chapter lets every bound atom move on its classical orbit and cool at each instant as an atom at rest at its present position would. Crossing the region of best cooling, the moving cloud ends at <!--v:factor-->0.28<!--/v--> times the ⟨n⟩ of the frozen cloud of chapter 8, while the same atoms held at their starting positions reach <!--v:frozen-->4.24 × 10⁻¹<!--/v-->. In the experiment the transport into the core heats the atoms to about the initial temperature of 200/30 µK, radially more than axially, and the cooling light does not lower the radial temperature.

<!-- begin summary -->
| | chapter 8 | chapter 9 |
|---|---|---|
| ⟨n⟩ after 10 ms, model of chapter 8 | 1.0 × 10⁻¹ | — |
| ⟨n⟩ after 10 ms, model of chapter 9 | 7.0 × 10⁻² | 2.9 × 10⁻² |
| detuning of the control Δ/2π | 32.4 MHz | 37.6 MHz |
| two-photon detuning of the tones δ/2π | +9.6 kHz | +5.5 kHz |
| axial magnetic field B | +59 mG | +55 mG |
| EOM: frequency f_EOM, index β | 7771 MHz, 1.053 | 7791 MHz, 0.532 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −936 MHz, 468 MHz | −956 MHz, 478 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.262 µW | 0.141 µW |
<!-- end summary -->

*Table 9.1. ⟨n⟩ after 10 ms and the settings of chapters 8 and 9 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩. ⟨n⟩ is the mean over the atoms still trapped.*

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 9.1. The sixteen D1 sublevels and the four tones at the optimum, on the fiber axis.__ Each Λ system is coherent through both excited hyperfine levels: the clock system (vermilion) through |2′,0⟩ and |1′,0⟩, the second (purple) through |2′,+1⟩ and |1′,+1⟩.*

![Optimization maps](images/fig2_map.png)

*__Fig. 9.2. Optimization maps.__ ⟨n⟩ of the moving cloud after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c, around the optimum (star). At a small probe ratio, ⟨n⟩ does not reach its stationary value within 10 ms.*

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 9.3. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time at the optimum and at that of chapter 8, in either model (a), against a common change of the control and probe powers (b), and against the two-photon detuning δ_eff (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.3<!--/v--> percent.*

![Cooling dynamics](images/fig4_dynamics.png)

*__Fig. 9.4. Cooling dynamics.__ ⟨n⟩ of the moving cloud against time from 200/30 µK (a), and the populations P_n of the axial levels (b). After 10 ms, ⟨n⟩ lies <!--v:close-->6<!--/v--> percent above its stationary value.*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 9.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 95.8 kHz above the red sideband, where S is 33 times its value at the blue sideband.*
<!-- end fano -->

<!-- begin orbits -->
![The radial motion at the optimum](images/fig6_orbits.png)

*__Fig. 9.6. The radial motion at the optimum.__ The stationary ⟨n⟩ of an atom at rest against its distance from the axis (a), and ⟨n⟩ of the cloud against time (b), of one atom along its orbit (c) and of the atoms of each orbit after 10 ms (d), moving and at rest. Moving through the region of best cooling, the atoms end 14 times below the same atoms at rest.*
<!-- end orbits -->

<!-- begin processes -->
![Light shifts and scattering of the clock states](images/fig7_shifts.png)

*__Fig. 9.7. Light shifts and scattering of the clock states by each tone.__ Together the tones shift |1,−1⟩ by −2.7 kHz and |2,+1⟩ by −5.0 kHz.*
<!-- end processes -->

[Chapter 10](../10_trajectories/README.md) follows each atom with its full internal and axial state as quantum trajectories, which test this quasi-static description and add the transverse recoil of every spontaneous photon.
