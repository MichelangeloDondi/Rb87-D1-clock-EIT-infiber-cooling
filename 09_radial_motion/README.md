# 9. Radial motion

<!-- begin nav -->
[← 8. Frozen three-dimensional cloud](../08_cloud/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [10. Quantum trajectories →](../10_trajectories/README.md)
<!-- end nav -->

Chapter 8 freezes the atoms at their radial positions, but the radial motion, a hundred times slower than the axial one, carries an atom across the core many times during the cooling. This chapter lets every bound atom move on its classical orbit and cool at each instant as an atom at rest at its present position would. Crossing the region of best cooling, the moving cloud ends at <!--v:factor-->0.28<!--/v--> times the ⟨n⟩ of the frozen cloud of chapter 8, while the same atoms held at their starting positions reach <!--v:frozen-->4.24 × 10⁻¹<!--/v-->. In the experiment the transport into the core heats the atoms to about the initial temperature of 200/30 µK, radially more than axially, and the cooling light does not lower the radial temperature.

<!-- begin result -->
With the settings optimized for the initial temperature of 200/30 µK (radial/axial), the mean axial occupation ⟨n⟩ falls from 2.498 to 2.9 × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. The refinement of this chapter alone, at the settings of the optimum of chapter 8, lowers ⟨n⟩ after 10 ms by 32 percent, from 1.0 × 10⁻¹ to 7.0 × 10⁻², and re-optimizing the settings brings it to 2.9 × 10⁻² (Table 9.1).
<!-- end result -->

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

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [Optimum, tolerances and cooling dynamics](#optimum-tolerances-and-cooling-dynamics) · [Fano profile](#fano-profile) · [Cooling along the orbits](#cooling-along-the-orbits) · [Clock-state light shifts and scattering](#clock-state-light-shifts-and-scattering)
<!-- end contents -->

## Model and parameters

### Quasi-static radial motion

In the trap the radial frequency is ω_r/2π ≈ 3 kHz on the axis, a hundred times below the axial one, and an atom crosses the core tens of times during the 10 ms of cooling. This chapter lets every bound atom of the cloud move on its classical orbit, and cool at each instant as an atom at rest at its present position would ([`core/orbits.py`](../core/orbits.py)).

The radial motion is slow for the axial levels, which follow the local site and keep their index, and for the internal state, which the cooling light pumps into the dark state of the local fields at the rate γ₊, hundreds per millisecond on the axis. Toward the cut γ₊ falls with the local intensity and with the local detuning, which the light shift of the lattice moves, so that there the pumping can take as long as the crossing of the edge, and the quasi-static description is least accurate. It is neither fast nor slow for the cooling, at one to a few per millisecond. Each atom is therefore quasi-static: at every instant it cools as an atom at rest at its present position would, and its mean axial occupation obeys

```math
\frac{d\langle n\rangle}{dt} = -w(r, e) \cdot e, \qquad e = \langle n\rangle - n_s(r), \qquad (1)
```

where n_s(r) is the stationary ⟨n⟩ of an atom at rest at the distance r from the axis and w(r, e) the rate at which that atom relaxes an excess e of ⟨n⟩ over n_s(r). Both follow from the master equation of chapter 8, solved at nineteen distances from the axis to the wall of the core: w is read off the relaxation of the atom at rest from its initial state, so that Eq. (1) reproduces that relaxation exactly for an atom that does not move ([Appendix A](APPENDIX.md)). The atoms start on thermal orbits, each at sixteen starting phases, and move under the radial force of Eq. (3) below ([Appendix B](APPENDIX.md)). The cloud is the population of chapter 8, the radially bound atoms whose orbits stay inside the cut ([Cooling along the orbits](#cooling-along-the-orbits)).

### The dressed states along an orbit

The radial potential V(r) = U[1 − p(r)] is harmonic near the axis, with the radial frequency ω_r of [Sect. 0.9](../00_theory/README.md#09-why-the-radial-motion-is-not-cooled), and softer farther out, where the period grows ([Appendix B](APPENDIX.md)). Every atom therefore completes many radial periods in the 10 ms of cooling, meeting in turn the local quantities of [chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core). Its dark state keeps its composition on the way, since Ω_p/Ω_c is the same at every radius. What moves is the narrow resonance. Its offset ε(r(t)) from the local red sideband sweeps back and forth along the orbit, passes through zero wherever the orbit crosses the circle r₊ of chapter 8, and lets the atom cool at nearly its full local rate only while |ε(r(t))| ≲ γ₊(r(t))/2. As an atom spends the time dr/|ṙ| in each interval dr, an orbit turning near r₊ lingers where it cools best, and one turning at the weakly lit edge lingers there.

When ⟨n⟩ changes little over one radial period, and the rate w does not depend on the excess, Eq. (1) can be averaged over the period:

```math
\frac{d\langle n\rangle}{dt} = -\overline{w}\left(\langle n\rangle - \bar n_s\right), \qquad \bar n_s = \frac{\overline{w n_s}}{\overline{w}}, \qquad (2)
```

with the bar the time average over one radial period. A moving atom then relaxes at the orbit average of the local rate, toward the local stationary values weighted by their rates, so that the sites that cool fastest set its ⟨n⟩. The model integrates Eq. (1) along each orbit, which needs neither condition: [Fig. 9.6](#cooling-along-the-orbits) shows one atom following n_s of the site where it is, with a delay set by the cooling rate.

Since ω_z ≫ ω_r (Sect. 0.9), the radial motion changes the site slowly on the time scale 1/ω_z, and the axial levels follow it adiabatically, as the electrons follow the nuclei in the Born–Oppenheimer approximation: an atom keeps the index n of its axial level, and transitions between levels, of relative amplitude of order ω_r/ω_z, are neglected here and in chapter 10. This chapter also holds the populations P_n of the axial levels, which enter the radial force, at their values at t = 0, the thermal distribution of the atom's initial site at the initial axial temperature, while the atom moves and cools.

The site at r has the axial Hamiltonian of [Eq. (2.1)](../02_lattice_motion/README.md#model) at the local depth, H_z(r) = p_z²/2m + U p(r) sin²(k_t z), whose eigenvalues E_n(r) are measured from the bottom of the site, the zero-point energy included. An atom in the level n has the energy V(r) + E_n(r), and the Hellmann–Feynman theorem gives dE_n/dr = ⟨n|∂H_z/∂r|n⟩ = −V′(r)⟨n|sin²(k_t z)|n⟩, so that the radial force is

```math
F(r) = -\frac{d}{dr}\left[V(r) + \sum_n P_n E_n(r)\right] = -V'(r)\left[1 - \sum_n P_n\langle n|\sin^2(k_t z)|n\rangle\right]. \qquad (3)
```

The axial energy, lower where the site is shallower, pushes the atom outward and weakens the radial confinement. For a harmonic site the virial theorem gives ⟨n|sin²(k_t z)|n⟩ = E_n(r)/[2U p(r)], and the force on the level n is reduced by the fraction (n + 1/2)ħω_z(r)/[2U p(r)], which grows toward the edge. With the populations held fixed the force is conservative, and each atom, placed at t = 0 on a thermal orbit of V(r), moves on a periodic orbit of its own, and one that reaches the wall of the core is lost there.

This description keeps only ⟨n⟩ of each atom and borrows its axial and internal populations from an atom at rest at the same radius ([Appendix A](APPENDIX.md)). It therefore discards what the atom carries from one region into the next: its axial distribution, and the lag of its internal state behind the local fields, which grows toward the edge as γ₊(r) ∝ p(r)/Δ(r)² falls. Its force ignores the cooling, and it omits the transverse recoil of the spontaneous photons, which heats the radial motion. [Chapter 10](../10_trajectories/README.md) restores them all. Neither chapter includes the curvature of the potential of the excited state, which the lattice repels, the optical forces of the 795 nm light, or collisions, which would exchange energy between the radial and the axial motion.

In the experiment the radial temperature is that of the loading: the adiabatic compression of the atoms that the moving lattice carries from the molasses into the core raises the axial temperature by the ratio w(z)/w₀ of the beam radii and the radial one by its square ([Apparatus](../docs/APPARATUS.md)), and the cooling light does not lower it. Its measurement after the transport tests the orbits of this chapter.

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 9.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 9.4](#optimum-tolerances-and-cooling-dynamics), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the atoms of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. Each tone also drives the other ground hyperfine level, about 6.8 GHz from resonance: the arrows of these couplings end in the bands beyond the cuts above and below 5P₁/₂. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 9.2, and a label at the edge of a panel names a virtual level that lies beyond the panel.*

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
| w2 | control | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 10.82 | −6797.1 | 1.3 × 10⁻⁶ |
| x1 | control | \|1,0⟩→\|1′,−1⟩ | 1/12 | 4.42 | −5980.5 | 2.7 × 10⁻⁷ |
| x2 | control | \|1,0⟩→\|2′,−1⟩ | 1/4 | 7.65 | −6797.1 | 6.3 × 10⁻⁷ |
| y1 | control | \|1,+1⟩→\|1′,0⟩ | 1/12 | 4.42 | −5980.5 | 2.7 × 10⁻⁷ |
| y2 | control | \|1,+1⟩→\|2′,0⟩ | 1/12 | 4.42 | −6797.2 | 2.1 × 10⁻⁷ |
| e1 | probe | \|1,−1⟩→\|1′,0⟩ | 1/12 | 0.86 | +854.2 | 5.1 × 10⁻⁷ |
| e2 | probe | \|1,−1⟩→\|2′,0⟩ | 1/12 | 0.86 | +37.6 | 2.6 × 10⁻⁴ |
| f1 | probe | \|1,0⟩→\|1′,+1⟩ | 1/12 | 0.86 | +854.2 | 5.1 × 10⁻⁷ |
| f2 | probe | \|1,0⟩→\|2′,+1⟩ | 1/4 | 1.49 | +37.5 | 7.9 × 10⁻⁴ |
| g2 | probe | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 2.11 | +37.5 | 1.6 × 10⁻³ |
| o1 | probe | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 2.11 | +7688.8 | 3.8 × 10⁻⁸ |
| o2 | probe | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 1.22 | +6872.2 | 1.6 × 10⁻⁸ |
| p1 | probe | \|2,−1⟩→\|1′,0⟩ | 1/4 | 1.49 | +7688.9 | 1.9 × 10⁻⁸ |
| p2 | probe | \|2,−1⟩→\|2′,0⟩ | 1/4 | 1.49 | +6872.2 | 2.4 × 10⁻⁸ |
| q1 | probe | \|2,0⟩→\|1′,+1⟩ | 1/12 | 0.86 | +7688.9 | 6.3 × 10⁻⁹ |
| q2 | probe | \|2,0⟩→\|2′,+1⟩ | 1/4 | 1.49 | +6872.2 | 2.4 × 10⁻⁸ |
| r2 | probe | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 1.22 | +6872.2 | 1.6 × 10⁻⁸ |
| h2 | F = 1 repumper | \|1,−1⟩→\|2′,−2⟩ | 1/2 | 2.99 | +993.8 | 4.5 × 10⁻⁶ |
| i1 | F = 1 repumper | \|1,0⟩→\|1′,−1⟩ | 1/12 | 1.22 | +1810.4 | 2.3 × 10⁻⁷ |
| i2 | F = 1 repumper | \|1,0⟩→\|2′,−1⟩ | 1/4 | 2.11 | +993.8 | 2.3 × 10⁻⁶ |
| j1 | F = 1 repumper | \|1,+1⟩→\|1′,0⟩ | 1/12 | 1.22 | +1810.4 | 2.3 × 10⁻⁷ |
| j2 | F = 1 repumper | \|1,+1⟩→\|2′,0⟩ | 1/12 | 1.22 | +993.7 | 7.5 × 10⁻⁷ |
| s2 | F = 1 repumper | \|2,−1⟩→\|2′,−2⟩ | 1/6 | 1.72 | +7828.5 | 2.4 × 10⁻⁸ |
| t1 | F = 1 repumper | \|2,0⟩→\|1′,−1⟩ | 1/12 | 1.22 | +8645.1 | 1.0 × 10⁻⁸ |
| t2 | F = 1 repumper | \|2,0⟩→\|2′,−1⟩ | 1/4 | 2.11 | +7828.5 | 3.6 × 10⁻⁸ |
| u1 | F = 1 repumper | \|2,+1⟩→\|1′,0⟩ | 1/4 | 2.11 | +8645.2 | 3.0 × 10⁻⁸ |
| u2 | F = 1 repumper | \|2,+1⟩→\|2′,0⟩ | 1/4 | 2.11 | +7828.5 | 3.6 × 10⁻⁸ |
| v1 | F = 1 repumper | \|2,+2⟩→\|1′,+1⟩ | 1/2 | 2.99 | +8645.2 | 6.0 × 10⁻⁸ |
| v2 | F = 1 repumper | \|2,+2⟩→\|2′,+1⟩ | 1/6 | 1.72 | +7828.5 | 2.4 × 10⁻⁸ |
| k1 | F = 2 repumper | \|2,−2⟩→\|1′,−1⟩ | 1/2 | 7.65 | −102.1 | 2.8 × 10⁻³ |
| k2 | F = 2 repumper | \|2,−2⟩→\|2′,−1⟩ | 1/6 | 4.42 | −918.8 | 1.2 × 10⁻⁵ |
| l1 | F = 2 repumper | \|2,−1⟩→\|1′,0⟩ | 1/4 | 5.41 | −102.1 | 1.4 × 10⁻³ |
| l2 | F = 2 repumper | \|2,−1⟩→\|2′,0⟩ | 1/4 | 5.41 | −918.7 | 1.7 × 10⁻⁵ |
| m1 | F = 2 repumper | \|2,0⟩→\|1′,+1⟩ | 1/12 | 3.12 | −102.0 | 4.7 × 10⁻⁴ |
| m2 | F = 2 repumper | \|2,0⟩→\|2′,+1⟩ | 1/4 | 5.41 | −918.7 | 1.7 × 10⁻⁵ |
| n2 | F = 2 repumper | \|2,+1⟩→\|2′,+2⟩ | 1/6 | 4.42 | −918.7 | 1.2 × 10⁻⁵ |
| z1 | F = 2 repumper | \|1,−1⟩→\|1′,0⟩ | 1/12 | 3.12 | −6936.7 | 1.0 × 10⁻⁷ |
| z2 | F = 2 repumper | \|1,−1⟩→\|2′,0⟩ | 1/12 | 3.12 | −7753.3 | 8.1 × 10⁻⁸ |
| aa1 | F = 2 repumper | \|1,0⟩→\|1′,+1⟩ | 1/12 | 3.12 | −6936.7 | 1.0 × 10⁻⁷ |
| aa2 | F = 2 repumper | \|1,0⟩→\|2′,+1⟩ | 1/4 | 5.41 | −7753.4 | 2.4 × 10⁻⁷ |
| ab2 | F = 2 repumper | \|1,+1⟩→\|2′,+2⟩ | 1/2 | 7.65 | −7753.4 | 4.9 × 10⁻⁷ |

The arrow names the letter of Fig. 9.1 and the excited hyperfine level F′ that it reaches. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −0.1 to +0.1 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +5.52 kHz is the detuning of e2 minus that of c2. δ/2π = −71.28 kHz is the detuning of f2 minus that of d2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −0.07 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 9.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 9.2. The transitions of Fig. 9.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, the couplings 6 to 9 GHz from resonance to the other ground hyperfine level included.*

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| axial motion, lattice site, truncated | the lowest 32 bound states of the site where the atom is, or all of them where the site holds fewer | a recoil above them is loss |
| radial motion | classical orbits of the bound atoms, thermal at the initial radial temperature, a hundred times slower than the axial motion | each atom cools along its orbit as an atom at rest at its present radius would |
<!-- end parameters -->

*Table 9.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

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

*Table 9.4. The optimum for the moving cloud from the initial temperature of 200/30 µK, and the settings of the apparatus that realize it.*

### Map

![Optimization maps](images/fig2_map.png)

*__Fig. 9.2. Optimization maps.__ ⟨n⟩ of the moving cloud after 10 ms (a) and in the stationary state (b) on a grid of <!--v:map_grid-->7 × 7<!--/v--> detunings and probe ratios around the optimum (star). The offset ε of the narrow resonance from the red sideband, δ_eff, f_A, R and B are held, so that the powers follow the detuning. White lines are contours.*

At small probe ratios the cooling does not reach its stationary value within 10 ms: the lowest stationary ⟨n⟩ of the map, <!--v:ss_low-->2.5 × 10⁻²<!--/v-->, lies at r = <!--v:ss_low_ratio-->0.0612<!--/v-->, a weaker probe than at the optimum after 10 ms, Ω_p/Ω_c = <!--v:ratio-->0.113<!--/v-->.

### Comparison with chapter 8, and tolerances

At the settings of the optimum of chapter 8, the model of this chapter gives ⟨n⟩ after 10 ms = <!--v:n10_previous_config-->7.0 × 10⁻²<!--/v--> for the moving cloud (Fig. 9.3a). The optimum lies at Δ/2π = <!--v:Delta-->37.6<!--/v--> MHz and Ω_p/Ω_c = <!--v:ratio-->0.113<!--/v-->, against <!--v:Delta_prev-->32.4<!--/v--> MHz and <!--v:ratio_prev-->0.252<!--/v--> at the optimum of chapter 8, and at the axial field B = <!--v:B-->+55 mG<!--/v-->, against <!--v:B_prev-->+59 mG<!--/v-->. There ⟨n⟩ after 10 ms is <!--v:factor-->0.28<!--/v--> times the value of the frozen cloud of chapter 8.

A common change of the powers of the control and the probe by <!--v:power_step-->1.6<!--/v--> percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->0.3<!--/v--> percent, against <!--v:power_tol_prev-->0.1<!--/v--> percent in chapter 8 (Fig. 9.3b). Over ±<!--v:delta_span-->12<!--/v--> kHz around the optimum in δ_eff, ⟨n⟩ after 10 ms rises by at most <!--v:delta_flat-->9<!--/v--> percent (Fig. 9.3c). Along this scan the other coordinates of the search, ε among them, are held, so that the optical powers change with δ_eff. It is not a scan at fixed laboratory powers ([Known limitations](../docs/LIMITATIONS.md)).

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*__Fig. 9.3. Cooling at the optimum and its tolerances.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, and at the optimum of chapter 8 in its own model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning between the light-shifted clock states, around the optimum.*

### Cooling dynamics

This chapter reports the initial temperature of 200/30 µK (radial/axial), with the optimum of Table 9.4. At this optimum the narrow dressed state is γ₊/2π = <!--v:width-->58.53<!--/v--> kHz wide, and a fraction <!--v:lost-->below 10⁻⁴<!--/v--> of the atoms is lost in 10 ms.

![Cooling dynamics](images/fig4_dynamics.png)

*__Fig. 9.4. Cooling dynamics.__ (a) ⟨n⟩ of the moving cloud against time from 200/30 µK at its optimum. (b) The populations P_n of the axial levels at <!--v:dynamics_times-->0, 0.3, 1, 3 and 10<!--/v--> ms.*

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 9.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +57.9 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies +95.8 kHz from the red sideband at +299.2 kHz and is γ/2π = 57.6 kHz wide (full width at half maximum), 0.010 Γ. The red sideband is excited 33 times as strongly as the blue one (e). The narrow peak of the second Λ system, through |2′,+1⟩ and |1′,+1⟩, lies +67.3 kHz from the red sideband and is 38.8 kHz wide. It excites the red sideband 17 times as strongly as the blue one.
<!-- end fano_text -->

The Fano profile is that of an atom at rest on the fiber axis, while [Cooling along the orbits](#cooling-along-the-orbits) gives the cooling of an atom at rest at every distance from the axis, and that of the moving atoms.

## Cooling along the orbits

<!-- begin orbits_text -->
![The radial motion at the optimum](images/fig6_orbits.png)

*__Fig. 9.6. The radial motion at the optimum.__ (a) The stationary ⟨n⟩ n_s of an atom at rest at the distance r from the axis, and its ⟨n⟩ after 10 ms from the initial temperature of 200/30 µK, up to the cut of the cloud. (b) ⟨n⟩ of the cloud against time, for the moving atoms and for the same atoms at rest at their starting positions. (c) ⟨n⟩ of one atom against time on an orbit that reaches 17.7 µm from the axis and passes 0.6 µm from it, with n_s of the site where the atom is. (d) ⟨n⟩ after 10 ms of the atoms of each orbit, moving and at rest at their starting positions, against the largest distance of the orbit from the axis. Red marks what this chapter adds: a passage of a moving atom through the region of best cooling.*

At the optimum an atom at rest cools best 8.2 µm from the axis, to n_s = 8.31 × 10⁻³, against 3.89 × 10⁻² on the axis and 1.47 at the cut, 24.5 µm from the axis, where it relaxes at 0.00 ms⁻¹ instead of 0.6 ms⁻¹ (a). A moving atom passes through these sites in turn: its ⟨n⟩ falls fastest while it crosses the region of best cooling and follows n_s of the site where it is with a delay set by the cooling rate (c). Averaged over the cloud, ⟨n⟩ after 10 ms is 2.9 × 10⁻² for the moving atoms, against 4.2 × 10⁻¹ for the same atoms at rest at their starting positions (b), and every orbit that reaches beyond the region of best cooling gains from the motion (d). The cloud counts the bound atoms whose orbits stay inside the cut: all those with an energy below the radial potential at the cut, and those above it whose angular momentum turns them inside it. It leaves out the bound atoms whose orbits cross the cut, a fraction 0.10 of the bound atoms, and the atoms above the depth of the trap, a fraction 0.43 of the thermal distribution at 200 µK.
<!-- end orbits_text -->

The radial motion carries each atom through sites that cool very differently, and a moving atom averages them along its orbit, weighted by their cooling rates, so that the moving cloud ends below the same atoms at rest, which stay in the sites that cool worst. The description is quasi-static: it neglects the lag of the internal state behind the fields along the orbit, and the departure of the axial distribution of a moving atom from that of an atom at rest with the same ⟨n⟩. [Chapter 10](../10_trajectories/README.md) follows single atoms along their orbits with the explicit time-dependent dynamics and finds that these approximations overestimate ⟨n⟩ by far more than the two percent to which the chapters converge their results. Its quantum trajectories therefore replace this description, and they add the radial recoil of every spontaneous photon. The inhomogeneous intensity of the guided mode remains the limit, which a second radio-frequency tone on the acousto-optic modulator may compensate.

## Clock-state light shifts and scattering

<!-- begin processes_text -->
![Light shifts and scattering of the clock states](images/fig7_shifts.png)

*__Fig. 9.7. Light shifts and scattering of the clock states by each tone.__ At the optimum, for an atom on the fiber axis, through the couplings that the master equation eliminates. (a) The light shift of |1,−1⟩ (filled) and of |2,+1⟩ (hatched) by each tone and by the four together, and (b) the rate at which each tone excites them, on a logarithmic scale. Every tone also drives the clock state of the other ground hyperfine level, 6 to 9 GHz from resonance: these couplings shift |1,−1⟩ by −4.98 kHz, through the control and the F = 2 repumper, and |2,+1⟩ by +0.33 kHz, through the probe and the F = 1 repumper. A 0 marks a tone whose couplings to a clock state all lie in its coherent block, which the master equation keeps.*
<!-- end processes_text -->

Together the tones shift |1,−1⟩ by <!--v:shift_g1-->−2.7<!--/v--> kHz and |2,+1⟩ by <!--v:shift_g2-->−5.0<!--/v--> kHz on the axis (Fig. 9.7a). Through the same couplings the tones empty |1,−1⟩, the main component of the dark state, at <!--v:rate_g1-->1.1 × 10²<!--/v--> s⁻¹, the largest share through the <!--v:dominant-->F = 1 repumper<!--/v--> (<!--v:rate_dominant-->8.2 × 10¹<!--/v--> s⁻¹, Fig. 9.7b). After 10 ms a fraction <!--v:outside-->0.17<!--/v--> of the atoms of the cloud is outside the clock pair, mostly in <!--v:outside_1-->|1,0⟩<!--/v--> (<!--v:outside_1_pop-->0.13<!--/v-->) and <!--v:outside_2-->|1,+1⟩<!--/v--> (<!--v:outside_2_pop-->0.03<!--/v-->).

[Chapter 10](../10_trajectories/README.md) follows each atom with its full internal and axial state as quantum trajectories, which test this quasi-static description and add the transverse recoil of every spontaneous photon.

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
