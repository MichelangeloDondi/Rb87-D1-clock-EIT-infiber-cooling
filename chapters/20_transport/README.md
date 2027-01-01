# 20. Loading and transport

<!-- begin nav -->
[← 19. Light in two guided modes](../19_guided_mode/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [21. The anti-trapped excited state →](../21_anti_trapping/README.md)
<!-- end nav -->

The earlier chapters start from a thermal cloud in the core at an assumed temperature. This chapter follows the atoms from the molasses into the fiber as classical trajectories. It computes how many atoms the lattice captures and carries past the tip, and at which temperatures they arrive. The clouds then cool from these atoms.

The atoms arrive at about <!--v:T_r-->100<!--/v--> µK across the fiber and <!--v:T_z-->17<!--/v--> µK along it, colder than the 200/30 µK of the other chapters. The lattice captures <!--v:captured-->2.2<!--/v--> per thousand of the molasses and carries <!--v:carried_100-->99<!--/v--> percent of these atoms into the core. From them the design of [chapter 13](../13_second_drive/README.md) reaches ⟨n⟩ = <!--v:n_d2_tone-->0.027<!--/v--> and the stretched pair on the D2 line <!--v:n_d2_stretched-->0.0097<!--/v-->.

A stray reflection of one lattice beam can heat the atoms on the way. If it returns 10⁻⁴ of the power, a lattice at 5.3 cm/s brings <!--v:weak_slow_carried-->54<!--/v--> percent of the captured atoms into the core. A lattice at 0.7 m/s that stops within 0.2 ms brings <!--v:weak_fast_carried-->98<!--/v--> percent, with the mean axial occupation <!--v:weak_fast_n-->1.0<!--/v-->.

## The moving lattice

![The paths of atoms from the molasses into the core, and their temperatures in the core against the height at which they start](images/fig1_paths.png)

*__Fig. 20.1. From the molasses into the core.__ (a) The distance of single atoms from the axis against their height above the tip, for the design. The red area is the 1/e² radius of the lattice beams and the gray one the glass of the fiber. (b) The radial and the axial temperature in the core of the atoms that start at the same height. The dashed lines are those of an adiabatic compression that keeps every atom ([apparatus](../../docs/APPARATUS.md#optical-lattice-and-atom-loading)).*

Above the tip the two lattice beams are Gaussian beams with their waist at the tip. An atom at the distance r from the axis and the height z has the potential energy

```math
U(r,z,t) = -D(r,z)\cos^2\left[kz + \frac{kr^2}{2R(z)} - \arctan\frac{z}{z_\mathrm{R}} - ks(t)\right], \qquad (20.1)
```

with D the depth of the site, z_R the Rayleigh length and R(z) the radius of the wavefronts. The difference of the two laser frequencies moves the lattice by s(t). Inside the fiber the lattice is the guided mode, and the wall of the core takes the atoms that reach it.

The molasses is <!--v:height-->7<!--/v--> mm above the tip, at <!--v:T_mol-->4<!--/v--> µK and with an rms width of <!--v:sigma-->1.2<!--/v--> mm. The lattice holds the atoms of negative energy that the molasses has within its beams, and the molasses cools them there. The lattice then accelerates downward at <!--v:acceleration-->100<!--/v--> m/s² and brakes with the same value. Every atom ends in the fiber after <!--v:time-->20<!--/v--> ms.

A lattice of two perfect beams may move at any speed. Between 0.05 and 1 m/s neither the temperatures nor the number of atoms change. The shallow sites at the molasses limit the acceleration. At 1000 m/s² the lattice carries <!--v:carried_1000-->83<!--/v--> percent of the captured atoms, and at 10⁴ m/s² <!--v:carried_1e4-->1<!--/v--> percent.

## The temperatures in the core

![The temperatures in the core and the number of atoms against the height and the temperature of the molasses and the power of the lattice](images/fig2_conditions.png)

*__Fig. 20.2. Temperatures and number of atoms in the core.__ (a to c) The temperatures in the core when the molasses cools the atoms in every direction or along the lattice alone. (d to f) The atoms that reach the core per million atoms in the molasses. The gray lines mark the design.*

Atoms that start low follow the adiabatic compression (Fig. 20.1b). It conserves the ratio of the energy to the frequency of each motion, so that the radial temperature grows as the square of the ratio of the beam radii. Above about 6 mm the depth of the lattice is at most four times the temperature of the molasses. The lattice then holds only the atoms of lowest energy, and the temperature in the core grows no further.

A molasses closer to the tip therefore gives a lower temperature in the core. At <!--v:low_height-->4<!--/v--> mm the atoms arrive at <!--v:low_T_r-->61<!--/v--> µK across the fiber (Fig. 20.2a). A higher temperature of the molasses changes the temperature in the core little and the number of atoms much. At 16 µK the core receives <!--v:hot_number-->0.2<!--/v--> times the atoms of the design, at <!--v:hot_T_r-->118<!--/v--> µK (Fig. 20.2b and e). A lattice of 2 W per beam carries <!--v:strong_number-->2.8<!--/v--> times more atoms, at <!--v:strong_T_r-->182<!--/v--> µK.

If the molasses cools the atoms along the lattice alone, they stay spread across its beams. They then arrive at about <!--v:sites_T_r-->121<!--/v--> µK from every height, a fourth of the depth in the core.

The other chapters take 200/30 µK from a compression that keeps every atom. This is hotter than every case of Fig. 20.2 at 0.5 W per beam, so that these chapters overestimate the initial temperatures.

## Stray reflection of a lattice beam

A window or the end of a fiber can reflect a small part of one lattice beam. The reflected light forms a lattice at rest with this beam. The moving sites pass it, and it displaces the atoms at the frequency difference Δν of the two beams.

Let ρ be the amplitude of the reflected light over that of the beam. When Δν passes the axial frequency ω_z/2π of a harmonic site, the mean axial occupation rises by ([Appendix C](APPENDIX.md#c-the-heating-by-a-reflection))

```math
\Delta\langle n\rangle = \frac{\pi \rho^2 m \omega_z^3}{16 \hbar k^2 \beta}, \qquad \beta = \left|\frac{\mathrm{d}}{\mathrm{d}t}(2\pi\Delta\nu - \omega_z)\right|. \qquad (20.2)
```

At twice the axial frequency the reflection modulates the curvature of the sites and heats the atoms again. Both passages have to be fast.

![The frequency difference of the lattice beams along the way for three motions, and the occupation and the share of the atoms in the core against the reflected power](images/fig3_stray.png)

*__Fig. 20.3. A stray reflection during the transport.__ (a) The frequency difference of the lattice beams against the height of the middle of the cloud, for four motions of the lattice. (b) The mean axial occupation of the atoms in the core and (c) the share of the captured atoms that arrive. The horizontal axis is the power of the reflection over that of the beam.*

At 5.3 cm/s the frequency difference is <!--v:beat_slow-->100<!--/v--> kHz. This is the axial frequency <!--v:meets-->3<!--/v--> mm above the tip, and the lattice passes the resonance slowly (Fig. 20.3a). With a reflected power of 10⁻⁴ only <!--v:weak_slow_carried-->54<!--/v--> percent of the captured atoms arrive. Their mean occupation is <!--v:weak_slow_n-->7.8<!--/v-->, against <!--v:still_slow_n-->1.0<!--/v--> without a reflection.

In a hollow-core fiber strontium atoms moving at 5.3 cm/s were heated by about 300 µK/s [2], which the authors attribute to a reflection of about 0.5 percent.

The design accelerates to 1 m/s and brakes inside the fiber at 100 m/s². The sites are deep there, and the passage is slow. At a reflection of 10⁻⁴ it carries <!--v:weak_design_carried-->96<!--/v--> percent of the atoms and leaves them at <!--v:weak_design_n-->4.1<!--/v-->. At 10⁻³ it carries <!--v:strong_design_carried-->55<!--/v--> percent.

A motion that is smooth over the whole way gives no lower occupation. Along one polynomial of fifth order, whose velocity and acceleration vanish at both ends, the lattice passes the resonance while it brakes inside the fiber. In <!--v:ms_smooth-->24<!--/v--> ms it carries <!--v:weak_smooth_carried-->96<!--/v--> percent of the atoms and leaves them at <!--v:weak_smooth_n-->3.9<!--/v-->. A slower motion of this kind stays longer at the resonance.

A fast stop avoids this. The lattice starts smoothly within 10 ms and moves at 0.7 m/s, with a frequency difference of <!--v:beat_fast-->1.32<!--/v--> MHz. It stops smoothly within 0.2 ms, 6 mm inside the fiber. This is <!--v:stop_periods-->60<!--/v--> axial periods, so that the stop is adiabatic for the axial motion. The atoms arrive after <!--v:ms_fast-->24<!--/v--> ms with ⟨n⟩ = <!--v:weak_fast_n-->1.0<!--/v--> at 10⁻⁴ and <!--v:strong_fast_n-->1.7<!--/v--> at 10⁻³. Without a reflection all four motions leave the atoms at <!--v:still_fast_n-->1.0<!--/v--> and <!--v:still_fast_T-->100<!--/v--> µK across the fiber. The frequency has to change in steps that are shorter than the axial period, as an experiment with a conveyor belt showed [1].

More power at the molasses captures more atoms. If the power of each beam falls from 2 to 0.5 W on the way to the tip, <!--v:lowered_more-->2.7<!--/v--> times as many atoms arrive, at <!--v:lowered_T-->80<!--/v--> µK across the fiber.

## The cooling of the carried atoms

![The radial energy of the carried atoms, their cooling and the mean axial occupation against that of the thermal cloud](images/fig4_clouds.png)

*__Fig. 20.4. The cooling of the carried atoms.__ (a) Their radial energy over the depth of the trap in the core, beside that of the thermal cloud at 200/30 µK. (b) ⟨n⟩ of four clouds that start from them, at the settings of the design. (c) ⟨n⟩ between 7 and 10 ms from the carried atoms (filled) and from the thermal cloud (open).*

The transport brings no atoms above the depth of the trap. Of the atoms in the core <!--v:followed-->98<!--/v--> percent belong to the population that the clouds of the other chapters follow, the bound atoms whose orbits stay inside the cut. In the thermal cloud at 200/30 µK this share is <!--v:thermal_followed-->52<!--/v--> percent (Fig. 20.4a).

From the carried atoms ⟨n⟩ of the design of chapter 13 is <!--v:n_d2_tone-->0.027<!--/v--> between 7 and 10 ms, the same as from the thermal cloud (Fig. 20.4c). On the D2 line the stretched pair reaches <!--v:n_d2_stretched-->0.0097<!--/v--> and on the D1 line <!--v:n_d1_stretched-->0.011<!--/v-->. Of all the atoms that leave the molasses in the lattice <!--v:ground_d2_tone-->96<!--/v--> percent end in the axial ground level with the design of chapter 13, and <!--v:ground_d2_stretched-->98<!--/v--> percent with the stretched pair.

The number and the temperature of the atoms in the core are therefore the first test of this chapter. The [appendix](APPENDIX.md) lists every case, and the [validation](VALIDATION.md) states what the trajectories leave out.

## References

1. G. T. Hickman and M. Saffman, Phys. Rev. A **101**, 063411 (2020).
2. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
