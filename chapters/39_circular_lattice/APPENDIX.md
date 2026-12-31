# Appendix 39. The light shifts and the memory

<!-- begin nav -->
[← 38. Time-dependent cooling light](../38_changing_light/README.md) · [39. Circularly polarized lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [40. Applications of the cooled cloud →](../40_uses/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The model of the memory](#a-the-model-of-the-memory) · [B. The light shift of each sublevel](#b-the-light-shift-of-each-sublevel) · [C. The settings](#c-the-settings) · [References](#references)
<!-- end contents -->

## A. The model of the memory

A weak pulse enters the cloud beside the control beam. When the control goes out, the pulse remains as the coherence of the two sublevels in every atom. The amplitude that the atom j holds is the ratio of the two Rabi frequencies at its place. Both beams have the profile of the guided mode, so that this ratio is the same everywhere.

When the control returns, the atom emits with the product of the two amplitudes at its place, which is the profile p(r_j) of the intensity. The emitted fields add up in the guided mode with their phases. This gives Eq. (39.1). It leaves out the absorption of the light on its way through the cloud, which sets the part returned at once. The decay does not depend on it.

The atoms are four sets of 2000 random draws from the population of [chapter 8](../08_cloud/README.md), thermal at 200 µK across the core. The time with 90 percent returned differs between the sets by <!--v:sets_ms-->2<!--/v--> ms rms. Each moves for up to 200 ms in the force of its axial level, in steps of 1 µs. The shift follows the depth at the atom, with the average over its axial level (`core/storage.py`).

For two beams from opposite ends each photon pair gives the atom the kick Δk = 2k. An atom in the axial level n of a site with the frequency ω_z then keeps the overlap

```math
M_n(t) = e^{-q/2 - i\lambda_0\lambda\sin\theta} L_n(q), \qquad q = \lambda_0^2 + \lambda^2 - 2\lambda_0\lambda\cos\theta, \qquad \theta = \int_0^t \omega_z(r_j(t')) dt', \qquad (\text{A}39.1)
```

with λ = Δk z₀, z₀ the spread of the ground level at the place of the atom, λ₀ its value at the writing and L_n the Laguerre polynomial. The sites change slowly along the orbit, so that the atom keeps its level. The axial frequency changes along the orbit, so that the phases θ of the atoms spread within a few axial periods. The mean of M_n over θ remains.

The spread of the field gives each atom an offset of its own. The mean over normal offsets is taken for each atom, with the slope of the pair along its orbit. This slope rises from 1.01 kHz/G without light to <!--v:slope_axis-->1.89<!--/v--> kHz/G on the axis.

At the field of the longest storage the time means of the depth, p̄_j, and of its square over each orbit determine the storage time. The phases spread least when the largest shift lies at the depth Cov(p̄², p̄)/2 Var(p̄), with p̄² the mean of the square. This depth is <!--v:regressed-->0.62<!--/v-->, and the field follows from it. Without the second order in the depth <!--v:late_flat-->100<!--/v--> percent of the light would come back after 100 ms at the field without a shift on the axis.

The cooling changes these orbits little. Its <!--v:cooled_photons-->34<!--/v--> photons warm the motion across the core by <!--v:cooled_uK-->2.1<!--/v--> µK, and the atoms that it loses had the widest orbits. For the remaining atoms the times are <!--v:t_cooled-->86<!--/v--> and <!--v:t_best_cooled-->151<!--/v--> ms, compared with <!--v:t_still-->87<!--/v--> and <!--v:t_best-->142<!--/v--> ms.

The model holds one atom in each site. The interaction with others shifts the pair by about 0.4 Hz at a density of 10¹² cm⁻³ (D. M. Harber et al., Phys. Rev. A **66**, 053616 (2002)). One partner in the site stands for <!--v:partner_density-->3<!--/v--> × 10¹⁰ cm⁻³ and moves the pair by <!--v:partner_Hz-->0.01<!--/v--> Hz. A collision heats the atoms along the fiber and changes their orbits ([chapter 23](../23_density/README.md)). An atom scatters 1.9 photons of the lattice per second ([chapter 28](../28_lattice_map/README.md)), <!--v:lattice_photons-->0.16<!--/v--> of them within the longest useful time.

## B. The light shift of each sublevel

A level of the electronic angular momentum J in lattice light of the circular part A = S₃/S₀ has the light shift

```math
H = -\frac{U}{\alpha_{5S}}\left[\alpha_0 + A \alpha_\mathrm{v} \frac{J_z}{J} + \alpha_2 \frac{3\left(c J_x^2 + (1 - c) J_y^2\right) - J(J + 1)}{J(2J - 1)}\right], \qquad c = \frac{1 + \sqrt{1 - A^2}}{2}, \qquad (\text{A}39.2)
```

with U the depth of the ground level and z along the fiber. The parameter c describes the ellipse of the light. In linear light the last term couples sublevels of 5P₃/₂ that differ by two units of m. In circular light it is diagonal, and every sublevel keeps its name. Its diagonal elements are the same in both lights, since (J_x² + J_y²)/2 is the part of J_x² that conserves m.

The polarizabilities come from the sums over states of [chapter 22](../22_trapping_wavelength/README.md#the-polarizabilities), taken for each sublevel and for σ⁺ light. At 1064 nm the vector part α_v is −14 atomic units for 5S₁/₂, −325 for 5P₁/₂ and −440 for 5P₃/₂. The scalar parts are 687, −1234 and −1120.

The two hyperfine levels of 5S₁/₂ differ by three effects of the hyperfine interaction (`core/ground_shift.py`). The model sums both D lines over all their sublevels:

```math
\alpha_{ab} = \sum_{J'} \left\langle a \right| \left[ D^\dagger \frac{1}{H_{J'} - E_{ab} - hf} D + \tilde{D}^\dagger \frac{1}{H_{J'} - E_{ab} + hf} \tilde{D} \right] \left| b \right\rangle (1 + 2cE_{ab}), \qquad (\text{A}39.3)
```

with D the dipole operator along the polarization of the light and D̃ along its complex conjugate. H_J′ is the energy of the excited level with its hyperfine structure, and E_ab the mean hyperfine energy of the two ground sublevels.

The ground levels have different detunings from the light, which gives <!--v:effect_near-->670<!--/v--> Hz of the shift of the clock pair. The hyperfine structure of 5P₁/₂ and 5P₃/₂ changes it by <!--v:effect_excited-->−8<!--/v--> Hz. The interaction also mixes other s states into 5S₁/₂ and changes the dipole elements in proportion to the hyperfine energy, by <!--v:effect_elements-->160<!--/v--> Hz. The coefficient c of this part follows from the shift of the clock transition in a static field, −1.240(4) × 10⁻¹⁰ Hz/(V/m)² [1]. The vector part changes with the hyperfine level twice as much relative to itself, because it is the difference of two lines. Without this change the model misses the measured cancellation at 806 nm by a factor of <!--v:miss_806-->7<!--/v-->.

## C. The settings

The searches of Fig. 39.4 start from the settings of [chapter 14](../14_polarization/README.md#optimized-light-at-each-purity) for linear lattice light and from older optima, and in deeper lattices also from those of [chapter 28](../28_lattice_map/README.md). They follow the best start of each of four families along the estimate of [Appendix A of chapter 32](../32_free_tones/APPENDIX.md#a-the-estimate), with the model of Eq. (A39.2) and at a fixed field. The file `results/searches.json` holds the settings, with their names in the problem of each light.

The searches of Fig. 39.5 vary the field too. Each begins with the settings of chapter 14, from those of its two neighbors in the circular part, and from both with the tones moved by 60 kHz. They run once outward from linear light and once back. The estimate leaves out the few atoms that keep a high axial energy near the edge of the core. In linear light the settings of its lowest value leave the clouds of the D1 pair with one laser at <!--v:circle_lin_own-->0.012<!--/v-->. Fig. 39.5c therefore keeps the settings of chapter 14 there, whose clouds reach <!--v:circle_one_lin-->0.0064<!--/v-->. In circular light the depths of the lattice for the two sublevels of the stretched pair differ by 2 percent and their axial frequencies by 1 percent, which the model leaves out.

![The estimate for the stretched pair of the D1 line with one laser against the field, against an error of the field and against the share of a second guided mode](images/figA1_limits.png)

*__Fig. A39.1. The stretched pair of the D₁ line with one laser.__ The estimate of ⟨n⟩ (a) in circular lattice light against the field, with every other setting searched, (b) against an error of the field and (c) against the share of every beam in LP₀₂. The open circles in (c) are moving clouds in circular light. In (b) and (c) the settings are those of the right field and of one guided mode.*

A field of <!--v:field_weak-->15<!--/v--> G suffices for an estimate within half of the lowest one (Fig. A39.1a). A second guided mode changes the depth of the lattice, and with it the vector shift, as well as the intensity of the cooling light along the fiber ([chapter 19](../19_guided_mode/README.md)). In circular light one percent of every beam in LP₀₂ raises ⟨n⟩ of the moving cloud from <!--v:circle_one_plus-->0.0034<!--/v--> to <!--v:modes_cloud-->0.010<!--/v--> (Fig. A39.1c). The estimate overstates this rise, from <!--v:modes_plus_0-->0.0020<!--/v--> to <!--v:modes_plus-->0.017<!--/v-->. The cooling light causes the larger part of it. With this share in its two beams alone the estimate is <!--v:modes_cooling-->0.0072<!--/v-->, and with this share in the lattice alone <!--v:modes_lattice-->0.0042<!--/v-->. In linear light the estimate rises from <!--v:modes_lin_0-->0.0049<!--/v--> to <!--v:modes_lin-->0.030<!--/v-->.

## References

1. M. S. Safronova, D. Jiang, and U. I. Safronova, Phys. Rev. A **82**, 022510 (2010).
