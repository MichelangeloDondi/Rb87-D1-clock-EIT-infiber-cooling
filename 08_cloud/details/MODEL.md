# 8. Frozen three-dimensional cloud: model and parameters

<!-- begin nav -->
[← 7. F′ = 1 interference](../../07_f1_interference/README.md) · [8. Frozen three-dimensional cloud](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [9. Radial motion →](../../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Cloud model](#cloud-model) · [The dressed states across the core](#the-dressed-states-across-the-core) · [Level scheme and transitions](#level-scheme-and-transitions) · [Parameters](#parameters) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Cloud model

Up to chapter 7 every atom sits on the fiber axis. A thermal cloud fills the core: at 200 µK radially, its atoms reach a large fraction of the core radius, where the lattice is shallower and the cooling beams are weaker. This chapter freezes the atoms at thermal radial positions and optimizes the settings for the whole cloud. An atom at the distance r from the axis sees the LP01 intensity profile p(r) in every beam: its lattice site is p(r) times as deep, its axial frequency and Lamb–Dicke parameter change accordingly, the Stark shifts scale with p(r), and the Rabi frequency of every cooling tone with √p(r), while the laser frequencies stay those set on the axis ([`core/cloud.py`](../../core/cloud.py), [Appendix A](APPENDIX.md)).

The atoms are thermal in the radial potential of the lattice and in the axial levels of their sites. The cloud is the population of the radially bound atoms whose orbits stay inside a cut, where the local depth falls to a tenth of its value on the axis and the site binds about a third as many axial levels as on the axis. The atoms above the depth of the trap and the bound atoms whose orbits reach beyond the cut count as lost, so that ⟨n⟩ describes the atoms of the inner core. The bound atoms of the shallow edge, which an experiment would also detect, are left out. The population is distributed in r as Eq. (A2) of [Appendix B](APPENDIX.md#b-thermal-distribution-and-quadrature), which weights each radius by the axial levels its site binds, and the average is a Gauss–Legendre quadrature over six radii. ⟨n⟩ is the mean over the atoms still trapped. The same population is the cloud of chapters 9 and 10. The highest bound levels of the shallow outer sites lie near the barrier of the site, where the model has neither tunneling to the neighboring sites nor the continuum above the barrier. Removing the four highest bound levels of every site changes ⟨n⟩ after 10 ms by <!--v:change_below-->6.4<!--/v--> percent ([Validation](VALIDATION.md)), which measures how much the result depends on these levels. The radial motion is frozen here, and chapter 9 adds it.

## The dressed states across the core

The lattice and the 795 nm light travel in the same LP01 mode, whose field amplitude at the distance r from the axis is J₀(j₀₁r/a_c) = p(r)^{1/2} times its value on the axis ([Appendix A](APPENDIX.md)). An atom at r therefore sees the quantities of [chapter 0](../../00_theory/README.md) at local values,

```math
\begin{aligned}
\Omega_c(r) &= \Omega_c J_0(j_{01}r/a_c), \qquad \Omega_p(r) = \Omega_p J_0(j_{01}r/a_c), \qquad \omega_z(r) = \omega_z J_0(j_{01}r/a_c), \\
\Delta(r) &= \Delta + \omega_S\left[1 - p(r)\right]. \qquad (1)
\end{aligned}
```

The Rabi frequencies follow the field amplitude, and the axial frequency the square root of the local depth U p(r). The lattice lowers 5S₁/₂ by U p(r) and raises 5P₁/₂ by |α(5P₁/₂)/α(5S₁/₂)|U p(r) ([chapter 5](../../05_stark_zeeman/details/APPENDIX.md#a-hyperfine-zeeman-and-stark-terms)), so that the D1 line moves up by ω_S p(r), where ω_S = (1 + |α(5P₁/₂)/α(5S₁/₂)|)U/ħ is its Stark shift on the axis, given in the notes of Table 8.2. The tones keep their frequencies, so that the control, detuned by Δ from the light-shifted transition |2,+1⟩ → |2′,0⟩ on the axis, lies farther to the blue off it.

The probe and the control share the profile, so that their ratio Ω_p/Ω_c, and with it the dark state |D⟩ of [Eq. (0.6)](../../00_theory/details/DRESSED_STATES.md#05-dressed-states-and-the-autlertownes-doublet), are the same at every radius. The profile changes the bright dressed states: the mixing angle of Eq. (0.9), tan 2θ(r) = Ω(r)/Δ(r), falls off the axis, and Eqs. (0.10) and (0.11) give the light shift of the narrow state above the dark state and its width,

```math
\delta_+(r) = \frac{\sqrt{\Delta(r)^2 + \Omega(r)^2} - \Delta(r)}{2} \simeq \frac{\Omega^2 p(r)}{4\Delta(r)}, \qquad \gamma_+(r) \simeq \Gamma\frac{\delta_+(r)}{\Delta(r)}. \qquad (2)
```

The light shift falls with the intensity and with the growing detuning, faster than the red sideband at ω_z(r), which falls as p(r)^{1/2}. The cooling condition δ₊ = ω_z of [Eq. (0.26)](../../00_theory/details/RATES.md#011-cooling-condition-and-cooling-limit) therefore holds at one radius at most. At the distance r the ratio Ω²/[4ω_z(Δ + ω_z)] of Fig. 0.7, which equals 1 at that condition, becomes

```math
\frac{\Omega(r)^2}{4\omega_z(r)\left[\Delta(r) + \omega_z(r)\right]} = \frac{\Omega^2}{4\omega_z\left[\omega_z + \Delta(r)/J_0(j_{01}r/a_c)\right]}. \qquad (3)
```

It falls monotonically with r as Δ(r)/J₀ grows, and where it exceeds 1 on the axis it equals 1 on one circle, of radius r₊. Inside it the narrow resonance lies above the red sideband, outside it below. In the D1 atom the offset of [chapter 3](../../03_d1_manifold/details/APPENDIX.md#e-optimum-search), δ₊ = ω_z + δ_eff + ε, becomes local, ε(r) = δ₊(r) − ω_z(r) − δ_eff(r), with δ_eff(r) the two-photon detuning between the clock states shifted by the tones of Fig. 8.7 at the local intensity. On the axis ε(0) is the coordinate ε of the search, and [Fig. 8.6](SITES.md) draws ε(r) with the band ±γ₊(r)/2.

The local Fano profile shows what the offset costs. An atom at r has the spectrum of [Eq. (0.13)](../../00_theory/details/DRESSED_STATES.md#06-the-excitation-spectrum-and-the-fano-profile) at the local values, sampled at the local sidebands ±ω_z(r) with the Lamb–Dicke parameter 2η p(r)^{−1/4}, [Eq. (0.23)](../../00_theory/details/RATES.md#010-cooling-and-heating-rates). On the narrow resonance Eq. (0.28) gives the cooling rate (2η)²Ω_p²p(r)^{1/2}/Γ. Near it the narrow term of Eq. (0.12) dominates, and the rate falls as a Lorentzian of half-width γ₊(r)/2 in ε(r). An atom therefore cools at nearly its full local rate only within the band of Fig. 8.6. Inside r₊ the red sideband lies on the lower flank of the narrow peak. Outside it the peak moves toward the carrier, the asymmetry between the two sidebands shrinks, and the stationary ⟨n⟩ of the site rises. The width γ₊(r) ∝ p(r)/Δ(r)² also falls faster than the cooling rate, so that the narrow resonance saturates sooner off the axis, Eq. (0.29).

The settings are common to all atoms, and ⟨n⟩ of the cloud is the mean over their radial distribution, which vanishes on the axis with the area element 2πr dr and, in the harmonic approximation, peaks at r = (k_B T_r/mω_r²)^{1/2}, with T_r the radial temperature and ω_r the radial frequency of [Sect. 0.9](../../00_theory/details/MOTION.md#09-why-the-radial-motion-is-not-cooled). Few atoms lie near the axis, and those near the cut cool slowly in the weak light. The optimum of the cloud therefore puts r₊ off the axis, where most atoms are, and leaves the atoms on the axis with the narrow resonance above their red sideband ([Fig. 8.5](FANO.md)).

In the experiment the laser frequency sets Δ, the frequencies of the electro-optic and acousto-optic modulators (EOM and AOM) set the two-photon detuning and the repumpers, the powers set the Rabi frequencies, and the coils set the field (Table 8.1), and Eq. (1) carries them to every radius: no setting acts on one radius alone. The axial sidebands of the cloud spread accordingly from ω_z(r_cut) to ω_z, and their asymmetry gives a mean of ⟨n⟩ in which each atom is weighted by its coupling to the probing light.

## Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](../images/fig1_scheme.png)

*__Fig. 8.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 8.4](OPTIMUM.md), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the EOM and the AOM stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the atoms of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 8.2, and a label at the edge of a panel names a virtual level that lies beyond the panel.*

<!-- begin transitions -->
| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 6.79 | +32.3 | 2.2 × 10⁻² |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 1/12 | 4.80 | +849.0 | 1.6 × 10⁻⁵ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 1/4 | 8.32 | +32.3 | 3.3 × 10⁻² |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 1/4 | 8.32 | +849.0 | 4.8 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 1/4 | 8.32 | +32.4 | 3.3 × 10⁻² |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 11.76 | +849.1 | 9.6 × 10⁻⁵ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 6.79 | +32.4 | 2.2 × 10⁻² |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 2.09 | +849.0 | 3.0 × 10⁻⁶ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 2.09 | +32.4 | 2.1 × 10⁻³ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 2.09 | +849.0 | 3.0 × 10⁻⁶ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 3.62 | +32.3 | 6.2 × 10⁻³ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 5.13 | +32.3 | 1.3 × 10⁻² |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 7.25 | +968.3 | 2.8 × 10⁻⁵ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 2.96 | +1784.9 | 1.4 × 10⁻⁶ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 5.13 | +968.3 | 1.4 × 10⁻⁵ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 2.96 | +1784.9 | 1.4 × 10⁻⁶ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 2.96 | +968.2 | 4.7 × 10⁻⁶ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 8.32 | −87.0 | 4.6 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 4.80 | −903.7 | 1.4 × 10⁻⁵ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 5.88 | −87.0 | 2.3 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 5.88 | −903.6 | 2.1 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 3.39 | −86.9 | 7.6 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 5.88 | −903.6 | 2.1 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 4.80 | −903.6 | 1.4 × 10⁻⁵ |

<details>
<summary>The 24 transitions beyond the drawn range</summary>

| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| — | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 11.76 | −6802.3 | 1.5 × 10⁻⁶ |
| — | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 4.80 | −5985.7 | 3.2 × 10⁻⁷ |
| — | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 8.32 | −6802.4 | 7.5 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 4.80 | −5985.7 | 3.2 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 4.80 | −6802.4 | 2.5 × 10⁻⁷ |
| — | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 5.13 | +7683.6 | 2.2 × 10⁻⁷ |
| — | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 2.96 | +6866.9 | 9.3 × 10⁻⁸ |
| — | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 3.62 | +7683.6 | 1.1 × 10⁻⁷ |
| — | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 3.62 | +6867.0 | 1.4 × 10⁻⁷ |
| — | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 2.09 | +7683.7 | 3.7 × 10⁻⁸ |
| — | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 3.62 | +6867.0 | 1.4 × 10⁻⁷ |
| — | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 2.96 | +6867.0 | 9.3 × 10⁻⁸ |
| — | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 4.18 | +7802.9 | 1.4 × 10⁻⁷ |
| — | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 2.96 | +8619.6 | 5.9 × 10⁻⁸ |
| — | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 5.13 | +7802.9 | 2.2 × 10⁻⁷ |
| — | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 5.13 | +8619.6 | 1.8 × 10⁻⁷ |
| — | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 5.13 | +7803.0 | 2.2 × 10⁻⁷ |
| — | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 7.25 | +8619.7 | 3.5 × 10⁻⁷ |
| — | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 4.18 | +7803.0 | 1.4 × 10⁻⁷ |
| — | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 3.39 | −6921.6 | 1.2 × 10⁻⁷ |
| — | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 3.40 | −7738.2 | 9.6 × 10⁻⁸ |
| — | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 3.39 | −6921.6 | 1.2 × 10⁻⁷ |
| — | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 5.88 | −7738.3 | 2.9 × 10⁻⁷ |
| — | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 8.32 | −7738.4 | 5.8 × 10⁻⁷ |

</details>

The arrow names the letter of Fig. 8.1 and the excited hyperfine level F′ that it reaches. A dash (—) marks the 24 transitions beyond the drawn range. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −0.1 to +0.1 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +9.63 kHz is the detuning of e2 minus that of c2. δ/2π = −72.65 kHz is the detuning of f2 minus that of d2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −0.07 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 8.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 8.2. The transitions of Fig. 8.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range.*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the initial temperatures | the light shifts and Rabi frequencies vary across the cloud |
<!-- end parameters -->

*Table 8.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](../images/fig7_shifts.png)

*__Fig. 8.7. Light shifts and scattering of the clock states by each tone.__ At the optimum, for an atom on the fiber axis, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->+7.7<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−4.5<!--/v--> kHz on the axis (Fig. 8.7a). Through the same couplings the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->5.4 × 10²<!--/v--> s⁻¹, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->5.1 × 10²<!--/v--> s⁻¹, Fig. 8.7b). After 10 ms a fraction <!--v:outside-->0.16<!--/v--> of the atoms of the cloud is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.11<!--/v-->) and <!--v:outside_2-->|2,+2⟩<!--/v--> (<!--v:outside_2_pop-->0.02<!--/v-->).
