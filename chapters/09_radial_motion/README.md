# 9. Radial motion

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../08_cloud/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [10. Quantum trajectories →](../10_trajectories/README.md)
<!-- end nav -->

Chapter 8 freezes the atoms at their radial positions. The radial motion is a hundred times slower than the axial one and carries an atom across the core many times during the cooling. This chapter lets every bound atom move on its classical orbit and cool at each instant as an atom at rest at its present position would. The moving cloud crosses the region of best cooling. It ends at <!--v:factor-->0.28<!--/v--> times the ⟨n⟩ of the frozen cloud of chapter 8. At the same settings the atoms held at their starting positions reach <!--v:frozen-->4.24 × 10⁻¹<!--/v-->. In the design the adiabatic compression during the transport into the core is estimated to bring the atoms to about the initial temperature of 200/30 µK. The compression heats the radial motion more than the axial one. The cooling light does not lower the radial temperature.

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 2.498 to 2.9 × 10⁻² in 10 ms. After 10 ms 98 percent of the atoms of the cloud are in the axial ground level. At the settings of the optimum of chapter 8, the refinement of this chapter alone lowers ⟨n⟩ after 10 ms by 32 percent. ⟨n⟩ after 10 ms goes from 1.0 × 10⁻¹ to 7.0 × 10⁻², and re-optimizing the settings brings it to 2.9 × 10⁻² (Table 9.1).
<!-- end result -->

