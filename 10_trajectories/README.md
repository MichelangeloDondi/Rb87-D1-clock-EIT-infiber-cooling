# 10. Quantum trajectories

<!-- begin nav -->
[← 9. Radial motion](../09_radial_motion/README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md)
<!-- end nav -->

Chapter 9 describes a moving atom by its ⟨n⟩ alone, relaxing as at rest at its present radius. Here each atom is a quantum trajectory of its internal and axial state: each photon is a jump with its axial and transverse recoil, the radial force follows the atom's own axial state, and an atom entering a site that binds fewer levels than it occupies is lost. At its optimum, chapter 9 gives an ⟨n⟩ after 10 ms <!--v:qs_excess_main-->61<!--/v--> percent above the trajectories ([comparison](#the-quasi-static-description-tested)). The transverse recoil changes it by <!--v:recoil-->(+8.2 ± 6.7) × 10⁻⁴<!--/v-->, <!--v:recoil_z-->1.2<!--/v--> standard errors from zero. The sideband asymmetry measures ⟨n⟩, and 1 − ⟨n⟩ bounds the ground-level population from below.

<!-- begin result -->
At the optimum of chapter 9 and from the initial temperature of 200/30 µK, the mean axial occupation ⟨n⟩ of 99993 quantum trajectories falls from 2.498 to (1.817 ± 0.033) × 10⁻² in 10 ms, and 98 percent of the atoms end in the axial ground level. A separate run of 40008 trajectories at the same settings gives (1.755 ± 0.055) × 10⁻², whereas the quasi-static description of chapter 9, which this chapter replaces, gives 2.9 × 10⁻² (Table 10.1).
<!-- end result -->

<!-- begin summary -->
| | chapter 9 | chapter 10 |
|---|---|---|
| ⟨n⟩ after 10 ms, quasi-static description of chapter 9 | 2.9 × 10⁻² | — |
| ⟨n⟩ after 10 ms, quantum trajectories | (1.755 ± 0.055) × 10⁻² | (1.817 ± 0.033) × 10⁻² |
| detuning of the control Δ/2π | 37.6 MHz | 37.6 MHz |
| two-photon detuning of the tones δ/2π | +5.5 kHz | +5.5 kHz |
| axial magnetic field B | +55 mG | +55 mG |
| EOM: frequency f_EOM, index β | 7791 MHz, 0.532 | 7791 MHz, 0.532 |
| frequency shift f_A of the AOM, its drive frequency \|f_A\|/2 | −956 MHz, 478 MHz | −956 MHz, 478 MHz |
| back-reflection R | 0.50 | 0.50 |
| forward power at the atoms | 0.141 µW | 0.141 µW |
<!-- end summary -->

*Table 10.1. ⟨n⟩ after 10 ms and the settings of chapters 9 and 10 for the initial temperature of <!--v:T_radial-->200<!--/v-->/<!--v:T_axial-->30<!--/v--> µK (radial/axial), with every atom initially in |F = 1, m_F = −1⟩. ⟨n⟩ is the mean over the atoms still trapped, for the trajectories with its standard error.*

