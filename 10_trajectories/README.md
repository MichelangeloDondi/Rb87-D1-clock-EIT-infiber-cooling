# 10. Quantum trajectories

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum of chapter 9 and from the default initial temperature, the mean axial occupation ⟨n⟩ of 99993 quantum trajectories falls from 2.498 to (1.817 ± 0.033) × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. At the same settings, a separate run of 40008 trajectories gives (1.755 ± 0.055) × 10⁻², and the quasi-static description of chapter 9 gives 2.9 × 10⁻².
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, map and cooling beyond 10 ms](details/OPTIMUM.md) · [The quasi-static description tested](details/CHECK.md) · [Fano profile](details/FANO.md) · [Trajectories at the optimum](details/TRAJECTORIES.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

Chapter 9 describes a moving atom by its ⟨n⟩ alone, relaxing as at rest at its present radius. Here each atom is a quantum trajectory of its internal and axial state: each photon is a jump with its axial and transverse recoil, the radial force follows the atom's own axial state, and an atom entering a site that binds fewer levels than it occupies is lost. At its optimum, chapter 9 gives an ⟨n⟩ after 10 ms <!--v:qs_excess_main-->61<!--/v--> percent above the trajectories ([comparison](details/CHECK.md)). The transverse recoil changes it by <!--v:recoil-->(+8.2 ± 6.7) × 10⁻⁴<!--/v-->, <!--v:recoil_z-->1.2<!--/v--> standard errors from zero. The sideband asymmetry measures ⟨n⟩, and 1 − ⟨n⟩ bounds the ground-level population from below.

<!-- begin summary -->
| | chapter 9 | chapter 10 |
|---|---|---|
| ⟨n⟩ after 10 ms, quasi-static description of chapter 9 | 2.9 × 10⁻² | — |
| ⟨n⟩ after 10 ms, quantum trajectories | (1.755 ± 0.055) × 10⁻² | (1.817 ± 0.033) × 10⁻² |
| detuning of the control Δ/2π | 37.6 MHz | 37.6 MHz |
| two-photon detuning of the tones δ/2π | +5.5 kHz | +5.5 kHz |
| axial magnetic field B | +55 mG | +55 mG |
| electro-optic modulator: frequency f_EOM, index β | 7791 MHz, 0.532 | 7791 MHz, 0.532 |
| frequency shift f_A of the acousto-optic modulator, its drive frequency \|f_A\|/2 | −956 MHz, 478 MHz | −956 MHz, 478 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.141 µW | 0.141 µW |
<!-- end summary -->

*Table 10.1. ⟨n⟩ after 10 ms and the settings of chapters 9 and 10 for the default initial temperature, <!--v:T_radial-->200<!--/v--> µK radial and <!--v:T_axial-->30<!--/v--> µK axial, with every atom initially in |F = 1, m_F = −1⟩. ⟨n⟩ is the mean over the atoms still trapped, for the trajectories with its standard error.*

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 10.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ On the fiber axis, the four tones drive the clock (vermilion) and the second (purple) Λ system, each coherent through both excited hyperfine levels.*

<!-- begin check -->
![The quasi-static description tested](images/fig2_check.png)

*__Fig. 10.2. The quasi-static description tested.__ Trajectories of atoms at rest against the master equation of chapter 8 (a), and the cloud at the optimum of chapter 9, quasi-static and as trajectories, against time (b) and orbit by orbit (c). After 10 ms the description of chapter 9 gives 73 percent more than the trajectories without the radial recoil.*
<!-- end check -->

![Optimization map](images/fig3_map.png)

*__Fig. 10.3. Optimization map.__ ⟨n⟩ after 10 ms of the trajectories against the detuning Δ of the control and the probe ratio Ω_p/Ω_c around the optimum (star) (a), and against the quasi-static description of chapter 9 at the same settings (b). Over the map the trajectories give <!--v:map_low-->0.45<!--/v--> to <!--v:map_high-->0.79<!--/v--> times the quasi-static value.*

![Cooling at the optimum](images/fig4_optimum.png)

*__Fig. 10.4. Cooling at the optimum.__ ⟨n⟩ against time, as trajectories and in the quasi-static description of chapter 9 (a), and the change of ⟨n⟩ after 10 ms one step from the optimum in each coordinate of the search (b). The cloud still cools after 10 ms and reaches <!--v:n20-->(1.605 ± 0.029) × 10⁻²<!--/v--> after 20 ms.*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 10.5. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) of each Λ system (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies 95.8 kHz above the red sideband, where S is 33 times its value at the blue sideband.*
<!-- end fano -->

<!-- begin trajectories -->
![The trajectories at the optimum](images/fig6_trajectories.png)

*__Fig. 10.6. The trajectories at the optimum.__ ⟨n⟩ against time of single trajectories and of the cloud (a), the number of spontaneous photons that an atom scatters in 10 ms (b), and the radial energy gained by the atoms still trapped (c). An atom scatters 23 photons in 10 ms on average, and the radial energy of the trapped atoms changes by (−2.842 ± 0.095) µK.*
<!-- end trajectories -->

The inhomogeneous intensity of the guided mode remains the limit ([Fig. 9.6a](../09_radial_motion/details/ORBITS.md)).
