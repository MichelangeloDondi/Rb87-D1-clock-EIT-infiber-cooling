# 8. Frozen three-dimensional cloud: cooling across the core

<!-- begin nav -->
[← 7. F′ = 1 interference](../../07_f1_interference/README.md) · [8. Frozen three-dimensional cloud](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [9. Radial motion →](../../09_radial_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Cooling across the core](#cooling-across-the-core)
<!-- end contents -->

## Cooling across the core

<!-- begin sites_text -->
![Cooling across the fiber core](../images/fig6_sites.png)

*__Fig. 8.6. Cooling across the fiber core.__ (a) ⟨n⟩ after 10 ms from 200/30 µK for an atom frozen at the distance r from the axis, at the optimum and at the optimum of chapter 7. (b) The offset ε(r) = δ₊ − ω_z − δ_eff of the narrow resonance from the local red sideband, from Eq. (0.10) at the local detuning, Rabi frequency, axial frequency and two-photon detuning between the light-shifted clock states (`local_resonance` in [`core/cloud.py`](../../core/cloud.py)). The band is ±γ₊/2 at the optimum. (c) The radial distribution of the atoms of the cloud for the initial temperatures of 100/15, 200/30 and 400/60 µK, Eq. (2) of [`core/cloud.py`](../../core/cloud.py). The dotted lines mark the cut of the cloud, where the local depth falls to a tenth of its value on the axis. Red marks what this chapter adds: r₊ and the cut of the cloud.*

The laser frequencies and powers are set on the axis. Off the axis the light shift of the narrow resonance, δ₊ ≃ Ω²p(r)/4Δ(r) by Eq. (0.10), falls faster than the local red sideband at ω_z √p(r): the intensity p(r) enters it linearly, and the control detuning Δ(r) grows as the Stark shift of the lattice light on the D1 line falls, from 32.4 MHz on the axis to 60.5 MHz at the cut. The narrow resonance therefore moves down across the red sideband as r grows (b). At the optimum the closed form places it ε/2π = 235 kHz above the red sideband on the axis (the coordinate ε of the search, while the Fano profile of Fig. 8.5 gives the peak of the full model), more than the half-width of the narrow resonance, 48 kHz, and it reaches the red sideband at r = 10.4 µm, where p(r) = 0.61. Near this radius an atom cools best, to ⟨n⟩ = 2.6 × 10⁻² after 10 ms at r = 10.9 µm, against 1.42 × 10⁻¹ on the axis (a). Half of the atoms of the cloud lie within 9.2 µm of the axis (c), so that the optimum gives up the cooling on the axis, where few atoms are, for the cooling where most of them are. With the 795 nm intensity of the axis at every radius, the resonance stays above the red sideband inside the cut, by at least 145 kHz, and the atom at r = 10.9 µm reaches ⟨n⟩ = 1.70 × 10⁻¹ after 10 ms instead (a, b): it is the fall of the intensity of the cooling light that brings the resonance onto the red sideband away from the axis. At the optimum of chapter 7, found for an atom on the axis, the narrow resonance lies 17 kHz below the red sideband on the axis and farther below it at every other radius: an atom on the axis cools to 5.17 × 10⁻³, 27 times lower than at the optimum of this chapter, but every atom beyond r = 7.6 µm cools less, and the cloud reaches 1.1 after 10 ms, against 1.0 × 10⁻¹ at the optimum of this chapter. The population leaves out a fraction 0.48 of the thermal distribution of the initial temperature of 200/30 µK in the core, the atoms above the depth of the trap and the bound atoms whose orbits reach beyond the cut at 20.0 µm (0.14 for 100/15 µK and 0.70 for 400/60 µK). Averaged over the cloud, ⟨n⟩ after 10 ms is 1.0 × 10⁻¹, 0.73 times its value on the axis.
<!-- end sites_text -->

Freezing the atoms across the core exposes how strongly the cooling depends on the local intensity. The optimum puts the narrow resonance of an atom on the axis <!--v:eps-->235<!--/v--> kHz above its red sideband, so that the fall of the cooling intensity across the core brings it onto the red sideband of the atoms away from the axis, where most of the cloud lies. An atom on the axis then reaches ⟨n⟩ = <!--v:n_axis-->1.42 × 10⁻¹<!--/v--> after 10 ms, against <!--v:n10_prev-->5.2 × 10⁻³<!--/v--> at the optimum of chapter 7.
