# 9. Radial motion: model and parameters

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../../08_cloud/README.md) · [9. Radial motion](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [10. Quantum trajectories →](../../10_trajectories/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Quasi-static radial motion](#quasi-static-radial-motion) · [The dressed states along an orbit](#the-dressed-states-along-an-orbit) · [Level scheme and transitions](#level-scheme-and-transitions) · [Parameters](#parameters) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Quasi-static radial motion

Chapter 8 freezes the atoms at their radial positions. In the trap the radial frequency is ω_r/2π ≈ 3 kHz on the axis, a hundred times below the axial one, and an atom crosses the core tens of times during the 10 ms of cooling. This chapter lets every bound atom of the cloud move on its classical orbit, and cool at each instant as an atom at rest at its present position would ([`core/orbits.py`](../../core/orbits.py)).

The radial motion is slow for the axial levels, which follow the local site and keep their index, and for the internal state, which the cooling light pumps into the dark state of the local fields at the rate γ₊, hundreds per millisecond on the axis. Toward the cut γ₊ falls with the local intensity and with the local detuning, which the light shift of the lattice moves, so that there the pumping can take as long as the crossing of the edge, and the quasi-static description is least accurate. It is neither fast nor slow for the cooling, at one to a few per millisecond. Each atom is therefore quasi-static: at every instant it cools as an atom at rest at its present position would, and its mean axial occupation obeys

```math
\frac{d\langle n\rangle}{dt} = -w(r, e) \cdot e, \qquad e = \langle n\rangle - n_s(r), \qquad (1)
```

where n_s(r) is the stationary ⟨n⟩ of an atom at rest at the distance r from the axis and w(r, e) the rate at which that atom relaxes an excess e of ⟨n⟩ over n_s(r). Both follow from the master equation of chapter 8, solved at nineteen distances from the axis to the wall of the core: w is read off the relaxation of the atom at rest from its initial state, so that Eq. (1) reproduces that relaxation exactly for an atom that does not move ([Appendix A](APPENDIX.md)). The atoms start on thermal orbits, each at sixteen starting phases, and move under the radial force of Eq. (3) below ([Appendix B](APPENDIX.md)). The cloud is the population of chapter 8, the radially bound atoms whose orbits stay inside the cut ([Cooling along the orbits](ORBITS.md)).

## The dressed states along an orbit

The radial potential V(r) = U[1 − p(r)] is harmonic near the axis, with the radial frequency ω_r of [Sect. 0.9](../../00_theory/details/MOTION.md#09-why-the-radial-motion-is-not-cooled), and softer farther out, where the period grows ([Appendix B](APPENDIX.md)). Every atom therefore completes many radial periods in the 10 ms of cooling, meeting in turn the local quantities of [chapter 8](../../08_cloud/details/MODEL.md#the-dressed-states-across-the-core). Its dark state keeps its composition on the way, since Ω_p/Ω_c is the same at every radius. What moves is the narrow resonance. Its offset ε(r(t)) from the local red sideband sweeps back and forth along the orbit, passes through zero wherever the orbit crosses the circle r₊ of chapter 8, and lets the atom cool at nearly its full local rate only while |ε(r(t))| ≲ γ₊(r(t))/2. As an atom spends the time dr/|ṙ| in each interval dr, an orbit turning near r₊ lingers where it cools best, and one turning at the weakly lit edge lingers there.

When ⟨n⟩ changes little over one radial period, and the rate w does not depend on the excess, Eq. (1) can be averaged over the period:

```math
\frac{d\langle n\rangle}{dt} = -\overline{w}\left(\langle n\rangle - \bar n_s\right), \qquad \bar n_s = \frac{\overline{w n_s}}{\overline{w}}, \qquad (2)
```

with the bar the time average over one radial period. A moving atom then relaxes at the orbit average of the local rate, toward the local stationary values weighted by their rates, so that the sites that cool fastest set its ⟨n⟩. The model integrates Eq. (1) along each orbit, which needs neither condition: [Fig. 9.6](ORBITS.md) shows one atom following n_s of the site where it is, with a delay set by the cooling rate.

Since ω_z ≫ ω_r (Sect. 0.9), the radial motion changes the site slowly on the time scale 1/ω_z, and the axial levels follow it adiabatically, as the electrons follow the nuclei in the Born–Oppenheimer approximation: an atom keeps the index n of its axial level, and transitions between levels, of relative amplitude of order ω_r/ω_z, are neglected here and in chapter 10. This chapter also holds the populations P_n of the axial levels, which enter the radial force, at their values at t = 0, the thermal distribution of the atom's initial site at the initial axial temperature, while the atom moves and cools.

The site at r has the axial Hamiltonian of [Eq. (2.1)](../../02_lattice_motion/details/MODEL.md#model) at the local depth, H_z(r) = p_z²/2m + U p(r) sin²(k_t z), whose eigenvalues E_n(r) are measured from the bottom of the site, the zero-point energy included. An atom in the level n has the energy V(r) + E_n(r), and the Hellmann–Feynman theorem gives dE_n/dr = ⟨n|∂H_z/∂r|n⟩ = −V′(r)⟨n|sin²(k_t z)|n⟩, so that the radial force is

```math
F(r) = -\frac{d}{dr}\left[V(r) + \sum_n P_n E_n(r)\right] = -V'(r)\left[1 - \sum_n P_n\langle n|\sin^2(k_t z)|n\rangle\right]. \qquad (3)
```

The axial energy, lower where the site is shallower, pushes the atom outward and weakens the radial confinement. For a harmonic site the virial theorem gives ⟨n|sin²(k_t z)|n⟩ = E_n(r)/[2U p(r)], and the force on the level n is reduced by the fraction (n + 1/2)ħω_z(r)/[2U p(r)], which grows toward the edge. With the populations held fixed the force is conservative, and each atom, placed at t = 0 on a thermal orbit of V(r), moves on a periodic orbit of its own, and one that reaches the wall of the core is lost there.

This description keeps only ⟨n⟩ of each atom and borrows its axial and internal populations from an atom at rest at the same radius ([Appendix A](APPENDIX.md)). It therefore discards what the atom carries from one region into the next: its axial distribution, and the lag of its internal state behind the local fields, which grows toward the edge as γ₊(r) ∝ p(r)/Δ(r)² falls. Its force ignores the cooling, and it omits the transverse recoil of the spontaneous photons, which heats the radial motion. [Chapter 10](../../10_trajectories/README.md) restores them all. Neither chapter includes the curvature of the potential of the excited state, which the lattice repels, the optical forces of the 795 nm light, or collisions, which would exchange energy between the radial and the axial motion.

In the experiment the radial temperature is that of the loading: the adiabatic compression of the atoms that the moving lattice carries from the molasses into the core raises the axial temperature by the ratio w(z)/w₀ of the beam radii and the radial one by its square ([Apparatus](../../docs/APPARATUS.md)), and the cooling light does not lower it. Its measurement after the transport tests the orbits of this chapter.

## Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](../images/fig1_scheme.png)

*__Fig. 9.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 9.4](OPTIMUM.md), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the atoms of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 9.2, and a label at the edge of a panel names a virtual level that lies beyond the panel.*

<!-- begin transitions -->
| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| a2 | control | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 6.25 | +37.5 | 1.4 × 10⁻² |
| b1 | control | \|2,0⟩→\|1′,−1⟩ | 1/12 | 4.42 | +854.2 | 1.3 × 10⁻⁵ |
| b2 | control | \|2,0⟩→\|2′,−1⟩ | 1/4 | 7.65 | +37.6 | 2.1 × 10⁻² |
| c1 | control | \|2,+1⟩→\|1′,0⟩ | 1/4 | 7.65 | +854.2 | 4.0 × 10⁻⁵ |
| c2 | control | \|2,+1⟩→\|2′,0⟩ | 1/4 | 7.65 | +37.6 | 2.1 × 10⁻² |
| d1 | control | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 10.82 | +854.3 | 8.0 × 10⁻⁵ |
| d2 | control | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 6.25 | +37.6 | 1.4 × 10⁻² |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.86 | +854.2 | 5.1 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.86 | +37.6 | 2.6 × 10⁻⁴ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.86 | +854.2 | 5.1 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 1.49 | +37.5 | 7.9 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 2.11 | +37.5 | 1.6 × 10⁻³ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 2.99 | +993.8 | 4.5 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 1.22 | +1810.4 | 2.3 × 10⁻⁷ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 2.11 | +993.8 | 2.3 × 10⁻⁶ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 1.22 | +1810.4 | 2.3 × 10⁻⁷ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 1.22 | +993.7 | 7.5 × 10⁻⁷ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 7.65 | −102.1 | 2.8 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 4.42 | −918.8 | 1.2 × 10⁻⁵ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 5.41 | −102.1 | 1.4 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 5.41 | −918.7 | 1.7 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 3.12 | −102.0 | 4.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 5.41 | −918.7 | 1.7 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 4.42 | −918.7 | 1.2 × 10⁻⁵ |

<details>
<summary>The 24 transitions beyond the drawn range</summary>

| arrow | tone | transition | dipole | Ω/2π (MHz) | D/2π (MHz) | s |
|---|---|---|---|---|---|---|
| — | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 10.82 | −6797.1 | 1.3 × 10⁻⁶ |
| — | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 4.42 | −5980.5 | 2.7 × 10⁻⁷ |
| — | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 7.65 | −6797.1 | 6.3 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 4.42 | −5980.5 | 2.7 × 10⁻⁷ |
| — | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 4.42 | −6797.2 | 2.1 × 10⁻⁷ |
| — | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 2.11 | +7688.8 | 3.8 × 10⁻⁸ |
| — | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 1.22 | +6872.2 | 1.6 × 10⁻⁸ |
| — | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 1.49 | +7688.9 | 1.9 × 10⁻⁸ |
| — | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 1.49 | +6872.2 | 2.4 × 10⁻⁸ |
| — | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.86 | +7688.9 | 6.3 × 10⁻⁹ |
| — | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 1.49 | +6872.2 | 2.4 × 10⁻⁸ |
| — | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 1.22 | +6872.2 | 1.6 × 10⁻⁸ |
| — | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.72 | +7828.5 | 2.4 × 10⁻⁸ |
| — | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 1.22 | +8645.1 | 1.0 × 10⁻⁸ |
| — | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 2.11 | +7828.5 | 3.6 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 2.11 | +8645.2 | 3.0 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 2.11 | +7828.5 | 3.6 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 2.99 | +8645.2 | 6.0 × 10⁻⁸ |
| — | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.72 | +7828.5 | 2.4 × 10⁻⁸ |
| — | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 3.12 | −6936.7 | 1.0 × 10⁻⁷ |
| — | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 3.12 | −7753.3 | 8.1 × 10⁻⁸ |
| — | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 3.12 | −6936.7 | 1.0 × 10⁻⁷ |
| — | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 5.41 | −7753.4 | 2.4 × 10⁻⁷ |
| — | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 7.65 | −7753.4 | 4.9 × 10⁻⁷ |

</details>

The arrow names the letter of Fig. 9.1 and the excited hyperfine level F′ that it reaches. A dash (—) marks the 24 transitions beyond the drawn range. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −0.1 to +0.1 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +5.52 kHz is the detuning of e2 minus that of c2. δ/2π = −71.28 kHz is the detuning of f2 minus that of d2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −0.07 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 9.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 9.2. The transitions of Fig. 9.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range.*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| axial motion, lattice site, truncated | the lowest 32 bound states of the site where the atom is, or all of them where the site holds fewer | a recoil above them is loss |
| radial motion | classical orbits of the bound atoms, thermal at the initial radial temperature, a hundred times slower than the axial motion | each atom cools along its orbit as an atom at rest at its present radius would |
<!-- end parameters -->

*Table 9.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](../images/fig7_shifts.png)

*__Fig. 9.7. Light shifts and scattering of the clock states by each tone.__ At the optimum, for an atom on the fiber axis, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−2.7<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−5.0<!--/v--> kHz on the axis (Fig. 9.7a). Through the same couplings the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->1.1 × 10²<!--/v--> s⁻¹, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->8.2 × 10¹<!--/v--> s⁻¹, Fig. 9.7b). After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms of the cloud is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.13<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.03<!--/v-->).