<!-- begin contents -->
**Contents:** [Model and parameters](#model-and-parameters) · [The quasi-static description tested](#the-quasi-static-description-tested) · [Optimum, map and cooling beyond 10 ms](#optimum-map-and-cooling-beyond-10-ms) · [Fano profile](#fano-profile) · [Trajectories at the optimum](#trajectories-at-the-optimum)
<!-- end contents -->

## Model and parameters

### Trajectories along the orbits

Chapter 9 describes a moving atom by its mean axial occupation alone, which relaxes at every instant as that of an atom at rest at its present radius would. This chapter follows each atom with its full state, internal and axial, along its classical radial orbit: the master equation of the site where the atom is, unraveled into quantum trajectories in which each spontaneous photon is a quantum jump ([`core/trajectories.py`](../core/trajectories.py)). The trajectories test the quasi-static description of chapter 9, and they add the transverse recoil of the photons, which heats the radial motion.

The state of an atom is a vector in one block of the master equation of chapter 8 at the radius of the atom: the internal sublevels of the block times the axial levels of the site. The generators are computed at radii <!--v:spacing-->0.16<!--/v--> µm apart, from the axis through the cut of the cloud at <!--v:cut-->20.0<!--/v--> µm to the wall of the core at <!--v:wall-->24.5<!--/v--> µm, and an atom uses that of the radius nearest to it. Between two spontaneous photons the state evolves under the non-Hermitian Hamiltonian H − iK/2 of its block, K being the sum of the products L†L of the jump operators, and its squared norm decays at the emission rate. When the squared norm falls to a random number drawn at the previous photon, a photon is emitted: its channel, the decay into one ground sublevel with one direction of emission, is drawn with its probability, and the state jumps to the normalized result, which carries the axial recoil of the photon. A recoil above the bound axial levels of the site removes the atom, as in the master equation ([Appendix A](APPENDIX.md)). Each atom starts in |1,−1⟩, with an axial level drawn from the thermal distribution of its starting site at the initial axial temperature.

The radial motion is classical. Each atom of chapter 9, a thermal orbit with one of its starting phases, moves under the radial force of [Eq. (3) of chapter 9](../09_radial_motion/README.md#the-dressed-states-along-an-orbit), −V′(r)[1 − ⟨ψ|sin²(k_t z)|ψ⟩], taken in the axial state ψ of its own trajectory, integrated by the velocity Verlet method in steps of <!--v:step-->1<!--/v--> µs. The atoms of the cloud are those of chapter 9, the radially bound atoms whose orbits stay inside the cut of the cloud ([Appendix 8B](../08_cloud/APPENDIX.md#b-thermal-distribution-and-quadrature)). Every fraction of atoms lost in this chapter is a fraction of these atoms. An emitted photon kicks the atom by ħk√(1 − u²) across the axis in a random direction, u being the cosine of its direction of emission on the fiber axis. On average the kick adds E_R(1 − u²) to the radial energy, with E_R = h²/(2mλ²) = <!--v:E_R-->0.174<!--/v--> µK the recoil energy of a 795 nm photon ([Appendix B](APPENDIX.md)). An atom that reaches the wall of the core is lost on it, and an atom that enters a site binding fewer axial levels than it occupies leaves the trap with the probability of the levels above ([Appendix C](APPENDIX.md)).

The ⟨n⟩ of one trajectory is near zero most of the time and near one for a while after a photon has heated it, so that its standard deviation over the trajectories is about <!--v:spread-->6<!--/v--> times its mean ([Trajectories at the optimum](#trajectories-at-the-optimum)): a standard error of two percent of ⟨n⟩ takes about <!--v:count_2pct-->8 × 10⁴<!--/v--> trajectories. The trajectories are shared among the atoms of the cloud in proportion to their weights, and ⟨n⟩ of the cloud is the stratified mean over the atoms still trapped, with its standard error ([Appendix D](APPENDIX.md)). The random numbers of a trajectory depend on its index and on the run alone, so that the same atom with and without the radial recoil, or at neighboring settings of the search, draws the same numbers, and the standard error of a difference is taken from the differences of the paired trajectories.

### Quantum jumps, recoil and survival

The trajectories unravel the master equation into quantum jumps ([Appendix A](APPENDIX.md)), and their physics is that of the dressed states. Between photons the state evolves under H − iK/2, whose eigenstates in the Λ system are the dressed states of [Sect. 0.5](../00_theory/README.md#05-dressed-states-and-the-autlertownes-doublet), with complex energies carrying their widths: the narrow state decays at γ₊, the broad one at γ₋, and the dark state |D⟩ not at all at two-photon resonance. A photon takes the atom from one manifold of the dressed atom ([Sect. 0.5](../00_theory/README.md#05-dressed-states-and-the-autlertownes-doublet)) to the next lower one, with the recoil e^{−iηu(a + a†)} of a photon emitted with the cosine u on the axis, Eq. (0.18). A trajectory is thus the radiative cascade of one atom, read photon by photon, and the mean of many obeys the master equation ([Fig. 10.2](#the-quasi-static-description-tested)).

In the Λ system of the probe and the control, an atom in |D, n⟩ couples to the light only through its motion, [Eq. (0.21)](../00_theory/README.md#08-the-coupling-of-the-dark-state-to-the-motion): at the rate nA₋ the red sideband excites it into the narrow state with one quantum less, and at (n + 1)A₊ the blue sideband with one more. The narrow state is mostly |B⟩ ≃ |g₂⟩, from which the atom returns to |D⟩ ≃ |g₁⟩ only through a decay into |g₁⟩ ([Sect. 0.11](../00_theory/README.md#011-cooling-condition-and-cooling-limit)), so that each quantum removed costs several photons. The other tones also excite the clock states, through the couplings that the master equation eliminates, at the rates of [Fig. 9.7](../09_radial_motion/README.md#clock-state-light-shifts-and-scattering) at the optimum of chapter 9, so that a dark atom also scatters photons without a sideband excitation. A trajectory stays dark in its axial ground level for long stretches, and its ⟨n⟩ jumps at a heating photon ([Fig. 10.6](#trajectories-at-the-optimum)).

Each emitted photon kicks the atom by ħku along the axis. In the Lamb–Dicke regime it raises or lowers n with the probabilities (ηu)²(n + 1) and (ηu)²n, adding η²⟨u²⟩ quanta on average, with ⟨u²⟩ = 2/5 for a σ and 1/5 for a π photon. The photons scattered after a sideband excitation add this heating at a higher order in η than the rates of Eq. (0.22), while those that the eliminated couplings scatter from the clock states add it at their own rate, at the same order as those rates. The trajectories apply the exact recoil operator of the site to every photon. The same photon kicks the atom across the axis by ħk(1 − u²)^{1/2} in a uniform azimuth, while the absorbed photons of the guided beams carry momentum along the axis only. The transverse kicks add to the radial velocity as a random walk, each raising the radial energy by E_R(1 − u²) on average, 3E_R/5 for a σ and 4E_R/5 for a π photon ([Appendix B](APPENDIX.md)). Nothing cools the radial motion (Sect. 0.9), so this heating accumulates, but each kick is far below the thermal radial energy (Fig. 10.6).

The trajectories hold the joint state of the internal sublevels, the axial levels and the radius, which the quasi-static description of [chapter 9](../09_radial_motion/README.md#the-dressed-states-along-an-orbit) reduces to ⟨n⟩ at each radius. An atom cooled into |D, 0⟩ in the region of best cooling reaches the weakly lit edge still dark and in its axial ground level, and leaves this state only through a photon, which the weak light there makes rare. Its photons, heating and kicks come where the light excites it, and its force is Eq. (3) of chapter 9 with its own axial state, which changes at each photon. The difference between the two descriptions measures these correlations (Fig. 10.2).

⟨n⟩ of the cloud is the mean over the atoms still trapped, and the survival is the fraction of the modeled thermal distribution that they form. Of the atoms that a thermal distribution at the initial temperature places in the core, those above the depth of the trap and the bound atoms whose orbits reach beyond the cut count as lost at the outset, and those that the trajectories lose count when they are lost ([Appendix C](APPENDIX.md)). The survival is therefore not a loading efficiency: the model follows neither the molasses nor the transport, and no transport brings the atoms above the depth into the core.

In the experiment, axial motional sideband spectroscopy tests these predictions: in the Lamb–Dicke regime the ratio of the red to the blue sideband is ⟨n⟩/(⟨n⟩ + 1) for any distribution of the levels, and the population P₀ of the axial ground level is 1/(1 + ⟨n⟩) for a thermal distribution and at least 1 − ⟨n⟩ for any. The number of atoms still trapped after the same time with and without the cooling light measures the loss, and separates cooling from the selective loss of hot atoms, which also lowers ⟨n⟩ of the remaining atoms.

### Level scheme and transitions

![The D1 manifold with the paths through F′ = 1 at the optimum](images/fig1_scheme.png)

*__Fig. 10.1. The D1 manifold with the paths through F′ = 1 at the optimum.__ The optimum of [Table 10.4](#optimum-map-and-cooling-beyond-10-ms), for an atom on the fiber axis. (a) Both Λ systems of the probe and the control are coherent through both excited hyperfine levels: the clock pair through |2′,0⟩ and |1′,0⟩ (vermilion), and the second pair through |2′,+1⟩ and |1′,+1⟩ (purple), each with the dark state of its two shaded ground sublevels. The settings of the electro-optic modulator (EOM) and the acousto-optic modulator (AOM) stand above the scheme. The gray figures next to the sublevels are their populations after 10 ms at the optimum, averaged over the trajectories of the cloud. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it, evaluated with the couplings on the fiber axis. Each tone also drives the other ground hyperfine level, about 6.8 GHz from resonance: the arrows of these couplings end in the bands beyond the cuts above and below 5P₁/₂. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right: the Zeeman splitting, the Stark shift of the lattice light (gray arrow), and the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of Table 10.2, and a label at the edge of a panel names a virtual level that lies beyond the panel.*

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

The arrow names the letter of Fig. 10.1 and the excited hyperfine level F′ that it reaches. D is the detuning of the tone from the transition in the field and the trap light, which shift it by +31.3 MHz (Stark) and by −0.1 to +0.1 MHz (Zeeman). The dipole factor is the line strength |⟨e|er_q|g⟩|² between the eigenstates for the polarization of the tone, in units of |⟨J = 1/2‖er‖J′ = 1/2⟩|², and s = 2Ω²/(Γ² + 4D²) is the saturation parameter. The tones: control (carrier, +z, σ⁻), probe (+1 sideband, −z, σ⁺), F = 1 repumper (+1 sideband, +z, σ⁻) and F = 2 repumper (carrier, −z, σ⁺). δ/2π = +5.52 kHz is the detuning of e2 minus that of c2. δ/2π = −71.28 kHz is the detuning of f2 minus that of d2. The dark state of |1,0⟩ and |2,+2⟩ through |2′,+1⟩ lies δ/2π = −0.07 MHz from two-photon resonance: the detuning of the probe on |1,0⟩→|2′,+1⟩ minus that of the control on |2,+2⟩→|2′,+1⟩. The visual cuts of Fig. 10.1 remove the D1 frequency, 377.107 463 380(11) THz (794.978 851 156(23) nm in vacuum), and the ground hyperfine splitting, 6.834 682 610 904 290(90) GHz, the literature values with their uncertainties in the last digits [D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), Tables 4 and 5, from G. P. Barwood et al., Appl. Phys. B **53**, 142 (1991) and S. Bize et al., Europhys. Lett. **45**, 558 (1999)].
<!-- end transitions -->

*Table 10.2. The transitions of Fig. 10.1 for an atom on the fiber axis, under the tone that drives each: the letter of its arrow and the excited hyperfine level it reaches, its dipole factor, Rabi frequency, detuning and saturation parameter, the couplings 6 to 9 GHz from resonance to the other ground hyperfine level included.*

### Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| radial motion, followed | classical orbits of the bound atoms, thermal at the initial radial temperature, a hundred times slower than the axial motion | the state of each atom evolves with the fields of the site where the atom is. The axial levels keep their index, and a level that the site no longer binds is loss |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | trajectories of single atoms, and the radial heating by the transverse recoil |
<!-- end parameters -->

*Table 10.3. The parameters that this chapter adds or changes. Every other parameter keeps its value from the previous chapters, beginning with [Table 1.2](../01_three_level/README.md#parameters).*

## The quasi-static description tested

<!-- begin check_text -->
![The quasi-static description tested](images/fig2_check.png)

*__Fig. 10.2. The quasi-static description of chapter 9 tested.__ (a) ⟨n⟩ against time of 10000 trajectories of an atom at rest at r = 0.0 µm (solid) and at r = 11.9 µm (dash-dotted), with their standard errors (bands), and the master equation of chapter 8 at the same distances from the axis (dotted). (b) ⟨n⟩ of the cloud at the optimum of chapter 9: the quasi-static description of that chapter (dashed), and 40008 trajectories without and with the radial recoil (bands). (c) ⟨n⟩ after 10 ms of the atoms of each orbit at that optimum, against the largest distance of the orbit from the axis: quasi-static (open circles), and the trajectories without and with the radial recoil, with their standard errors.*

The trajectories of an atom at rest reproduce the master equation of chapter 8 at its distance from the axis: after 10 ms they give (3.97 ± 0.12) × 10⁻² on the axis and (6.90 ± 0.22) × 10⁻² at r = 11.9 µm, 0.5 and 0.1 standard errors from the master equation, and along the whole curve they stay within 2.3 standard errors of it (a). At the optimum of chapter 9, the trajectories without the radial recoil follow the atoms of that chapter with the full state of each atom instead of its ⟨n⟩ alone. They give ⟨n⟩ after 10 ms = (1.687 ± 0.047) × 10⁻² for the cloud, where the description of that chapter gives 2.9 × 10⁻², 73 percent more, while after 1 ms the two differ by less than 1 percent (b). The difference lies far above the two percent to which the chapters converge their results, and this chapter keeps the explicit trajectories. The difference combines the three ways in which they differ from that description, named below. The radial recoil, which chapter 9 neglects, changes ⟨n⟩ after 10 ms by (+8.2 ± 6.7) × 10⁻⁴, and its mean over 15 to 20 ms by (+1.0 ± 2.7) × 10⁻⁴ (b, c). In the radial force of chapter 9, with the populations of each atom's thermal start held fixed, the orbits stay those of that chapter, and the trajectories without the radial recoil give (1.876 ± 0.054) × 10⁻²: the quasi-static description accounts for 85 percent of the difference after 10 ms, and the force of each atom's own state, with the losses that its changing orbit brings, for the rest. With that force 1.1 × 10⁻² of the cloud is lost by 10 ms on entering a site that binds fewer levels than it occupies, against 2.7 × 10⁻³ in the force of chapter 9.
<!-- end check_text -->

Followed with the full state of each atom, the cloud at the optimum of chapter 9 cools further than the description of that chapter predicts: <!--v:previous_count-->40008<!--/v--> trajectories with the radial recoil give ⟨n⟩ after 10 ms = <!--v:n10_with-->(1.755 ± 0.055) × 10⁻²<!--/v-->, where chapter 9 gives <!--v:n10_qs-->2.9 × 10⁻²<!--/v-->, <!--v:qs_excess-->67<!--/v--> percent more. The trajectories of an atom at rest reproduce the master equation of chapter 8 (Fig. 10.2a), so that the difference comes from the description of a moving atom, in which the trajectories differ from chapter 9 in three ways. They carry the axial distribution and the internal state of each atom from one region of the core into the next, where chapter 9 keeps only its ⟨n⟩, which relaxes at each instant as that of an atom at rest at the same radius would. Their radial force takes each atom's own axial state, where chapter 9 takes the populations of its thermal start, so that only here do the orbits shrink as the atoms cool. And they lose an atom that enters a site binding fewer axial levels than it occupies, which chapter 9 keeps. These are hot atoms, whose loss lowers the mean of the atoms still trapped. The difference comes from the orbits that reach the weakly lit edge of the cloud (Fig. 10.2c), where all three act, and the difference given here combines them.

## Optimum, map and cooling beyond 10 ms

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
| AOM, passed twice by the backward beam: shift f_A, drive frequency \|f_A\|/2, diffraction order | −956 MHz, 478 MHz, −1, held |
| back-reflection R, a setting of at most 0.5 | 0.50, at this bound, held |
| EOM: f_EOM, index β | 7791 MHz, 0.532 |
| forward power at the atoms | 0.141 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1810 MHz, −102 MHz |
| ⟨n⟩ after 10 ms | (1.817 ± 0.033) × 10⁻² |
| population outside the axial ground level after 10 ms, 1 − P₀ | 1.5 × 10⁻² |
| ⟨n⟩ after 20 ms, and its mean over 15 to 20 ms | (1.605 ± 0.029) × 10⁻², (1.613 ± 0.013) × 10⁻² |
<!-- end optimum -->

*Table 10.4. The optimum of the trajectories, and the settings of the apparatus that realize it.*

### Map

![Optimization map](images/fig3_map.png)

*__Fig. 10.3. Optimization map.__ (a) ⟨n⟩ after 10 ms of <!--v:map_count-->4351<!--/v--> trajectories at each point of a grid of 7 × 7 detunings and probe ratios around the optimum (star), with ε, δ_eff, f_A, R and B held, so that the powers follow the detuning. (b) The same points against the quasi-static description of chapter 9 at the same settings, with their standard errors, and the line of equal values (dashed).*

Over the <!--v:map_points-->49<!--/v--> points of the map the trajectories give between <!--v:map_low-->0.45<!--/v--> and <!--v:map_high-->0.79<!--/v--> times the quasi-static value, and <!--v:map_center-->0.58<!--/v--> times at the optimum<!--v:map_lowest-->, where both are lowest<!--/v--> (Fig. 10.3b). <!--v:discussion_optimum-->The quasi-static description misjudges ⟨n⟩, which the trajectories put at 0.45 to 0.79 times its value over the map, but, within the resolution of the search, not the settings that minimize it: every neighbor of the optimum of chapter 9 in the search raises ⟨n⟩ after 10 ms, and the trajectories of the map are lowest at the same settings (Figs. 10.3 and 10.4).<!--/v-->

### Search around the optimum of chapter 9

The search is a compass search from the optimum of chapter 9 over the detuning, the probe ratio, ε, δ_eff and the field, with the frequency shift f_A of the acousto-optic modulator and the back-reflection held. Its steps are the spacings of the map in Δ and r, over which the quasi-static ⟨n⟩ of chapter 9 rises by <!--v:qs_step_low-->7<!--/v--> to <!--v:qs_step_high-->23<!--/v--> percent around its optimum ([Fig. 9.2](../09_radial_motion/README.md#optimum-tolerances-and-cooling-dynamics)). They are <!--v:step_eps-->20<!--/v--> kHz in ε and δ_eff, and <!--v:step_B-->0.02<!--/v--> G in the field, which moves the two-photon resonance of the second Λ system against that of the clock pair by <!--v:step_B_kHz-->28<!--/v--> kHz, <!--v:step_B_width-->0.48<!--/v--> times the width of the narrow resonance at the optimum of chapter 9. At each iteration the center and its ten neighbors, one step up and one step down in each coordinate, are each evaluated with the same <!--v:search_count-->20000<!--/v--> trajectories. The best neighbor becomes the center if it lowers ⟨n⟩ after 10 ms by more than <!--v:significance-->2.5<!--/v--> standard errors of the difference, about <!--v:resolution-->14<!--/v--> percent. Otherwise the search ends, because a smaller step would change ⟨n⟩ by less than this resolution. <!--v:search_outcome-->The search ended at its first iteration, after 11 evaluations: every neighbor of the optimum of chapter 9 raises ⟨n⟩ after 10 ms, by 0.1 to 3.0 standard errors of the difference, so that the trajectories keep the settings of chapter 9, within the resolution of the search (Fig. 10.4b).<!--/v-->

![Cooling at the optimum](images/fig4_optimum.png)

*__Fig. 10.4. Cooling at the optimum.__ (a) ⟨n⟩ against time from 200/30 µK, at the optimum, the mean of <!--v:count-->99993<!--/v--> trajectories with its standard error (band), and its mean over the last 5 ms (dotted). At the optimum of chapter 9, the trajectories (dash-dotted, with band) and the quasi-static description of that chapter (dashed). (b) The change of ⟨n⟩ after 10 ms one step up and one step down in each coordinate of the search, from its last center, with the standard errors of the differences.*

### Cooling beyond 10 ms

The cloud is still cooling after 10 ms: after 20 ms ⟨n⟩ = <!--v:n20-->(1.605 ± 0.029) × 10⁻²<!--/v-->, and its mean over <!--v:late_from-->15<!--/v--> to <!--v:late_to-->20<!--/v--> ms differs from its value after 10 ms by <!--v:late_change-->−9.2 ± 1.8<!--/v--> percent (Fig. 10.4a). The trajectories therefore give no stationary value within 20 ms, and the chapter keeps ⟨n⟩ after 10 ms as its figure of merit. A longer cooling time lowers ⟨n⟩ further. In 20 ms a fraction <!--v:lost_20ms-->0.03<!--/v--> of the atoms of the cloud is lost, <!--v:wall_20ms-->0.01<!--/v--> on the wall of the core.

## Fano profile

<!-- begin fano_text -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*__Fig. 10.5. The Fano profile of the dark state at the optimum, built from its resonances.__ The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)). The amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted). The shaded band is the range of (c) to (e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats). The arrow marks the full width at half maximum of the narrow peak. In (e) the spectrum of the second Λ system is drawn in units of its own S₀.*

The broad resonances (mostly |1′,0⟩ and |2′,0⟩) are the probe transition, shifted by the control. The narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad ones have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = +57.9 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻⁴.

The narrow peak lies +95.8 kHz from the red sideband at +299.2 kHz and is γ/2π = 57.6 kHz wide (full width at half maximum), 0.010 Γ. The red sideband is excited 33 times as strongly as the blue one (e). The narrow peak of the second Λ system, through |2′,+1⟩ and |1′,+1⟩, lies +67.3 kHz from the red sideband and is 38.8 kHz wide. It excites the red sideband 17 times as strongly as the blue one.
<!-- end fano_text -->

The Fano profile is that of an atom at rest on the fiber axis, while [chapter 9](../09_radial_motion/README.md#cooling-along-the-orbits) gives the cooling of an atom at rest at every distance from the axis.

## Trajectories at the optimum

<!-- begin trajectories_text -->
![The trajectories at the optimum](images/fig6_trajectories.png)

*__Fig. 10.6. The trajectories at the optimum.__ (a) ⟨n⟩ against time of 6 single trajectories of the most populated atom of the cloud (gray), and of the cloud, the mean of 99993 trajectories with its standard error (band). (b) The distribution of the number of spontaneous photons that an atom scatters in 10 ms, over the cloud. (c) The mean radial energy gained since the beginning of the cooling by the atoms still trapped, with its standard error (band), and the mean sum of the recoil energies E_R(1 − u²) of the photons they emitted (dashed). Red marks what this chapter adds: a quantum jump of one trajectory.*

A single atom does not relax smoothly: each spontaneous photon moves it between the axial levels, and its ⟨n⟩ jumps and relaxes again in the dark state (a). Most of the time a trajectory is in the axial ground level, and the mean of the cloud comes from the few atoms that a recent photon has heated. The standard deviation of ⟨n⟩ over the trajectories is therefore several times its mean, and the standard error of the cloud falls only as the inverse square root of their number. An atom scatters 23 photons in 10 ms on average, and a fraction 0.08 of the atoms scatters none (b). The mean radial energy of the atoms still trapped changes by (−2.842 ± 0.095) µK in 10 ms (c), −1.4 percent of the radial temperature of 200 µK. It falls by 2.35 µK within the first 0.1 ms, through the work of the axial term of the force on atoms whose start is drawn in the potential V alone and through the atoms that leave at once, and it rises again after 2.5 ms, when the transverse recoil of the photons outweighs that work: the recoil energies E_R(1 − u²) of their photons sum to 2.69 µK on average, and the axial term does −5.33 µK of work in all ([Appendix B](APPENDIX.md)). After 10 ms 98 percent of the atoms are in the axial ground level, and a fraction 2.1 × 10⁻² of the atoms of the cloud has been lost: 6.4 × 10⁻³ on the wall of the core, 2.3 × 10⁻⁴ by a recoil above the bound levels of its site, and 1.4 × 10⁻² on entering a site that binds fewer levels than the atom occupies.
<!-- end trajectories_text -->

The transverse recoil, which adds <!--v:recoil_heating-->2.69<!--/v--> µK of radial energy in 10 ms to atoms at a radial temperature of <!--v:T_radial-->200<!--/v--> µK, changes ⟨n⟩ after 10 ms by <!--v:recoil-->(+8.2 ± 6.7) × 10⁻⁴<!--/v-->, <!--v:recoil_z-->1.2<!--/v--> standard errors from zero ([The quasi-static description tested](#the-quasi-static-description-tested)). The inhomogeneous intensity of the guided mode, which leaves the atoms on the axis and near the edge of the cloud with a higher stationary ⟨n⟩ than those in between ([Fig. 9.6a](../09_radial_motion/README.md#cooling-along-the-orbits)), remains the limit, which a second radio-frequency tone on the acousto-optic modulator may compensate.

The inhomogeneous intensity of the guided mode remains the limit ([Fig. 9.6a](../09_radial_motion/README.md#cooling-along-the-orbits)).

The derivations behind this chapter are in its [appendix](APPENDIX.md), and its numerical checks in its [validation](VALIDATION.md).
