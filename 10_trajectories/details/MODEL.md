# 10. Quantum trajectories: model and parameters

<!-- begin nav -->
[← 9. Radial motion](../../09_radial_motion/README.md) · [10. Quantum trajectories](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Trajectories along the orbits](#trajectories-along-the-orbits) · [Quantum jumps, recoil and survival](#quantum-jumps-recoil-and-survival) · [Level scheme and transitions](#level-scheme-and-transitions) · [Parameters](#parameters)
<!-- end contents -->

## Trajectories along the orbits

Chapter 9 describes a moving atom by its mean axial occupation alone, which relaxes at every instant as that of an atom at rest at its present radius would. This chapter follows each atom with its full state, internal and axial, along its classical radial orbit: the master equation of the site where the atom is, unraveled into quantum trajectories in which each spontaneous photon is a quantum jump ([`core/trajectories.py`](../../core/trajectories.py)). The trajectories test the quasi-static description of chapter 9, and they add the transverse recoil of the photons, which heats the radial motion.

The state of an atom is a vector in one block of the master equation of chapter 8 at the radius of the atom: the internal sublevels of the block times the axial levels of the site. The generators are computed at radii <!--v:spacing-->0.16<!--/v--> µm apart, from the axis through the cut of the cloud at <!--v:cut-->20.0<!--/v--> µm to the wall of the core at <!--v:wall-->24.5<!--/v--> µm, and an atom uses that of the radius nearest to it. Between two spontaneous photons the state evolves under the non-Hermitian Hamiltonian H − iK/2 of its block, K being the sum of the products L†L of the jump operators, and its squared norm decays at the emission rate. When the squared norm falls to a random number drawn at the previous photon, a photon is emitted: its channel, the decay into one ground sublevel with one direction of emission, is drawn with its probability, and the state jumps to the normalized result, which carries the axial recoil of the photon. A recoil above the bound axial levels of the site removes the atom, as in the master equation ([Appendix A](APPENDIX.md)). Each atom starts in |1,−1⟩, with an axial level drawn from the thermal distribution of its starting site at the initial axial temperature.

The radial motion is classical. Each atom of chapter 9, a thermal orbit with one of its starting phases, moves under the radial force of [Eq. (3) of chapter 9](../../09_radial_motion/details/MODEL.md#the-dressed-states-along-an-orbit), −V′(r)[1 − ⟨ψ|sin²(k_t z)|ψ⟩], taken in the axial state ψ of its own trajectory, integrated by the velocity Verlet method in steps of <!--v:step-->1<!--/v--> µs. The atoms of the cloud are those of chapter 9, the radially bound atoms whose orbits stay inside the cut of the cloud ([Appendix 8B](../../08_cloud/details/APPENDIX.md#b-thermal-distribution-and-quadrature)). Every fraction of atoms lost in this chapter is a fraction of these atoms. An emitted photon kicks the atom by ħk√(1 − u²) across the axis in a random direction, u being the cosine of its direction of emission on the fiber axis. On average the kick adds E_R(1 − u²) to the radial energy, with E_R = h²/(2mλ²) = <!--v:E_R-->0.174<!--/v--> µK the recoil energy of a 795 nm photon ([Appendix B](APPENDIX.md)). An atom that reaches the wall of the core is lost on it, and an atom that enters a site binding fewer axial levels than it occupies leaves the trap with the probability of the levels above ([Appendix C](APPENDIX.md)).

The ⟨n⟩ of one trajectory is near zero most of the time and near one for a while after a photon has heated it, so that its standard deviation over the trajectories is about <!--v:spread-->6<!--/v--> times its mean ([Trajectories at the optimum](TRAJECTORIES.md)): a standard error of two percent of ⟨n⟩ takes about <!--v:count_2pct-->8 × 10⁴<!--/v--> trajectories. The trajectories are shared among the atoms of the cloud in proportion to their weights, and ⟨n⟩ of the cloud is the stratified mean over the atoms still trapped, with its standard error ([Appendix D](APPENDIX.md)). The random numbers of a trajectory depend on its index and on the run alone, so that the same atom with and without the radial recoil, or at neighboring settings of the search, draws the same numbers, and the standard error of a difference is taken from the differences of the paired trajectories.

## Quantum jumps, recoil and survival

The trajectories unravel the master equation into quantum jumps ([Appendix A](APPENDIX.md)), and their physics is that of the dressed states. Between photons the state evolves under H − iK/2, whose eigenstates in the Λ system are the dressed states of [Sect. 0.5](../../00_theory/details/DRESSED_STATES.md#05-dressed-states-and-the-autlertownes-doublet), with complex energies carrying their widths: the narrow state decays at γ₊, the broad one at γ₋, and the dark state |D⟩ not at all at two-photon resonance. A photon takes the atom from one manifold of the dressed atom ([Sect. 0.5](../../00_theory/details/DRESSED_STATES.md#05-dressed-states-and-the-autlertownes-doublet)) to the next lower one, with the recoil e^{−iηu(a + a†)} of a photon emitted with the cosine u on the axis, Eq. (0.18). A trajectory is thus the radiative cascade of one atom, read photon by photon, and the mean of many obeys the master equation ([Fig. 10.2](CHECK.md)).

In the Λ system of the probe and the control, an atom in |D, n⟩ couples to the light only through its motion, [Eq. (0.21)](../../00_theory/details/MOTION.md#08-the-coupling-of-the-dark-state-to-the-motion): at the rate nA₋ the red sideband excites it into the narrow state with one quantum less, and at (n + 1)A₊ the blue sideband with one more. The narrow state is mostly |B⟩ ≃ |g₂⟩, from which the atom returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩ ([Sect. 0.11](../../00_theory/details/RATES.md#011-cooling-condition-and-cooling-limit)), so that each quantum removed costs several photons. The other tones also excite the clock states, through the couplings that the master equation eliminates, at the rates of [Fig. 9.7](../../09_radial_motion/details/MODEL.md#clock-state-light-shifts-and-scattering) at the optimum of chapter 9, so that a dark atom also scatters photons without a sideband excitation. A trajectory stays dark in its axial ground level for long stretches, and its ⟨n⟩ jumps at a heating photon ([Fig. 10.6](TRAJECTORIES.md)).

Each emitted photon kicks the atom by ħku along the axis. In the Lamb–Dicke regime it raises or lowers n with the probabilities (ηu)²(n + 1) and (ηu)²n, adding η²⟨u²⟩ quanta on average, with ⟨u²⟩ = 2/5 for a σ and 1/5 for a π photon. The photons scattered after a sideband excitation add this heating at a higher order in η than the rates of Eq. (0.22), while those that the eliminated couplings scatter from the clock states add it at their own rate, at the same order as those rates. The trajectories apply the exact recoil operator of the site to every photon. The same photon kicks the atom across the axis by ħk(1 − u²)^{1/2} in a uniform azimuth, while the absorbed photons of the guided beams carry momentum along the axis only. The transverse kicks add to the radial velocity as a random walk, each raising the radial energy by E_R(1 − u²) on average, 3E_R/5 for a σ and 4E_R/5 for a π photon ([Appendix B](APPENDIX.md)). Nothing cools the radial motion (Sect. 0.9), so this heating accumulates, but each kick is far below the thermal radial energy (Fig. 10.6).

The trajectories hold the joint state of the internal sublevels, the axial levels and the radius, which the quasi-static description of [chapter 9](../../09_radial_motion/details/MODEL.md#the-dressed-states-along-an-orbit) reduces to ⟨n⟩ at each radius. An atom cooled into |D, 0⟩ in the region of best cooling reaches the weakly lit edge still dark and in its axial ground level, and leaves this state only through a photon, which the weak light there makes rare. Its photons, heating and kicks come where the light excites it, and its force is Eq. (3) of chapter 9 with its own axial state, which changes at each photon. The difference between the two descriptions measures these correlations (Fig. 10.2).

⟨n⟩ of the cloud is the mean over the atoms still trapped, and the survival is the fraction of the modeled thermal distribution that they form. Of the atoms that a thermal distribution at the initial temperature places in the core, those above the depth of the trap and the bound atoms whose orbits reach beyond the cut count as lost at the outset, and those that the trajectories lose count when they are lost ([Appendix C](APPENDIX.md)). The survival is therefore not a loading efficiency: the model follows neither the molasses nor the transport, and no transport brings the atoms above the depth into the core.

In the experiment, axial motional sideband spectroscopy tests these predictions: in the Lamb–Dicke regime the ratio of the red to the blue sideband is ⟨n⟩/(⟨n⟩ + 1) for any distribution of the levels, and the population P₀ of the axial ground level is 1/(1 + ⟨n⟩) for a thermal distribution and at least 1 − ⟨n⟩ for any. The number of atoms still trapped after the same time with and without the cooling light measures the loss, and separates cooling from the selective loss of hot atoms, which also lowers ⟨n⟩ of the remaining atoms.

## Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](../images/fig1_scheme.png)

*__Fig. 10.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 10.4](OPTIMUM.md), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the trajectories of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 10.2, and a label at the edge of a panel names a virtual level that lies beyond the panel.*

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

The arrow names the letter of Fig. 10.1 and the excited hyperfine level F′ that it reaches. A dash (—) marks the 24 transitions beyond the drawn range. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −0.1 to +0.1 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +5.52 kHz is the detuning of e2 minus that of c2. δ/2π = −71.28 kHz is the detuning of f2 minus that of d2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −0.07 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 10.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 10.2. The transitions of Fig. 10.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, and below them the transitions beyond the drawn range.*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| radial motion, followed | classical orbits of the bound atoms, thermal at the initial radial temperature, a hundred times slower than the axial motion | the state of each atom evolves with the fields of the site where the atom is. The axial levels keep their index, and a level that the site no longer binds is loss |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | trajectories of single atoms, and the radial heating by the transverse recoil |
<!-- end parameters -->

*Table 10.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../../01_three_level/details/MODEL.md#parameters).*
