# 25. Lattice in the LP₀₂ mode

<!-- begin nav -->
[← 24. Tolerances and tuning](../24_tolerances/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [26. Optically thick cloud →](../26_optical_depth/README.md)
<!-- end nav -->

The other chapters guide the lattice and the cooling light in the fundamental mode LP₀₁ with one radius. This chapter puts the whole lattice into LP₀₂, whose bright lobe around the axis is narrower and deeper. It also gives the width of the mode of the cooling light, since its wavelength differs from that of the lattice.

With every setting of its light optimized in both modes the clock pair of the D2 line cools to ⟨n⟩ = <!--v:later_lobe-->0.014<!--/v--> in the lobe with <!--v:power_depth-->0.21<!--/v--> W per lattice beam, against <!--v:later_study-->0.017<!--/v--> in LP₀₁ with 0.5 W. The stretched pair of the D1 line reaches <!--v:depth_d1_stretched-->0.0028<!--/v--> in the lobe, against <!--v:alike_d1_stretched-->0.0064<!--/v--> in LP₀₁. This requires other settings of the cooling light, sites with at most one atom and light that is almost pure LP₀₂. A phase step in the beam alone does not produce this light. The mode of the cooling light has the radius of the lattice mode within <!--v:spread_most-->1.6<!--/v--> percent.

## The modes of the core

![The intensity of the lattice in the two modes and of the cooling light across the core, and the change of the mode radius from 1064 nm to 780 and 795 nm against the thickness of the glass wall](images/fig1_modes.png)

*__Fig. 25.1. The modes of the core.__ (a) The intensity of the lattice in LP₀₁ and in LP₀₂ at the same power, and that of the cooling light in LP₀₁. (b) The radius of LP₀₁ at 780 and 795 nm relative to that at 1064 nm, from Eq. (25.1). The thick parts have both wavelengths in the middle half of their transmission bands.*

At the same power LP₀₂ is <!--v:brighter-->2.3<!--/v--> times as bright on the axis as LP₀₁. Its lobe reaches to <!--v:node-->11.4<!--/v--> µm, and a ring of <!--v:ring_depth-->0.16<!--/v--> times its depth lies outside. Atoms at 200 µK stay within <!--v:sigma_depth-->3.4<!--/v--> µm rms of the axis in a lobe as deep as the lattice of the study, compared with <!--v:sigma_01-->7.7<!--/v--> µm. The cooling light in LP₀₁ varies little there (Fig. 25.1a).

The wall of the core sets the radius of a mode. Light in the core meets the thin glass wall at grazing incidence, and the wall reflects it as a film. The field J₀(u₀₁r/a) of LP₀₁ then vanishes at

```math
a = R - \frac{\lambda}{2\pi} \frac{n_\mathrm{g}^2 + 1}{2 (n_\mathrm{g}^2 - 1)^{1/2}} \cot\varphi, \qquad \varphi = \frac{2\pi t}{\lambda} (n_\mathrm{g}^2 - 1)^{1/2}, \qquad (25.1)
```

with R the radius of the core, t the thickness of the wall and n_g the index of the glass [1]. The core guides well where φ is far from a multiple of π. In the middle half of the transmission bands the radii at 780 and 795 nm differ from that at 1064 nm by <!--v:spread_lo-->−1.4<!--/v--> to <!--v:spread_hi-->+1.6<!--/v--> percent (Fig. 25.1b). A lattice of 19 µm therefore corresponds to cooling light of <!--v:radius_lo-->18.7<!--/v--> to <!--v:radius_hi-->19.3<!--/v--> µm.

## The radius of the cooling light

![The mean axial occupation of the clock pairs of both lines against the radius of the mode of the cooling light](images/fig2_light.png)

*__Fig. 25.2. Cooling light in a wider or narrower mode__ over the LP₀₁ lattice of 19 µm, with the same intensity on the axis. The band is the range of Eq. (25.1).*

Between 18 and 21 µm ⟨n⟩ of the design of [chapter 13](../13_second_drive/README.md) changes by at most <!--v:light_most_d2_tone-->16<!--/v--> percent (Fig. 25.2). On the D1 line it falls from <!--v:light_18_d1-->0.024<!--/v--> to <!--v:light_21_d1-->0.015<!--/v-->. Within the range of Eq. (25.1) both changes are small, so that the other chapters take one radius for all the light.

## The settings in the lobe

![The offset of the narrow resonance from the red sideband against the depth of the site, and the mean axial occupation of atoms at rest across the lobe](images/fig3_rest.png)

*__Fig. 25.3. The clock pair of the D2 line in the lobe,__ as deep on the axis as the LP₀₁ lattice. (a) The offset of the narrow resonance from the red sideband against the depth of the site. (b) ⟨n⟩ after 10 ms of atoms at rest, with the settings of the design (open) and those searched (full).*

With the settings of the design the cloud in the lobe stays at ⟨n⟩ = <!--v:old_d2_tone-->0.094<!--/v-->. The light shift of the control no longer falls with the intensity, while the axial frequency falls with the depth. The narrow resonance then lies above the red sideband, by up to <!--v:offset_old-->85<!--/v--> kHz at the edge of the lobe (Fig. 25.3a). Atoms at rest there keep a high ⟨n⟩ (Fig. 25.3b).

Off the axis the lattice shifts the line less, so that the detuning grows and the light shift falls by a fixed fraction. A larger light shift falls further and follows the axial frequency. The search therefore raises the light shift on the axis from <!--v:shift_old-->330<!--/v--> to <!--v:shift_new-->423<!--/v--> kHz and the two-photon detuning from <!--v:delta_old-->+4<!--/v--> to <!--v:delta_new-->+127<!--/v--> kHz. The narrow resonance then stays within <!--v:offset_new-->33<!--/v--> kHz of the red sideband. At the small two-photon detuning no light shift cools the axis and the edge together. Atoms at rest reach <!--v:scan_small-->0.23<!--/v--> at best there, against <!--v:scan_large-->0.049<!--/v--> at the large one.

## The clouds in the lobe

![The mean axial occupation and the atoms lost of the clock pair and of the stretched pair of both lines in the two modes of the lattice](images/fig4_clouds.png)

*__Fig. 25.4. Four clouds in the two modes of the lattice.__ (a) ⟨n⟩ between 7 and 10 ms and (b) the atoms lost in 10 ms. The rows keep the settings of the study in LP₀₁ and have settings optimized for each power in LP₀₂. The second row has every setting optimized in both modes. With 0.21 W the lobe is as deep on the axis as the LP₀₁ lattice. The stretched pair of the D2 line is followed at this power alone.*

In the shallower lobe the design of chapter 13 reaches ⟨n⟩ = <!--v:depth_d2_tone-->0.022<!--/v--> and the clock pair of the D1 line <!--v:depth_d1-->0.010<!--/v-->, against <!--v:pure_d2_tone-->0.026<!--/v--> and <!--v:pure_d1-->0.018<!--/v--> with the settings of the study in LP₀₁. With every setting optimized in both modes the clock pair of the D2 line reaches <!--v:later_lobe-->0.014<!--/v--> in the lobe and <!--v:later_study-->0.017<!--/v--> in LP₀₁. ⟨n⟩ of the stretched pair falls most on the D1 line, from <!--v:pure_d1_stretched-->0.010<!--/v--> to <!--v:depth_d1_stretched-->0.0028<!--/v-->, and from <!--v:alike_d1_stretched-->0.0064<!--/v--> with the best settings in LP₀₁. On the D2 line it stays the same as in LP₀₁, <!--v:depth_d2_stretched-->0.012<!--/v--> against <!--v:pure_d2_stretched-->0.013<!--/v-->, with less than half of the lattice power.

The full power makes the lobe <!--v:brighter-->2.3<!--/v--> times deeper. The clock pair of the D1 line then reaches <!--v:power_d1-->0.0076<!--/v-->. On the D2 line it raises ⟨n⟩ of the clock pair to <!--v:power_d2_tone-->0.063<!--/v-->, since the tensor light shift mixes the excited sublevels ([chapter 16](../16_light_powers/README.md)). In the model of the search, which leaves this mixing out, the same settings give <!--v:block_power_d2_tone-->0.027<!--/v-->. In LP₀₁ a stronger field removes this rise ([chapter 28](../28_lattice_map/README.md#the-tensor-light-shift)).

These values hold for sites with one atom. The atoms of a site share a smaller area in the lobe and collide <!--v:collide-->5<!--/v--> times more often than in LP₀₁. With the <!--v:partners-->1.4<!--/v--> partners of a cloud of 10⁴ atoms the design of chapter 13 reaches <!--v:shared_low-->0.066<!--/v--> in the lobe, against <!--v:shared_01-->0.041<!--/v--> in LP₀₁ ([chapter 23](../23_density/README.md)). LP₀₂ therefore suits long clouds with less than one atom per site.

The ring holds atoms as well. In thermal equilibrium at 200 µK it binds <!--v:ring_depth_200-->0.56<!--/v--> atoms for each one in the lobe of the shallower lattice and <!--v:ring_power_200-->0.10<!--/v--> in the deeper one. At 100 µK, the temperature expected after the transport ([chapter 20](../20_transport/README.md)), these numbers fall to <!--v:ring_depth_100-->0.16<!--/v--> and <!--v:ring_power_100-->0.001<!--/v-->. The cooling light in the ring has the wrong intensity for its sites, and an atom at rest there keeps ⟨n⟩ = <!--v:ring_n-->2.4<!--/v-->. A Raman pulse would count these atoms with the others.

## The purity of the mode

![The power that a Gaussian beam sends into the two modes with and without a phase step, and the clouds against the power in the fundamental and in the third mode](images/fig5_launch.png)

*__Fig. 25.5. Light in LP₀₂ and beside it.__ (a) The power of a centered Gaussian beam in the two modes, without a phase step and with the step that leaves no power in LP₀₁. (b) ⟨n⟩ of four clouds in the shallower lobe against the power in LP₀₁, and of the design of chapter 13 against the power in LP₀₃. The points at 0 hold pure LP₀₂.*

A phase plate that delays the light beyond <!--v:step-->11<!--/v--> µm by half a wave turns a Gaussian beam into LP₀₂. It sends <!--v:launch-->74<!--/v--> percent of the power there and none into LP₀₁ (Fig. 25.5a). Another <!--v:plate_others-->13<!--/v--> percent enters LP₀₃ and the modes above it. Each of them beats with LP₀₂ along the fiber, and the depth on the axis varies between <!--v:plate_lo-->0.2<!--/v--> and <!--v:plate_hi-->3.7<!--/v--> times that of pure LP₀₂. The design of chapter 13 stays at ⟨n⟩ = <!--v:plate_n-->0.79<!--/v--> in this lattice.

Pure LP₀₂ needs a beam shaped in both amplitude and phase. One mask that does this keeps at most <!--v:carved-->38<!--/v--> percent of the power. Holograms on a spatial light modulator have launched single modes up to LP₃₁ into a kagome hollow-core fiber at 1064 nm [2]. Several phase plates in a row have made LP₀₂ in free space with at most 0.09 percent in any other of the six lowest modes [3]. An error of 5 percent in a phase step puts <!--v:wrong_step-->0.8<!--/v--> percent beside LP₀₂ into LP₀₁.

Figure 25.5(b) gives the light beside LP₀₂ that the clouds tolerate. Light in LP₀₁ beats with LP₀₂ as in [chapter 19](../19_guided_mode/README.md). Three percent there raise ⟨n⟩ of the design of chapter 13 from <!--v:depth_d2_tone-->0.022<!--/v--> to <!--v:mixed_3_d2_tone-->0.023<!--/v-->. LP₀₃ is <!--v:third_brighter-->1.6<!--/v--> times as bright on the axis as LP₀₂ at the same power, and three percent there give <!--v:higher_3-->0.027<!--/v-->. One percent in either mode raises ⟨n⟩ of these clouds by at most <!--v:one_most-->10<!--/v--> percent.

The mode has two further disadvantages. In a hypocycloid kagome fiber with a 19-cell core LP₀₂ had about 2.6 times the loss of LP₀₁ [4]. The light of LP₀₂ also spreads faster above the tip of the fiber. At the molasses, <!--v:molasses-->7<!--/v--> mm above it, this lattice is <!--v:above-->5<!--/v--> times shallower on the axis than one in LP₀₁. The atoms would have to be captured closer to the tip.

The [appendix](APPENDIX.md) holds the settings. The [validation](VALIDATION.md) tests Eq. (25.1) against the exact mode of a glass tube.

## References

1. M. Zeisberger and M. A. Schmidt, Sci. Rep. **7**, 11761 (2017).
2. T. G. Euser, G. Whyte, M. Scharrer, J. S. Y. Chen, A. Abdolvand, J. Nold, C. F. Kaminski, and P. St.J. Russell, Opt. Express **16**, 17972 (2008).
3. G. Labroille, B. Denolle, P. Jian, P. Genevaux, N. Treps, and J.-F. Morizur, Opt. Express **22**, 15599 (2014).
4. T. D. Bradley, N. V. Wheeler, G. T. Jasion, D. Gray, J. Hayes, M. A. Gouveia, S. R. Sandoghchi, Y. Chen, F. Poletti, D. Richardson, and M. Petrovich, Opt. Express **24**, 15798 (2016).