<!-- begin summary -->
| | optimum of chapter 8 | optimum of chapter 9 |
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

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and cooling dynamics](#optimum-tolerances-and-cooling-dynamics) · [Fano profile](#fano-profile) · [Cooling along the orbits](#cooling-along-the-orbits) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Model and parameters

### Quasi-static radial motion

In the trap the radial frequency is ω_r/2π ≈ 3.3 kHz on the axis. This is about 90 times below the axial frequency ([Sect. T.9](../../theory/motion.md#t9-axial-selectivity-of-the-cooling-force)), and an atom crosses the core tens of times during the 10 ms of cooling. This chapter lets every bound atom of the cloud move on its classical orbit and cool at each instant as an atom at rest at its present position would ([`core/orbits.py`](../../core/orbits.py)).

The radial motion is slow for the axial levels. They follow the local site and keep their index. The motion is also slow for the internal state. The cooling light returns this state to the dark state of the local fields at the rate b₁γ₊ of [Eq. (T.29)](../../theory/cooling_rates.md#t11-cooling-condition-and-cooling-limit), tens per millisecond on the axis. Toward the cut γ₊ falls with the local intensity and with the local detuning. The light shift of the lattice moves this detuning. There the pumping can take as long as the crossing of the edge, and the quasi-static description is least accurate. The radial motion is neither fast nor slow for the cooling, whose local rates stay below one per millisecond ([Cooling along the orbits](#cooling-along-the-orbits)). Each atom is therefore quasi-static: at every instant it cools as an atom at rest at its present position would, and its mean axial occupation obeys

```math
\frac{d\langle n\rangle}{dt} = -w(r, e) \cdot e, \qquad e = \langle n\rangle - n_s(r), \qquad (1)
```

where n_s(r) is the stationary ⟨n⟩ of an atom at rest at the distance r from the axis. The rate w(r, e) is that at which this atom relaxes an excess e of ⟨n⟩ over n_s(r). Both follow from the master equation of chapter 8, solved at nineteen distances from the axis to the wall of the core. The rate w is read off the relaxation of the atom at rest from its initial state. Eq. (1) therefore reproduces that relaxation exactly for an atom that does not move ([Appendix A](APPENDIX.md)). The atoms start on thermal orbits, each at sixteen starting phases. They move under the radial force of Eq. (3) below ([Appendix B](APPENDIX.md)). The cloud is the population of chapter 8, the radially bound atoms whose orbits stay inside the cut ([Cooling along the orbits](#cooling-along-the-orbits)).

### The dressed states along an orbit

The radial potential V(r) = U[1 − p(r)] is harmonic near the axis with the radial frequency ω_r of [Sect. T.9](../../theory/motion.md#t9-axial-selectivity-of-the-cooling-force). It is softer farther out, where the period grows ([Appendix B](APPENDIX.md)). Every atom therefore completes many radial periods in the 10 ms of cooling and meets in turn the local quantities of [chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core). In the three-level atom its dark state keeps its composition on the way, since Ω_p/Ω_c is the same at every radius. What moves is the narrow resonance. Its offset ε(r(t)) from the local red sideband sweeps back and forth along the orbit. It passes through zero wherever the orbit crosses the circle r₊ of [Eq. (3) of chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core), at the settings of this chapter. The atom cools at nearly its full local rate only while |ε(r(t))| ≲ γ₊(r(t))/2. An atom spends the time dr/|ṙ| in each interval dr. An orbit turning near r₊ therefore lingers where it cools best. An orbit turning at the weakly lit edge lingers there.

Eq. (1) can be averaged over the period when ⟨n⟩ changes little over one radial period and the rate w does not depend on the excess:

```math
\frac{d\langle n\rangle}{dt} = -\overline{w}\left(\langle n\rangle - \bar n_s\right), \qquad \bar n_s = \frac{\overline{w n_s}}{\overline{w}}, \qquad (2)
```

with the bar the time average over one radial period. A moving atom then relaxes at the orbit average of the local rate. It relaxes toward the local stationary values weighted by their rates, so that the sites that cool fastest set its ⟨n⟩. The model integrates Eq. (1) along each orbit and so needs neither condition. In [Fig. 9.6](#cooling-along-the-orbits) the ⟨n⟩ of one atom falls in steps as it crosses the region of best cooling.

Since ω_z ≫ ω_r (Sect. T.9), the radial motion changes the site slowly on the time scale 1/ω_z. The axial levels follow it adiabatically, as the electrons follow the nuclei in the Born–Oppenheimer approximation. An atom keeps the index n of its axial level. Transitions between levels are neglected here and in chapter 10. Their relative amplitude is of order ω_r/ω_z. The radial force of Eq. (3) takes the populations P_n of the axial levels at their values at t = 0. They form the thermal distribution of the atom's initial site at the initial axial temperature.

The site at r has the axial Hamiltonian of [Eq. (2.1)](../02_lattice_motion/README.md#model) at the local depth. This Hamiltonian is H_z(r) = p_z²/2m + U p(r) sin²(k_t z), with k_t the wave number of the lattice light. Its eigenvalues E_n(r) are measured from the bottom of the site, the zero-point energy included. An atom in the level n has the energy V(r) + E_n(r). The Hellmann–Feynman theorem gives dE_n/dr = ⟨n|∂H_z/∂r|n⟩ = −V′(r)⟨n|sin²(k_t z)|n⟩, so that the radial force is

```math
F(r) = -\frac{d}{dr}\left[V(r) + \sum_n P_n E_n(r)\right] = -V'(r)\left[1 - \sum_n P_n\langle n|\sin^2(k_t z)|n\rangle\right]. \qquad (3)
```

The axial energy is lower where the site is shallower. It pushes the atom outward and weakens the radial confinement. For a harmonic site the virial theorem gives ⟨n|sin²(k_t z)|n⟩ = E_n(r)/[2U p(r)]. The force on the level n is then reduced by the fraction (n + 1/2)ħω_z(r)/[2U p(r)], which grows toward the edge. With the populations held fixed the force is conservative. Each atom is placed at t = 0 on a thermal orbit of V(r), and its radial motion is periodic. An atom that reaches the wall of the core is lost there.

This description keeps only ⟨n⟩ of each atom and borrows its axial and internal populations from an atom at rest at the same radius ([Appendix A](APPENDIX.md)). It therefore discards what the atom carries from one region into the next. This is its axial distribution and the lag of its internal state behind the local fields. The lag grows toward the edge as γ₊(r) ∝ p(r)/Δ(r)² falls. Its force ignores the cooling. It also omits the transverse recoil of the spontaneous photons, which heats the radial motion. [Chapter 10](../10_trajectories/README.md) restores them all. Neither chapter includes the curvature of the potential of the excited state, which the lattice repels. Neither includes the optical forces of the 795 nm light. Neither includes collisions, which would exchange energy between the radial and the axial motion.

In the design the radial temperature is that of the loading. The moving lattice carries the atoms from the molasses into the core. Their adiabatic compression raises the axial temperature by the ratio w(z)/w₀ of the beam radii and the radial one by its square ([Apparatus](../../docs/APPARATUS.md)). The cooling light does not lower the radial temperature. The measurement of the radial temperature after the transport tests the orbits of this chapter.

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 9.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 9.3](#optimum-tolerances-and-cooling-dynamics), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels. The clock pair runs through |2′,0⟩ and |1′,0⟩ (vermilion) and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple). Each pair has the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures centered above the sublevels are their populations after 10 ms at the optimum, averaged over the atoms of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. This population is evaluated with the couplings on the fiber axis. Each tone also drives the other ground hyperfine level, several GHz from resonance. The model includes these couplings. The legend names them and the scheme does not draw them. (b to e) Each hyperfine level is enlarged. The energies are relative to the level without field and trap light (dotted) on the scale at the right. The panels show the Zeeman splitting and the Stark shift of the lattice light (gray arrow). They also show the virtual levels of the tones with the arrows that reach them. The arrows are drawn with the slope they have in (a) and are therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table under (a). A label at the edge of a panel names a virtual level that lies beyond the panel.*

<!-- begin transitions -->
The visual cuts of Fig. 9.1 remove the D1 frequency and the ground hyperfine splitting. Their literature values carry their uncertainties in the last digits.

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
| axial motion, lattice site, truncated | the lowest 32 bound states of the site where the atom is, or all of them where the site holds fewer | a recoil above them is loss |
| radial motion | classical orbits of the bound atoms, thermal at the initial radial temperature, a hundred times slower than the axial motion | each atom cools along its orbit as an atom at rest at its present radius would |
<!-- end parameters -->

*Table 9.2. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## Optimum, tolerances and cooling dynamics

### Optimum

<!-- begin optimum -->
| setting | value |
|---|---|
| initial internal state | \|F = 1, m_F = −1⟩, every other sublevel empty |
| initial temperature, radial and axial, and initial ⟨n⟩ | 200 µK, 30 µK, 2.498 |
| detuning of the control Δ/2π | 37.6 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +5.5 kHz, +7.8 kHz |
| control: Ω_c/2π | 7.65 MHz |
| probe: Ω_p/2π | 0.862 MHz |
| probe ratio Ω_p/Ω_c | 0.113 |
| Ω²/[4ω_z(Δ + ω_z)] with Ω² = Ω_c² + Ω_p², which is 1 where the light shift δ₊ of the narrow dressed state of the three-level atom equals ω_z | 1.30 |
| magnetic field along the fiber axis B | +55 mG |
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −956 MHz, 478 MHz, −1 |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound |
| EOM: f_EOM, index β | 7791 MHz, 0.532 |
| forward power at the atoms | 0.141 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1810 MHz, −102 MHz |
| ⟨n⟩ after 10 ms | 2.9 × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 2.1 × 10⁻² |
| stationary ⟨n⟩ | 2.8 × 10⁻² |
<!-- end optimum -->

*Table 9.3. The optimum for the moving cloud from the initial temperature of 200/30 µK. The table also gives the settings of the apparatus that realize it. The Rabi frequencies, the detuning Δ and the cooling condition are those on the fiber axis. The initial ⟨n⟩ is the mean over the cloud. It exceeds that on the axis, since the shallower sites off the axis hold more quanta at 30 µK.*

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 9.2. Optimization maps.__ ⟨n⟩ of the moving cloud after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband is held, as are δ_eff and f_A. R and B are held too. The powers therefore follow the detuning. White lines are contours. Panels (c) and (d) show the same maps as surfaces, with the computed points as dots. Each face interpolates bilinearly between its four corners on logarithmic axes. Its color is that of (a) and (b) for its mean ⟨n⟩, shaded by its slope.*

At small probe ratios the cooling does not reach its stationary value within 10 ms. The lowest stationary ⟨n⟩ of the map is <!--v:ss_low-->2.5 × 10⁻²<!--/v-->. It lies at Ω_p/Ω_c = <!--v:ss_low_ratio-->0.0612<!--/v-->, a weaker probe than at the optimum after 10 ms (Ω_p/Ω_c = <!--v:ratio-->0.113<!--/v-->).

### Parameter tolerances and comparison with chapter 8

At the settings of the optimum of chapter 8, the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->7.0 × 10⁻²<!--/v--> for the moving cloud (Fig. 9.3a). The optimum lies at Δ/2π = <!--v:Delta-->37.6<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.113<!--/v-->, with the axial field B = <!--v:B-->+55 mG<!--/v-->. The optimum of chapter 8 lies at <!--v:Delta_prev-->32.4<!--/v--> MHz and <!--v:ratio_prev-->0.252<!--/v-->, with B = <!--v:B_prev-->+59 mG<!--/v-->. At the optimum of this chapter ⟨n⟩ after 10 ms is <!--v:factor-->0.28<!--/v--> times the value of the frozen cloud of chapter 8.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.4<!--/v--> percent (Fig. 9.3b). In chapter 8 the rise is <!--v:power_tol_prev-->0.1<!--/v--> percent. Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->8<!--/v--> percent (Fig. 9.3c). Along this scan the other coordinates of the search are held, ε among them. The optical powers therefore change with δ_eff. This scan is not one at fixed laboratory powers ([Limitations](../../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 9.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK at the optimum and at the optimum of chapter 8, in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state around the optimum. In (b) the abscissa is a common change of the powers of the control and the probe. In (c) it is the two-photon detuning between the light-shifted clock states.*

### Cooling dynamics

This chapter reports the initial temperature of 200/30 µK (radial/axial), with the optimum of Table 9.3. At this optimum [Eq. (T.11)](../../theory/dark_states.md#t5-dressed-states-and-the-autlertownes-doublet) of the three-level atom gives the narrow dressed state on the axis a width γ₊/2π = <!--v:width-->58.53<!--/v--> kHz. A fraction <!--v:lost-->2.9 × 10⁻⁴<!--/v--> of the atoms is lost in 10 ms.

![Cooling dynamics](images/fig4_dynamics.png)

*__Fig. 9.4. Cooling dynamics.__ (a) ⟨n⟩ of the moving cloud against time from 200/30 µK at its optimum. (b) The populations P_n of the axial levels at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms, reconstructed from the ⟨n⟩ of each atom ([Appendix A](APPENDIX.md)).*

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 9.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe is offset by ν from its frequency at the optimum. Through each dressed state it excites the atom with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2. Here S₀ = Ω_p²/Γ is the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j. The phases turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands. Their modulus scale shows the cancellation near the carrier. (e) The spectrum S(ν)/S₀ there on a logarithmic scale, with its values at the carrier (ν = 0) and at the two motional sidebands. The red sideband at ν = +(E₁ − E₀)/ħ cools, and the blue sideband at ν = −(E₁ − E₀)/ħ heats. The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same ground state and back. Their amplitudes therefore add before the rate is taken, and the resonances form a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c), and the atom is dark. Above the narrow resonance its phase has turned by π. There the amplitudes add and the narrow peak appears. The best cancellation lies at ν/2π = +57.9 kHz. There the two amplitudes have equal moduli and opposite phases within 0.1 percent, and 2|A|/S₀ falls to 1.0 × 10⁻⁴. The rate S = −2 Im A is lowest at ν/2π = +24.9 kHz instead, where it is 4.8 × 10⁻⁵ S₀.

The second Λ system is driven through |2′,+1⟩ and |1′,+1⟩. The table gives the narrow peak of each Λ system and its offset from the red sideband at +299.2 kHz (e).

| | clock Λ system | second Λ system |
|---|---|---|
| offset from the red sideband | +95.8 kHz | +67.3 kHz |
| width γ/2π (full width at half maximum) | 57.6 kHz, 0.010 Γ | 38.8 kHz |
| excitation of the red sideband relative to the blue one | 33 | 17 |
<!-- end fano_text -->

The Fano profile is that of an atom at rest on the fiber axis. [Cooling along the orbits](#cooling-along-the-orbits) gives the cooling of an atom at rest at every distance from the axis and that of the moving atoms.

## Cooling along the orbits

<!-- begin orbits_text -->
![The radial motion at the optimum](images/fig6_orbits.png)

*__Fig. 9.6. The radial motion at the optimum.__ (a) For an atom at rest at the distance r from the axis, its stationary ⟨n⟩ n_s and its ⟨n⟩ after 10 ms from the initial temperature of 200/30 µK. Both are shown up to the cut of the cloud. (b) ⟨n⟩ of the cloud against time, for the moving atoms and for the same atoms at rest at their starting positions. (c) ⟨n⟩ of one atom against time, with n_s of the site where the atom is. Its orbit reaches 17.7 µm from the axis and passes 0.6 µm from it. (d) ⟨n⟩ after 10 ms of the atoms of each orbit against the largest distance of the orbit from the axis. Both the moving atoms and the atoms at rest at their starting positions are shown. Red marks what this chapter adds: a passage of a moving atom through the region of best cooling.*

At the optimum the stationary ⟨n⟩ n_s of an atom at rest depends on its distance from the axis (a).

| atom at rest | n_s |
|---|---|
| on the axis | 3.89 × 10⁻² |
| 8.2 µm from the axis, where it cools best | 8.31 × 10⁻³ |
| 19.1 µm from the axis, near the cut | 5.69 × 10⁻¹ |

Near the cut an atom at rest relaxes at 0.04 ms⁻¹, against 0.59 ms⁻¹ on the axis. A moving atom passes through these sites in turn. Its ⟨n⟩ falls in steps, one at each passage through the region of best cooling, and stays above n_s of the sites it crosses (c). The table compares ⟨n⟩ after 10 ms averaged over the cloud for the moving atoms and for the same atoms at rest at their starting positions (b).

| atoms of the cloud | ⟨n⟩ after 10 ms |
|---|---|
| moving | 2.9 × 10⁻² |
| at rest at their starting positions | 4.2 × 10⁻¹ |

Every orbit that reaches beyond the region of best cooling gains from the motion (d). The cloud counts the bound atoms whose orbits stay inside the cut. These are all those with an energy below the radial potential at the cut, and those above it whose angular momentum turns them inside it. The cloud leaves out the bound atoms whose orbits cross the cut, a fraction 0.10 of the bound atoms. It also leaves out the atoms above the depth of the trap, a fraction 0.43 of the thermal distribution at 200 µK.
<!-- end orbits_text -->

The radial motion carries each atom through sites that cool very differently. A moving atom averages them along its orbit, weighted by their cooling rates. The moving cloud therefore ends below the same atoms at rest, of which those in weakly lit sites keep a high ⟨n⟩. The description is quasi-static. It neglects the lag of the internal state behind the fields along the orbit. It also neglects the departure of the axial distribution of a moving atom from that of an atom at rest with the same ⟨n⟩. [Chapter 10](../10_trajectories/README.md) follows single atoms along their orbits with the explicit time-dependent dynamics. It finds that these approximations overestimate ⟨n⟩ after 10 ms by 68 ± 3 percent, far more than the two percent to which the chapters converge their results. The quantum trajectories of chapter 10 therefore replace this description and add the radial recoil of every spontaneous photon. The inhomogeneous intensity of the guided mode leaves the atoms near the axis and near the cut with a higher n_s than those between them (Fig. 9.6a). A second radio-frequency tone on the acousto-optic modulator may compensate it, which the planned chapter [Two tones on the AOM](../../docs/planned/37_two_aom_tones.md) tests.

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig7_shifts.png)

*__Fig. 9.7. Light shifts and scattering of the clock states by each tone.__ At the optimum for an atom on the fiber axis, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together. (b) The rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 5.9 to 8.7 GHz from resonance. Through the control and the F = 2 repumper these couplings shift |1,−1⟩ by −4.98 kHz. Through the probe and the F = 1 repumper they shift |2,+1⟩ by +0.33 kHz. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−2.7<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−5.0<!--/v--> kHz on the axis (Fig. 9.7a). Through the same couplings the tones empty |1,−1⟩ at <!--v:rate_g1-->1.1 × 10²<!--/v--> s⁻¹. This sublevel is the main component of the dark state. The largest share comes through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->82<!--/v--> s⁻¹, Fig. 9.7b). After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms of the cloud is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.13<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.03<!--/v-->).


The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
