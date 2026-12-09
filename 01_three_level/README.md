# 1. Three-level model

<!-- begin nav -->
[← 0. EIT cooling theory](../00_theory/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [2. Lattice-site motion →](../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin result -->
> [!NOTE]
> At the optimum for the default initial temperature, the mean axial occupation ⟨n⟩ falls from 1.615 to 1.0 × 10⁻⁴ in 10 ms, and more than 99.9 percent of the atoms end in the axial ground level.
<!-- end result -->

<!-- begin bar -->
**Details:** [Model and parameters](details/MODEL.md) · [Optimum, tolerances and initial temperatures](details/OPTIMUM.md) · [Closed forms against the master equation](details/BENCHMARK.md) · [Fano profile](details/FANO.md) · [Appendix](details/APPENDIX.md) · [Validation](details/VALIDATION.md)
<!-- end bar -->

This chapter applies the theory of [chapter 0](../00_theory/README.md) to the Λ system of the clock states |1,−1⟩ and |2,+1⟩ of ⁸⁷Rb and |2′,0⟩ of the D1 line, with the axial motion of the atom as a harmonic oscillator in a site of the lattice. The master equation with the exact recoil operator replaces the closed forms, which at the lattice Lamb–Dicke parameter, η = <!--v:eta-->0.110<!--/v-->, overestimate the cooling rate and underestimate the stationary ⟨n⟩. The four settings, the detuning of the control, the two-photon detuning and the two powers, are optimized for ⟨n⟩ after 10 ms, and the optimum lies where the cooling is just complete within that time (Table 1.1).

<!-- begin summary -->
| | chapter 1 |
|---|---|
| ⟨n⟩ after 10 ms, model of chapter 1 | 1.0 × 10⁻⁴ |
| detuning of the control Δ/2π | 244.1 MHz |
| two-photon detuning of the tones δ/2π | +30.8 kHz |
| control: Ω_c/2π, power | 18.02 MHz, 0.68 µW |
| probe: Ω_p/2π, power | 0.245 MHz, 0.37 nW |
<!-- end summary -->

*Table 1.1. The optimum of chapter 1 for the default initial temperature, <!--v:T_radial-->200<!--/v--> µK radial and <!--v:T_axial-->30<!--/v--> µK axial, with every atom initially in |F = 1, m_F = −1⟩. The powers are those of a guided LP01 beam with the stated Rabi frequency on the fiber axis.*

![The three levels of the model at the optimum](images/fig1_scheme.png)

*__Fig. 1.1. The three levels of the model at the optimum.__ The two tones drive the three levels, and the table below the scheme gives the dipole factor, Rabi frequency, detuning and saturation parameter of each transition. The control (a2) and the probe (b2) reach |2′,0⟩ from the clock states, whose dark state is shaded (vermilion). <!--v:annotations-->Red marks what this chapter adds: the axial levels n of each clock state.<!--/v-->*

![Closed forms against the master equation](images/fig2_benchmark.png)

*__Fig. 1.2. Closed forms against the master equation.__ Dashed curves show the closed forms, circles the master equation at η = <!--v:eta-->0.110<!--/v--> and triangles the master equation at η/10, for the stationary ⟨n⟩ (a) and the relaxation rate (b) against the probe ratio, and the stationary ⟨n⟩ against the detuning (c). They agree only when both η and the probe are small.*

![Optimization maps](images/fig3_map.png)

*__Fig. 1.3. Optimization maps.__ ⟨n⟩ after 10 ms (a) and in the stationary state (b) against the detuning Δ of the control and the probe ratio Ω_p/Ω_c at δ = 0, around the optimum (star). The optimum after 10 ms lies at finite settings, whereas the stationary ⟨n⟩ falls toward a weak probe and a large detuning.*

![Cooling at the optimum and its tolerances](images/fig4_optimum.png)

*__Fig. 1.4. Cooling at the optimum and its tolerances.__ ⟨n⟩ against time at the optimum, at the best settings with δ = 0 and from the closed forms at those settings (a), against a common change of the two powers (b) and against δ (c). Changing both powers by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by a factor of <!--v:power_rise-->13<!--/v-->.*

![Cooling dynamics from the three initial temperatures](images/fig5_dynamics.png)

*__Fig. 1.5. Cooling dynamics from the three initial temperatures.__ ⟨n⟩ against time from the three initial temperatures, each at its own optimum (a), and the populations P_n of the axial levels from the default one (b). After 10 ms ⟨n⟩ lies between <!--v:n10_colder-->4.3 × 10⁻⁵<!--/v--> (colder) and <!--v:n10_hotter-->2.4 × 10⁻⁴<!--/v--> (hotter).*

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig6_fano.png)

*__Fig. 1.6. The Fano profile at the optimum.__ Moduli (a, c) and phases (b, d) of the dressed-state amplitudes and their sum, and the excitation rate S(ν) (e), against the offset ν of the probe frequency from its value at the optimum. The narrow peak lies on the red sideband, within 0.05 kHz, where S is 3.6 × 10⁴ times its value at the blue sideband.*
<!-- end fano -->

[Chapter 2](../02_lattice_motion/README.md) replaces the harmonic oscillator with the bound states of the lattice site, whose anharmonicity raises ⟨n⟩ after 10 ms substantially, both at these settings and at the settings re-optimized for the site.
