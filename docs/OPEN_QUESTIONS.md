# Open questions

[← README](../README.md) · [Start here](../START_HERE.md) · [Limitations](LIMITATIONS.md) · [Index](INDEX.md)

Each question below gives the known results, the missing part and the first step. Fig. 1 places them along the path of the atoms.

![The eleven open questions along the path of the atoms, colored by the first requirement of each](../images/questions.png)

*__Fig. 1. The open questions__ along the path of the atoms, from the core of the fiber to the use of the cooled cloud. The color gives the first requirement of each one.*

## In the apparatus

![The mean axial occupation of the configurations on the D2 line with one condition of the apparatus changed at a time, with the light optimized for each condition](../images/conditions.png)

*__Fig. 2. Effect of the unknown conditions.__ ⟨n⟩ of the moving cloud from 200/30 µK (radial/axial) on the D2 line with one condition of the apparatus changed at a time. Every setting of the light is optimized for each condition. The clouds of ⁸⁵Rb hold 2.6 times the atoms, as they come from the same vapor.*

### 1. The atoms in the core

The transport should bring the atoms into the core at about <!--v:tr_r-->100<!--/v-->/<!--v:tr_z-->17<!--/v--> µK, with <!--v:tr_followed-->98<!--/v--> percent of them on bound orbits ([chapter 20](../chapters/20_transport/README.md)). Their temperature and number there are not measured. A start at 400/60 µK leaves <!--v:hot_ground-->27<!--/v--> percent of the atoms trapped in the axial ground level, compared with <!--v:hot_ground0-->49<!--/v--> percent from 200/30 µK. The absorption of a weak probe gives the number. The lattice shifts the line by the local depth, so that its shape should give their radial extent.

### 2. The returned light and its purity

