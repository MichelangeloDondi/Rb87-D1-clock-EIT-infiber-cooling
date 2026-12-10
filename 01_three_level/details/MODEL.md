# 1. Three-level model: model and parameters

<!-- begin nav -->
[← 0. EIT cooling theory](../../00_theory/README.md) · [1. Three-level model](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [2. Lattice-site motion →](../../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Model](#model) · [Level scheme](#level-scheme) · [Parameters](#parameters)
<!-- end contents -->

## Model

The clock states |g₁⟩ = |F = 1, m_F = −1⟩ and |g₂⟩ = |F = 2, m_F = +1⟩ of 5S₁/₂, together with |e⟩ = |F′ = 2, m_F′ = 0⟩ of 5P₁/₂, form the Λ system of Fig. 1.1. The control drives |g₂⟩ → |e⟩ with σ⁻ polarization and propagates along +z. The probe drives |g₁⟩ → |e⟩ with σ⁺ polarization and propagates along −z. The model is that of [chapter 0](../../00_theory/details/MOTION.md#07-the-trapped-atom-and-its-motional-sidebands), Eqs. (0.17) and (0.18), with four specifications for this atom and this lattice ([Appendix](APPENDIX.md)):

* The levels carry no Zeeman or Stark shifts, which enter in chapter 5. The lattice enters here only through the axial oscillator.
* The state |e⟩ decays into |g₁⟩ and |g₂⟩ in the ratio b₁ : b₂ = 1 : 3 of the squared dipole matrix elements of the two legs, and the emitted photon follows the σ dipole pattern about the fiber axis, 𝒩(u) = 3(1 + u²)/8 (Appendix A).
* The axial motion is the harmonic oscillator of frequency ω_z, set by the curvature at the bottom of the site. It retains the N = <!--v:N_kept-->37<!--/v--> levels below the lattice depth, and a recoil into higher levels counts as loss. The recoil operator is not expanded in η (Appendix C). In the site itself the level spacing decreases by about one lattice-photon recoil energy, E_r/h = <!--v:recoil-->2.03<!--/v--> kHz, per quantum, which chapter 2 includes.
* Every atom is initially in |g₁⟩ = |F = 1, m_F = −1⟩, the state of a complete optical pumping, which the model assumes, with a thermal distribution over the axial levels at the axial temperature (Table 1.2).

## Level scheme

![The three levels of the model at the optimum](../images/fig1_scheme.png)

*__Fig. 1.1. The three levels of the model at the optimum.__ The optimum of [Table 1.3](OPTIMUM.md#optimum) on a common frequency axis. (a) The control (a2) is detuned by Δ/2π = <!--v:Delta-->244.1<!--/v--> MHz above the excited sublevel at which the two excitation paths interfere (vermilion), and the probe (b2) by D/2π = Δ/2π + δ/2π. The shaded ground sublevels form the dark state. Each tone has its own color, the same in every chapter, and the breaks of the frequency axis are visual cuts labeled with the intervals they remove. The table lists for each transition its dipole factor, its Rabi frequency, its detuning with its Stark and Zeeman shifts, both zero in this chapter, and its saturation parameter s. Arrow widths are proportional to the Rabi frequencies, so the probe arrow is <!--v:probe_width-->1.4<!--/v--> percent as wide as the control arrow. (b to d) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. Without field and trap light in this chapter, the sublevels lie on these levels, and the enlargement shows the virtual levels of the tones with the arrows that reach them, drawn with the slope they have in (a) and therefore steeper by the enlargement. The distances of the virtual levels from the sublevels are the detunings of the table, and a label at the edge of a panel names a virtual level that lies beyond the panel. <!--v:annotations-->Red marks what this chapter adds: the axial levels n of each clock state.<!--/v-->*

## Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| trap wavelength | 1064 nm | the lattice depth, the axial frequency and the Lamb–Dicke parameter |
| trap beams | two counter-propagating beams of 500 mW each, with the same linear polarization | a standing wave with an antinode intensity of four times the peak intensity of one beam |
| trap mode | LP01, 1/e² intensity radius 19 µm | the intensity on the fiber axis |
| lattice depth U/h on the axis | 11.19 MHz (536.9 µK) | derived |
| axial trap frequency ω_z/2π | 301.24 kHz | derived from the curvature of the site at its bottom |
| Lamb–Dicke parameter η of one 795 nm photon | 0.110 | derived |
| axial motion | harmonic oscillator of frequency ω_z, the curvature of the site | 37 levels below the depth kept, and a recoil above them is loss |
| magnetic field | none | no Zeeman shifts. The polarizations are labeled about the fiber axis z. The field enters in chapter 5 |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩, probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system, whose detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| initial internal state and initial temperature, radial/axial | all atoms in \|1,−1⟩, every other sublevel empty. Default 200/30 µK (⟨n⟩ = 1.615), colder 100/15 µK (⟨n⟩ = 0.617), hotter 400/60 µK (⟨n⟩ = 3.670) | the internal state is that of a complete optical pumping, which the model assumes. The axial temperature sets the thermal distribution over the harmonic levels, and the radial temperature acts from chapter 8 |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| position of the atoms | on the fiber axis, at the bottom of a lattice site | all atoms share the same dynamics |
<!-- end parameters -->

*Table 1.2. The parameters of the apparatus and of the study.*
