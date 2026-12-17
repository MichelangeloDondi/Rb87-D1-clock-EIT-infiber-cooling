# 8. Frozen three-dimensional cloud

<!-- begin nav -->
[← 7. F′ = 1 interference](../07_f1_interference/README.md) · [All chapters](../README.md#chapters) · [Index](../INDEX.md) · [9. Radial motion →](../09_radial_motion/README.md)
<!-- end nav -->

Up to chapter 7 every atom sits on the fiber axis. This chapter spreads the atoms of the thermal cloud across the core and freezes them there. An atom at the distance r from the axis sees the LP01 intensity profile p(r) in every beam. It sees a shallower lattice site and weaker cooling beams, while the tones keep the frequencies set on the axis. Optimized for the cloud, the detuning Δ/2π of the control falls from <!--v:Delta_prev-->45.4<!--/v--> to <!--v:Delta-->32.4<!--/v--> MHz. The probe ratio Ω_p/Ω_c rises from <!--v:ratio_prev-->0.0689<!--/v--> to <!--v:ratio-->0.252<!--/v-->. With these settings the narrow resonance meets the red sideband away from the axis, where most atoms are (Table 8.1). In the experiment the powers, the field and the laser and modulator frequencies are common to all atoms of the cloud.

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 2.497 to 1.0 × 10⁻¹ in 10 ms. After 10 ms 93 percent of the atoms of the cloud are in the axial ground level. At the settings of the optimum of chapter 7, the refinement of this chapter alone raises ⟨n⟩ after 10 ms by a factor of 209. ⟨n⟩ after 10 ms goes from 5.2 × 10⁻³ to 1.1, and re-optimizing the settings brings it to 1.0 × 10⁻¹ (Table 8.1).
<!-- end result -->

<!-- begin summary -->
| | optimum of chapter 7 | optimum of chapter 8 |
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

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and cooling dynamics](#optimum-tolerances-and-cooling-dynamics) · [Fano profile](#fano-profile) · [Cooling across the core](#cooling-across-the-core) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering) · [Initial internal state](#initial-internal-state) · [High-field optimum](#high-field-optimum)
<!-- end contents -->

## Model and parameters

### Cloud model

A thermal cloud fills the core. At 200 µK radially its atoms reach a large fraction of the core radius, where the lattice is shallower and the cooling beams are weaker. This chapter freezes the atoms at thermal radial positions and optimizes the settings for the whole cloud. The lattice site of an atom at the distance r from the axis is p(r) times as deep. Its axial frequency and Lamb–Dicke parameter change accordingly. So do the Stark shifts and the Rabi frequency of every cooling tone ([Appendix A](APPENDIX.md#a-local-parameters)). The laser frequencies stay those set on the axis ([`core/cloud.py`](../core/cloud.py)).

The atoms are thermal in the radial potential of the lattice and in the axial levels of their sites. The cloud is the population of the radially bound atoms whose orbits stay inside a cut. There the local depth falls to a tenth of its value on the axis ([Appendix B](APPENDIX.md#b-thermal-distribution-and-quadrature)). The atoms above the depth of the trap and the bound atoms whose orbits reach beyond the cut are left out of the cloud. Therefore ⟨n⟩ describes the atoms of the inner core. The distribution of the population in r, the quadrature over six radii and the mean ⟨n⟩ over the atoms still trapped are given in [Appendix B](APPENDIX.md#b-thermal-distribution-and-quadrature) (Eq. (A2)). The highest bound levels of the shallow outer sites lie near the barrier of the site ([Appendix B](APPENDIX.md#b-thermal-distribution-and-quadrature)). Removing the four highest bound levels of every site changes ⟨n⟩ after 10 ms by <!--v:change_below-->6.4<!--/v--> percent ([Validation](VALIDATION.md)). The radial motion is frozen here, and chapter 9 adds it.

### The dressed states across the core

The lattice and the 795 nm light travel in the same LP01 mode. Its field amplitude at the distance r from the axis is J₀(j₀₁r/a_c) = p(r)^{1/2} times its value on the axis, with j₀₁ ≈ 2.405 the first zero of J₀ and a_c the radius at which the profile vanishes ([Appendix A](APPENDIX.md)). An atom at r therefore sees the quantities of [chapter 0](../00_theory/README.md) at local values,

```math
\begin{aligned}
\Omega_c(r) &= \Omega_c J_0(j_{01}r/a_c), \qquad \Omega_p(r) = \Omega_p J_0(j_{01}r/a_c), \qquad \omega_z(r) = \omega_z J_0(j_{01}r/a_c), \\
\Delta(r) &= \Delta + \omega_S\left[1 - p(r)\right]. \qquad (1)
\end{aligned}
```

The Rabi frequencies follow the field amplitude. The axial frequency follows the square root of the local depth U p(r). The lattice lowers 5S₁/₂ by U p(r) and raises 5P₁/₂ by |α(5P₁/₂)/α(5S₁/₂)|U p(r) ([chapter 5](../05_stark_zeeman/APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)). The D1 line therefore moves up by ω_S p(r). Here ω_S = (1 + |α(5P₁/₂)/α(5S₁/₂)|)U/ħ is its Stark shift on the axis, given in the table under Fig. 8.1. The tones keep their frequencies. The control is detuned by Δ from the light-shifted transition |2,+1⟩ → |2′,0⟩ on the axis, and therefore lies farther to the blue off it.

The probe and the control share the profile. Their ratio Ω_p/Ω_c is therefore the same at every radius, and so is the dark state |D⟩ of [Eq. (0.6)](../00_theory/README.md#05-dressed-states-and-the-autlertownes-doublet). The profile changes the bright dressed states. The mixing angle θ(r) of Eq. (0.9) obeys tan 2θ(r) = Ω(r)/Δ(r) and falls off the axis. Eqs. (0.10) and (0.11) give the light shift of the narrow state above the dark state and its width,

```math
\delta_+(r) = \frac{\sqrt{\Delta(r)^2 + \Omega(r)^2} - \Delta(r)}{2} \simeq \frac{\Omega^2 p(r)}{4\Delta(r)}, \qquad \gamma_+(r) \simeq \Gamma\frac{\delta_+(r)}{\Delta(r)}. \qquad (2)
```

The light shift falls with the intensity and with the growing detuning. It falls faster than the red sideband at ω_z(r), which falls as p(r)^{1/2}. The cooling condition δ₊ = ω_z of [Eq. (0.26)](../00_theory/README.md#011-cooling-condition-and-cooling-limit) therefore holds at one radius at most. The ratio Ω²/[4ω_z(Δ + ω_z)] of Fig. 0.7 equals 1 at that condition. At the distance r it becomes

```math
\frac{\Omega(r)^2}{4\omega_z(r)\left[\Delta(r) + \omega_z(r)\right]} = \frac{\Omega^2}{4\omega_z\left[\omega_z + \Delta(r)/J_0(j_{01}r/a_c)\right]}. \qquad (3)
```

It falls monotonically with r as Δ(r)/J₀ grows. Where it exceeds 1 on the axis it equals 1 on one circle of radius r₊. Inside it the narrow resonance lies above the red sideband, outside it below. In the D1 atom [chapter 3](../03_d1_manifold/APPENDIX.md#e-optimum-search) defines the offset ε by δ₊ = ω_z + δ_eff + ε. This offset becomes local, ε(r) = δ₊(r) − ω_z(r) − δ_eff(r). Here δ_eff(r) is the two-photon detuning between the clock states shifted by the tones of Fig. 8.7 at the local intensity. On the axis ε(0) is the coordinate ε of the search. [Fig. 8.6](#cooling-across-the-core) draws ε(r) with the band ±γ₊(r)/2.

The local Fano profile shows what the offset costs. An atom at r has the spectrum of [Eq. (0.13)](../00_theory/README.md#06-the-excitation-spectrum-and-the-fano-profile) at the local values. It is sampled at the local sidebands ±ω_z(r) with the Lamb–Dicke parameter 2η p(r)^{−1/4} ([Eq. (0.23)](../00_theory/README.md#010-cooling-and-heating-rates)). On the narrow resonance Eq. (0.28) gives the cooling rate (2η)²Ω_p²p(r)^{1/2}/Γ. Near it the narrow term of Eq. (0.14) dominates, and the rate falls as a Lorentzian of half-width γ₊(r)/2 in ε(r). An atom therefore cools at nearly its full local rate only within the band of Fig. 8.6. Inside r₊ the red sideband lies on the lower flank of the narrow peak. Outside it the peak moves toward the carrier. The asymmetry between the two sidebands shrinks. The stationary ⟨n⟩ of the site rises. The width γ₊(r) ∝ p(r)/Δ(r)² also falls faster than the cooling rate. The narrow resonance therefore saturates sooner off the axis (Eq. (0.29)).

The settings are common to all atoms. The ⟨n⟩ of the cloud is the mean over their radial distribution. This distribution vanishes on the axis with the area element 2πr dr. In the harmonic approximation it peaks at r = (k_B T_r/mω_r²)^{1/2}. Here T_r is the radial temperature and ω_r is the radial frequency of [Sect. 0.9](../00_theory/README.md#09-axial-selectivity-of-the-cooling-force). Few atoms lie near the axis, and those near the cut cool slowly in the weak light. The optimum of the cloud therefore puts r₊ off the axis, where most atoms are. It leaves the atoms on the axis with the narrow resonance above their red sideband ([Fig. 8.5](#fano-profile)).


### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 8.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 8.3](#optimum-tolerances-and-cooling-dynamics), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels. The clock pair runs through |2′,0⟩ and |1′,0⟩ (vermilion). The second pair runs through |2′,+1⟩ and |1′,+1⟩ (purple). Each system has the dark state of its two shaded ground sublevels. The settings of the EOM and the AOM stand above the scheme. The gray figures centered above the sublevels are their populations after 10 ms at the optimum, averaged over the atoms of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. This population is evaluated with the couplings on the fiber axis. Each tone also drives the other ground hyperfine level, several GHz from resonance. The model includes these couplings, which the legend names and the scheme does not draw. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. The panels show the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them. The arrows are drawn with the slope they have in (a) and are therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table under (a). A label at the edge of a panel names a virtual level that lies beyond the panel.*

<!-- begin transitions -->
The visual cuts of Fig. 8.1 remove the D1 frequency and the ground hyperfine splitting. Their literature values carry their uncertainties in the last digits.

| interval | value | measured by |
|---|---|---|
| D1 frequency | 377.107 463 380(11) THz | Barwood et al. [2] |
| D1 wavelength in vacuum | 794.978 851 156(23) nm | from the frequency |
| ground hyperfine splitting | 6.834 682 610 904 290(90) GHz | Bize et al. [3] |

Tables 4 and 5 of Steck [1] give both values from these measurements.

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025).
2. G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991).
3. S. Bize et al., Europhys. Lett. **45**, 558 (1999).
<!-- end transitions -->

<!-- begin far_note -->
The rows without a letter in the table under the scheme are the couplings of the tones to the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. These are 24 of the 48 couplings that the model includes. The scheme does not draw them, since they lie far beyond its range. They shift the clock states and excite the dark state, and so cost cooling. At the optimum of [chapter 7](../07_f1_interference/README.md#clock-state-light-shifts-and-scattering) for one atom on the axis, a model without them would give ⟨n⟩ after 10 ms = 5.00 × 10⁻³ instead of 5.17 × 10⁻³. That model keeps the laboratory tones of the optimum, and its ⟨n⟩ is 3.3 percent lower. The difference comes from the excitation of |1,−1⟩ through these couplings, which that model misses. This sublevel is the main component of the dark state. These couplings give 25 s⁻¹ of the 53 s⁻¹ at which the light excites it.
<!-- end far_note -->

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the initial temperatures | the light shifts and Rabi frequencies vary across the cloud |
<!-- end parameters -->

*Table 8.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and cooling dynamics

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 2.497 |
| detuning of the control Δ/2π | 32.4 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +9.6 kHz, +21.8 kHz |
| control: Ω_c/2π | 8.32 MHz |
| probe: Ω_p/2π | 2.092 MHz |
| probe ratio Ω_p/Ω_c | 0.252 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.87 |
| magnetic field along the fiber axis B | +59 mG |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −936 MHz, 468 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7771 MHz, 1.053 |
| forward power at the atoms | 0.262 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1785 MHz, −87 MHz |
| ⟨n⟩ after 10 ms | 1.0 × 10⁻¹ |
| population outside the axial ground level after 10 ms, 1 − P₀ | 7.1 × 10⁻² |
| stationary ⟨n⟩ | 9.3 × 10⁻² |
<!-- end optimum -->

*Table 8.3. The optimum for the cloud from the initial temperature of 200/30 µK, and the settings of the apparatus that realize it. The Rabi frequencies, the detuning Δ and the cooling condition are those on the fiber axis. The initial ⟨n⟩ is the mean over the cloud. It exceeds that on the axis, since the shallower sites off the axis hold more quanta at 30 µK.*

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 8.2. Optimization maps.__ ⟨n⟩ of the cloud after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband and δ_eff are held. The settings f_A, R and B are held as well. The powers follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms. The lowest stationary ⟨n⟩ of the map is <!--v:ss_low-->8.3 × 10⁻²<!--/v--> at Ω_p/Ω_c = <!--v:ss_low_ratio-->0.1006<!--/v-->. This is a weaker probe than the one at the optimum after 10 ms, where Ω_p/Ω_c = <!--v:ratio-->0.252<!--/v-->.

### Parameter tolerances and comparison with chapter 7

The optimum of chapter 7 was found for an atom on the axis. At its settings the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->1.1<!--/v--> for the cloud (Fig. 8.3a). The narrow resonance then falls below the red sideband everywhere off the axis ([Cooling across the core](#cooling-across-the-core)). Re-optimizing for the cloud gains a factor of <!--v:gain-->10<!--/v--> and brings ⟨n⟩ after 10 ms to <!--v:n10-->1.0 × 10⁻¹<!--/v-->. This is <!--v:factor-->20<!--/v--> times the value of chapter 7 on the axis, <!--v:n10_prev-->5.2 × 10⁻³<!--/v-->. The search lowers the detuning of the control from <!--v:Delta_prev-->45.4<!--/v--> to <!--v:Delta-->32.4<!--/v--> MHz. It raises the probe ratio from <!--v:ratio_prev-->0.0689<!--/v--> to <!--v:ratio-->0.252<!--/v-->. The axial field lies at <!--v:B-->+59 mG<!--/v-->. In chapter 7 it lay at <!--v:B_prev-->+59 mG<!--/v-->.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.1<!--/v--> percent (Fig. 8.3b). In chapter 7 the rise is <!--v:power_tol_prev-->2.2<!--/v--> percent. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->18<!--/v--> percent (Fig. 8.3c). Along this scan the other coordinates of the search are held, ε among them. The optical powers change with δ_eff. The scan is not at fixed laboratory powers ([Limitations](../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 8.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum, and at the optimum of chapter 7 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. In (b) the abscissa is a common change of the powers of the control and the probe. In (c) it is the two-photon detuning between the light-shifted clock states.*

### Cooling dynamics

This chapter reports the initial temperature of 200/30 µK (radial/axial) with the optimum of Table 8.3. At this optimum [Eq. (0.11)](../00_theory/README.md#05-dressed-states-and-the-autlertownes-doublet) of the three-level atom gives the narrow dressed state on the axis a width γ₊/2π = <!--v:width-->95.92<!--/v--> kHz. A fraction <!--v:lost-->5.7 × 10⁻³<!--/v--> of the atoms is lost in 10 ms.

![Cooling dynamics](images/fig4_dynamics.png)

*__Fig. 8.4. Cooling dynamics.__ (a) ⟨n⟩ of the cloud against time from 200/30 µK at its optimum. (b) The populations P_n of the axial levels at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms. (c) The populations of the ground sublevels of the trapped atoms from 200/30 µK to 1 s (gray line at 10 ms) and in the stationary state (dots). The sublevels of F = 1 are solid. Those of F = 2 are dashed for odd m_F and dotted for even m_F.*

Fig. 8.4(c) follows the populations of the ground sublevels to 1 s. From <!--v:settle-->3.8<!--/v--> ms on the fraction outside the clock pair stays within 10 percent of its stationary value of <!--v:outside_ss-->0.16<!--/v-->. There <!--v:outside_1-->|1,0⟩<!--/v--> holds <!--v:outside_1_ss-->0.11<!--/v-->. This fraction balances the leaks out of the clock pair against the return of these atoms, and a longer cooling does not remove it.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 8.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = +56.7 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = +17.2 kHz instead, where it is 4.9 × 10⁻⁵ S₀.

The second Λ system is driven through |2′,+1⟩ and |1′,+1⟩. The table gives the narrow peak of each Λ system and its offset from the red sideband at +299.2 kHz (e).

| | clock Λ system | second Λ system |
|---|---|---|
| offset from the red sideband | +225.0 kHz | +164.9 kHz |
| width γ/2π (full width at half maximum) | 89.9 kHz, 0.016 Γ | 60.8 kHz |
| excitation of the red sideband relative to the blue one | 10 | 3 |
<!-- end fano_text -->

The Fano profile is that of an atom on the fiber axis. Away from the axis the weaker cooling light moves the narrow resonance with respect to the local red sideband. The optimum of the cloud sets it for the atoms there ([Cooling across the core](#cooling-across-the-core)).

## Cooling across the core

<!-- begin sites_text -->
![Cooling across the fiber core](images/fig6_sites.png)

*__Fig. 8.6. Cooling across the fiber core.__ (a) ⟨n⟩ after 10 ms from 200/30 µK for an atom frozen at the distance r from the axis, at the optimum and at the optimum of chapter 7. (b) The offset ε(r) = δ₊ − ω_z − δ_eff of the narrow resonance from the local red sideband. The offset follows from Eq. (0.10) at the local detuning, Rabi frequency, axial frequency and two-photon detuning between the light-shifted clock states (`local_resonance` in [`core/cloud.py`](../core/cloud.py)). The band is ±γ₊/2 at the optimum. (c) The radial distribution of Eq. (A2) of [Appendix B](APPENDIX.md#b-thermal-distribution-and-quadrature) for the atoms of the cloud and the initial temperatures of 100/15, 200/30 and 400/60 µK. The dotted lines mark the cut of the cloud, where the local depth falls to a tenth of its value on the axis. Red marks what this chapter adds: r₊ and the cut of the cloud.*

The laser frequencies and powers are set on the axis. Off the axis the light shift of the narrow resonance falls faster than the local red sideband at ω_z √p(r). By Eq. (0.10) this shift is δ₊ ≃ Ω²p(r)/4Δ(r). The intensity p(r) enters it linearly. The control detuning Δ(r) grows as the Stark shift of the lattice light on the D1 line falls, from 32.4 MHz on the axis to 60.5 MHz at the cut. The narrow resonance therefore moves down across the red sideband as r grows (b). At the optimum the closed form places it ε/2π = 235 kHz above the red sideband on the axis. This offset is the coordinate ε of the search, while the Fano profile of Fig. 8.5 gives the peak of the full model. The offset is more than the half-width of the narrow resonance, 48 kHz. The resonance reaches the red sideband at r = 10.4 µm, where p(r) = 0.61. Near this radius an atom cools best (a).

| frozen atom | ⟨n⟩ after 10 ms |
|---|---|
| at r = 10.9 µm, where it cools best | 2.6 × 10⁻² |
| on the axis | 1.42 × 10⁻¹ |

Half of the atoms of the cloud lie within 9.2 µm of the axis (c). Few atoms are on the axis. The optimum thus gives up the cooling there for the cooling where most of them are. With the 795 nm intensity of the axis at every radius, the resonance stays above the red sideband inside the cut by at least 145 kHz. The atom at r = 10.9 µm then reaches ⟨n⟩ = 1.70 × 10⁻¹ after 10 ms instead (a, b). The fall of the intensity of the cooling light is thus what brings the resonance onto the red sideband away from the axis. The optimum of chapter 7 was found for an atom on the axis. At that optimum the closed form places the narrow resonance 17 kHz below the red sideband on the axis and farther below it at every other radius. An atom on the axis then cools to 5.17 × 10⁻³, 27 times lower than at the optimum of this chapter. However, every atom beyond r = 7.6 µm cools less. The cloud reaches 1.1 after 10 ms, against 1.0 × 10⁻¹ at the optimum of this chapter. The population leaves out a fraction of the thermal distribution in the core. These are the atoms above the depth of the trap and the bound atoms whose orbits reach beyond the cut at 20.0 µm. The table gives this fraction for each initial temperature.

| initial temperature | fraction left out |
|---|---|
| 100/15 µK | 0.14 |
| 200/30 µK | 0.48 |
| 400/60 µK | 0.70 |

Averaged over the cloud, ⟨n⟩ after 10 ms is 1.0 × 10⁻¹. This value is 0.73 times that on the axis.
<!-- end sites_text -->

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig7_shifts.png)

*__Fig. 8.7. Light shifts and scattering of the clock states by each tone.__ At the optimum for an atom on the fiber axis, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −5.87 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +1.92 kHz. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->+7.7<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−4.5<!--/v--> kHz on the axis (Fig. 8.7a). Through the same couplings the tones empty |1,−1⟩ at <!--v:rate_g1-->5.4 × 10²<!--/v--> s⁻¹. This sublevel is the main component of the dark state. The largest share goes through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->5.1 × 10²<!--/v--> s⁻¹, Fig. 8.7b). After 10 ms a fraction <!--v:outside-->0.16<!--/v--> of the atoms of the cloud is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.11<!--/v-->) and <!--v:outside_2-->|2,+2⟩<!--/v--> (<!--v:outside_2_pop-->0.02<!--/v-->).

## Initial internal state

Every atom starts in \|1,−1⟩ as in chapter 7. This is the state after a complete optical pumping, which the model does not include. Started instead with equal populations over F = 1, over F = 2 or over all eight ground sublevels, the cloud reaches nearly the same ⟨n⟩ after 10 ms (Fig. 8.8). The populations carry no coherence. The ⟨n⟩ of an atom on the axis rises more ([chapter 7, Initial internal state](../07_f1_interference/README.md#initial-internal-state)).

<!-- begin start_states_text -->
![Four initial internal states](images/fig8_start_states.png)

*__Fig. 8.8. Four initial internal states.__ At the optimum for 200/30 µK, the atoms start from |1,−1⟩ or from equal mixtures without coherence. The mixtures are over the three sublevels of F = 1, the five of F = 2 and all eight ground sublevels. In each case the atoms have the thermal distribution of the cloud of 200/30 µK (`python run.py start_states`, core.manifold.run_start_states). (a) ⟨n⟩ from each mixture relative to ⟨n⟩ from |1,−1⟩, against time. (b) The change of ⟨n⟩ (filled) and of the population 1 − P₀ outside the axial ground level (hatched) after 10 ms, against the start in |1,−1⟩. (c) The population of the clock pair after 10 ms.*
<!-- end start_states_text -->

## High-field optimum

<!-- begin highfield -->
The magnetic field has two optima, and the second one cools by another mechanism (Fig. 8.9a). The difference lies in what happens to the atoms that leave the clock pair:

* **Where the atoms leak.** The probe and the control excite the clock pair almost only to |2′,0⟩. Two times in three this state decays out of the clock pair into |1,0⟩, |1,+1⟩ or |2,−1⟩ ([Sect. 0.18](../00_theory/README.md#018-leaks-out-of-the-clock-pair-and-repumpers)). There the clock Λ system no longer cools the atom, and the photons that return it to the clock pair heat it.
* **Near zero field at +59 mG,** |1,0⟩ is a ground sublevel of the second Λ system. The field places the narrow resonance of this system near that of the clock system ([Fano profile](#fano-profile)). The atoms that land there are cooled where they are.
* **At +35.9 G,** the Zeeman energy μ_B B/h = 50.2 MHz is 1.48 times the detuning Δ/2π = 33.9 MHz of the probe and the control. The Zeeman shifts then bring the tones within 0 to 33 MHz of the transitions out of these three sublevels and |2,0⟩. Both tones stay 33.9 MHz from the transitions of the clock pair. The cooling light itself thus returns the leaked atoms to the clock pair.
* **At the intermediate field of 1 G,** neither happens. The table gives the cooling there with the settings of each optimum (Fig. 8.9a, b).

| at 1 G, with the settings of | the optimum near zero field | the optimum at high field |
|---|---|---|
| ⟨n⟩ after 10 ms, as a multiple of its value at the optimum | 3.6 | 2.4 |
| atoms outside the clock pair after 10 ms | 10 percent | 13 percent |

The minimum lies at μ_B B = 1.48 ħΔ and not near μ_B B = ħΔ, where the probe would stand midway between the transitions out of |1,0⟩ and |1,+1⟩ ([Sect. 0.23](../00_theory/README.md#023-the-optimum-at-high-field)). There the probe lies +0.4 MHz from the transition out of |1,0⟩ and the control +0.7 MHz from that out of |2,−1⟩. Both lie within the natural width Γ/2π = 5.75 MHz and so empty these sublevels on resonance.

![Low-field and high-field operating points](images/fig9_two_optima.png)

*__Fig. 8.9. The two optima of the field.__ (a) ⟨n⟩ after 10 ms against the axial field, and the two optima (stars). Every other setting of the optimum near zero field (solid) or of the optimum at high field (dashed) is held, referred to the transitions shifted at each field. (b) The population outside the clock pair after 10 ms, the same way. (c) ⟨n⟩ against time at each optimum, and its stationary value (dotted). (d) The populations of |1,0⟩, |1,+1⟩ and |2,−1⟩ against time at each optimum. These are the sublevels into which |2′,0⟩ decays out of the clock pair. (e, f) ⟨n⟩ after 10 ms relative to its value at each optimum with every other setting held. It is drawn against a common change of the powers of the control and the probe and against the two-photon detuning δ_eff between the light-shifted clock states. The gray line marks a rise by 10 percent.*

The populations of Fig. 8.9d show the two mechanisms. The table gives the population of |1,0⟩ at each optimum.

| population of \|1,0⟩ | near zero field | at high field |
|---|---|---|
| largest | 22 percent at 0.42 ms | 2.7 percent at 0.018 ms |
| after 10 ms | 11 percent | 0.45 percent |

Near zero field the second Λ system cools the atoms in |1,0⟩. At high field the sublevels |1,+1⟩ and |2,−1⟩ stay below 2.2 percent and 0.58 percent. The tones return the atoms that leak to the clock pair instead of cooling them where they land. After 1 ms ⟨n⟩ is 8.2 × 10⁻¹ at high field and 5.3 × 10⁻¹ near zero field (Fig. 8.9c). Table 8.4 gives the changes of the powers and of δ_eff that raise ⟨n⟩ after 10 ms by 10 percent within the scanned ranges (Fig. 8.9e, f).

The optimum at high field comes from the search that begins at the optimum at high field of chapter 7, within ±50 G. This search converges at B = +35.9 G, with ⟨n⟩ after 10 ms = 2.0 × 10⁻¹ (Table 8.4). This value is 1.94 times that of the optimum near zero field, and 89 percent of the atoms are in the axial ground level. Apart from the field, the settings of this optimum differ little from those of the optimum near zero field. The control is detuned by Δ/2π = 33.9 MHz, against 32.4 MHz.

| | near zero field | at high field |
|---|---|---|
| field B | +59 mG | +35.9 G |
| ⟨n⟩ after 10 ms | 1.0 × 10⁻¹ | 2.0 × 10⁻¹ |
| ⟨n⟩ in the stationary state | 9.3 × 10⁻² | 1.9 × 10⁻¹ |
| atoms in the axial ground level after 10 ms | 93 percent | 89 percent |
| atoms outside the clock pair after 10 ms | 16 percent | 4.9 percent |
| detuning of the control Δ/2π | 32.4 MHz | 33.9 MHz |
| probe ratio Ω_p/Ω_c | 0.252 | 0.233 |
| control and probe: Ω_c/2π, Ω_p/2π | 8.32 MHz, 2.092 MHz | 9.30 MHz, 2.165 MHz |
| two-photon detuning of the tones δ/2π | +9.6 kHz | +6.2 kHz |
| EOM: frequency f_EOM, index β | 7771 MHz, 1.053 | 7731 MHz, 0.957 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −936 MHz, 468 MHz | −896 MHz, 448 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.262 µW | 0.304 µW |
| common change of the powers that raises ⟨n⟩ after 10 ms by 10 percent | beyond ±8 percent | beyond ±8 percent |
| change of δ_eff that raises ⟨n⟩ after 10 ms by 10 percent | −9.4/+11.3 kHz | beyond ±12 kHz |

*Table 8.4. The optimum near zero field and the optimum at high field for the initial temperature of 200/30 µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩.*

![The level scheme at the optimum at high field](images/fig10_highfield.png)

*__Fig. 8.10. The level scheme at the optimum at high field.__ At B = +35.9 G, drawn as Fig. 8.1 with the population of each sublevel after 10 ms. Red marks the transitions out of the sublevels into which the atoms leak. The Zeeman shifts bring these transitions within 0 to 33 MHz of the tones, against 33.9 MHz for the transitions of the clock pair.*

Near zero field the Zeeman shifts are tens of kilohertz, and every transition of the probe and the control lies at nearly the same detuning Δ. At +35.9 G they are 25 MHz per unit of m in the ground state (μ_B B/2h) and 8 MHz in F′ = 2 (μ_B B/6h, Fig. 8.10). They separate the transitions by tens of megahertz. The table gives the detunings of the tones from the transitions out of the leak sublevels.

| tone | transition | detuning |
|---|---|---|
| probe | \|1,+1⟩ → \|2′,+2⟩ | −32.8 MHz |
| probe | \|1,0⟩ → \|2′,+1⟩ | +0.4 MHz |
| control | \|2,−1⟩ → \|2′,−2⟩ | +0.7 MHz |
| control | \|2,0⟩ → \|2′,−1⟩ | +17.3 MHz |

Both tones stay 33.9 MHz from the transitions of the clock pair. Closer to resonance, the tones scatter the atoms out of the leak sublevels several times faster than near zero field. The dark state of the clock pair keeps the detuning that sets its narrow resonance. The second Λ system lies 50 MHz from its two-photon resonance and no longer cools.

At high field the dark state of the clock pair keeps its Fano profile (Fig. 8.11). Its narrow peak lies 335.7 kHz above the red sideband. The second Λ system lies 50 MHz from its two-photon resonance. It has no narrow peak near the motional sidebands of the clock pair, and the figure leaves it out. Fig. 8.12 gives the light shifts and the scattering of the clock states by each tone there.

![Fano profile of the dark state at the optimum at high field](images/fig11_highfield_fano.png)

*__Fig. 8.11. The Fano profile of the dark state at the optimum at high field, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = +79.3 kHz. There the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = +31.8 kHz instead, where it is 4.9 × 10⁻⁵ S₀.

The table gives the narrow peak and its offset from the red sideband at +299.2 kHz (e).

| | narrow peak |
|---|---|
| offset from the red sideband | +335.7 kHz |
| width γ/2π (full width at half maximum) | 102.0 kHz, 0.018 Γ |
| excitation of the red sideband relative to the blue one | 5 |

![Light shifts and scattering of the clock states](images/fig12_highfield_shifts.png)

*__Fig. 8.12. Light shifts and scattering of the clock states by each tone.__ At the optimum at high field, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6.0 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −7.59 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +1.94 kHz. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end highfield -->

[Chapter 9](../09_radial_motion/README.md) lets the atoms move on their radial orbits, through the weakly lit edge and the region of best cooling.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