When the returned light falls from a half to a quarter of the forward light, ⟨n⟩ of the clock pair with one EOM rises from <!--v:fair_ideal_cn-->0.016<!--/v--> to <!--v:fair_R25_cn-->0.019<!--/v-->. At an extinction ratio of 10 dB it reaches <!--v:fair_dB10_cn-->0.053<!--/v-->, and <!--v:fair_dB10_ch-->0.028<!--/v--> in [a field of 25 G](../chapters/14_polarization/README.md#impure-light-in-a-stronger-field). The atoms can measure the purity of each beam inside the fiber. This begins with the pumping into |2,+2⟩ of [the calibrations](MEASUREMENT.md#polarization-purity).

Elliptical light can also cool. The control and the probe with one opposite circular component each couple |1,0⟩ and |2,0⟩ with the strength

```math
|\Omega_2|^2 \propto \varepsilon \sin^2(\alpha_p - \alpha_c),
```

where ε is the share of the opposite component and α_p − α_c the angle between the polarization ellipses of the two beams. Near its red sideband this coupling cools the atoms that left the dark state for |1,0⟩. At 10 dB crossed ellipses lower ⟨n⟩ by a quarter in unchanged light ([chapter 14](../chapters/14_polarization/README.md#impure-light-in-a-stronger-field)). Open is the light that uses this cooling best. The [estimate](../chapters/32_free_tones/APPENDIX.md#a-the-estimate) lies far too low where it takes over the work of the pump, so that a search has to compare clouds.

### 3. The second guided mode

In optimized light one percent in the LP₀₂ mode raises ⟨n⟩ of this pair to <!--v:fair_lp1_cn-->0.025<!--/v--> for the best launch. In unchanged light it lies, by the launch at the two ends of the fiber, between <!--v:launch_sums_cn_low-->0.023<!--/v--> and <!--v:launch_sums_cn_high-->0.088<!--/v-->. The photographs of the guided light need about this share. The outer edge of the blue sideband measures the share at the atoms ([chapter 19](../chapters/19_guided_mode/README.md#tests-of-the-second-mode)). An iris in front of each launch lens should lower it to <!--v:launch_iris_mean-->0.019<!--/v--> on average ([chapter 47](../chapters/47_launch/README.md)). The median over 32 likely sets of conditions then falls from <!--v:fair_median_cn-->0.062<!--/v--> to <!--v:launch_sets_iris-->0.051<!--/v-->. Two radii of the iris show whether the modes of the fiber follow the model.

## In the model

### 4. Light exchanged between the atoms

The atoms of a site collide in the model, and the cloud absorbs the probe along its length (chapters [23](../chapters/23_density/README.md) and [26](../chapters/26_optical_depth/README.md)). A photon that one atom scatters and another absorbs is left out, as are the collisions that the cooling light assists. A photon on resonance is absorbed again on its way out of the cloud with a probability of about

```math
p \simeq \frac{N\sigma_0}{(2\pi)^{3/2}\ell_r\ell_z}, \qquad \sigma_0 = \frac{3\lambda^2}{2\pi}, \qquad (1)
```

for N atoms in a cloud of rms radius ℓ_r and length ℓ_z. At 200 µK across the core and a length of 1.1 mm this is 3 percent for 10⁴ atoms and a quarter for 10⁵. The detuning of the scattered light lowers it. The next step weighs this and adds the photon to the random events of [`core/collisions.py`](../core/collisions.py).

### 5. The probe and the control swapped

The strong control drives |2,+1⟩ and the dark state is mostly |1,−1⟩. Swapped, the strong field drives |1,−1⟩ → |2′,0⟩. The dipole factor of this transition is 1/12, compared with 1/4. It needs three times the power for the same Rabi frequency, and the dark state lies mostly in |2,+1⟩, which other tones empty. Free tones allow both assignments. A search from the swapped one with the problem of [`core/free.py`](../core/free.py) determines which of them reaches the lower ⟨n⟩, as those of [chapter 32](../chapters/32_free_tones/README.md) do for each pair.

### 6. Joint variation of all parameters

The study moves one parameter at a time, or draws several from their likely ranges ([chapter 24](../chapters/24_tolerances/README.md)). The empirical formula of this chapter gives the shares of four properties of the apparatus in the spread of ⟨n⟩. An analysis of the variance over all the parameters gives the share of each of them and of each pair. It starts from the function `draws` and the stage `optimized` of [`run.py`](../chapters/24_tolerances/run.py) in chapter 24, with more draws.

## In the light and the fiber

### 7. Cooling beams with a flat profile

The light shift that places the narrow resonance falls away from the axis. With p_c(r) the profile of the control and p(r) that of the lattice the resonance lies at

```math
\frac{\delta_+(r)}{\omega_z(r)} \simeq \frac{\Omega_c^2}{4\omega_z}\frac{p_c(r)}{p(r)^{1/2}\left\{\Delta + \omega_S\left[1 - p(r)\right]\right\}}, \qquad (2)
```

with ω_S the shift of the line on the axis. Perfectly even light closes most of the gap to one atom on the axis on the D1 line, and little of it on the D2 line ([Appendix 34D](../chapters/34_cooling_channels/APPENDIX.md#d-cooling-light-wider-than-the-lattice)). Open are the profiles that a fiber can carry over its length and the tolerance to two launches of different sizes. The photographs of [the guided mode](APPARATUS.md#transverse-intensity-profile) give a first profile.

### 8. Another core or a flat lattice

At a fixed power P of each lattice beam the trap follows the 1/e² radius w of the mode:

```math
U \propto \frac{P}{w^2}, \qquad \omega_z \propto \frac{P^{1/2}}{w}, \qquad \omega_r \propto \frac{P^{1/2}}{w^2}, \qquad \eta \propto \frac{w^{1/2}}{P^{1/4}}. \qquad (3)
```

A mode of 10 µm binds the atoms more tightly and captures fewer of them from the molasses ([the fiber](IMPLEMENTATIONS.md#the-fiber)). A flat lattice holds every atom at the same depth, in a shallower trap. Neither has been followed through the cooling. The first step for a smaller core is one command, `simulate.py --mode-radius 10 --optimize`. For a flat lattice `profile` in [`core/trap.py`](../core/trap.py) takes the new shape.

## Beyond the axial motion

### 9. The motion across the core

The cooling light acts along the fiber alone, and the atoms keep their radial temperature. It limits a memory in linear light and an interferometer. Our group studies cooling across the core with the control beam in the LP₁₁ and LP₂₁ modes. In the model [`core/modes.py`](../core/modes.py) holds light in two guided modes, and [`core/eit_3d.py`](../core/eit_3d.py) an atom whose whole motion is a wave function.

### 10. Another atom and another wavelength

![The hyperfine intervals and the ground sublevels of the two rubidium isotopes and of cesium](../images/isotopes.png)

*__Fig. 3. The two rubidium isotopes and cesium.__ (a) The hyperfine interval of the ground level. (b) That of the excited level of the D1 line. (c) The number of ground sublevels.*

⁸⁵Rb gives 2.6 times more atoms from the same vapor and reaches the same ⟨n⟩ as ⁸⁷Rb on the D1 line and a higher one on the D2 line ([chapter 33](../chapters/33_aom_light/README.md#both-isotopes-from-the-same-vapor)). Cesium in the lattice of the study reaches a lower ⟨n⟩ than ⁸⁷Rb in pure light, <!--v:cesium_d1s-->0.0029<!--/v--> on the D1 line ([chapter 46](../chapters/46_cesium/README.md)). Open are its cooling with one laser and an EOM at 9.2 GHz, and the number of atoms that a molasses brings into the core. A lattice near 935 nm shifts both levels of the D2 line of cesium alike. The tensor part of the shift still spreads the sublevels of F′ = 5 over 16 percent of the depth. `ISOTOPE` in [`config.py`](../config.py) selects the atom, and its data are in [`core/constants.py`](../core/constants.py).

### 11. The release of the cooled atoms

An atom released at once from the axial ground level keeps a spread of several photon momenta. A slow release brings the cloud to <!--v:use_T_low-->75<!--/v--> nK along the fiber ([chapter 40](../chapters/40_uses/README.md)). After a free expansion for a time t, a short harmonic kick of frequency ω_k and duration τ can remove the correlation of position and velocity:

```math
\omega_k^2\tau = \frac{1}{t} \quad \Rightarrow \quad v_\mathrm{f} = -\frac{z_\mathrm{i}}{t}. \qquad (4)
```

The final spread is then the length of the cloud over t. Open are the potential of the kick inside the fiber and the time that gravity and the guide allow.
