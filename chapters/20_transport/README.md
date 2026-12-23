# 20. Loading and transport

<!-- begin nav -->
[← 19. Light in two guided modes](../19_guided_mode/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [21. The anti-trapped excited state →](../21_anti_trapping/README.md)
<!-- end nav -->

The chapters before start from a thermal cloud in the core at an assumed temperature. This chapter follows the atoms from the molasses into the fiber as classical trajectories. It computes how many atoms the lattice captures and carries past the tip, and at which temperatures they arrive. The clouds then cool from these atoms.

The atoms arrive at about <!--v:T_r-->100<!--/v--> µK across the fiber and <!--v:T_z-->17<!--/v--> µK along it, colder than the 200/30 µK of the other chapters. The lattice captures <!--v:captured-->2.2<!--/v--> per thousand of the molasses and carries <!--v:carried_100-->99<!--/v--> percent of these atoms into the core. From them the design to build now reaches ⟨n⟩ = <!--v:n_d2_tone-->0.038<!--/v--> and the stretched pair on the D2 line <!--v:n_d2_stretched-->0.0097<!--/v-->.

## The moving lattice

![The paths of atoms from the molasses into the core, and their temperatures in the core against the height at which they start](images/fig1_paths.png)

*__Fig. 20.1. From the molasses into the core.__ (a) The distance of single atoms from the axis against their height above the tip, for the design. The red area is the 1/e² radius of the lattice beams and the gray one the glass of the fiber. (b) The radial and the axial temperature in the core of the atoms that start at the same height. The dashed lines are those of an adiabatic compression that keeps every atom ([apparatus](../../docs/APPARATUS.md#optical-lattice-and-atom-loading)).*

Above the tip the two lattice beams are Gaussian beams with their waist at the tip. An atom at the distance r from the axis and the height z has the potential energy

```math
U(r,z,t) = -D(r,z)\cos^2\left[kz + \frac{kr^2}{2R(z)} - \arctan\frac{z}{z_\mathrm{R}} - ks(t)\right], \qquad (20.1)
```

with D the depth of the site, z_R the Rayleigh length and R(z) the radius of the wavefronts. The difference of the two laser frequencies moves the lattice by s(t). Inside the fiber the lattice is the guided mode, and the wall of the core takes the atoms that reach it.

The molasses is <!--v:height-->7<!--/v--> mm above the tip, at <!--v:T_mol-->4<!--/v--> µK and with an rms width of <!--v:sigma-->1.2<!--/v--> mm. The lattice holds the atoms of negative energy that the molasses has within its beams, and the molasses cools them there. The lattice then accelerates downward at <!--v:acceleration-->100<!--/v--> m/s² and brakes with the same value. Every atom ends in the fiber after <!--v:time-->20<!--/v--> ms.

The lattice may move at any speed. Between 0.05 and 1 m/s neither the temperatures nor the number of atoms change. The shallow sites at the molasses limit the acceleration. At 1000 m/s² the lattice carries <!--v:carried_1000-->83<!--/v--> percent of the captured atoms, and at 10⁴ m/s² <!--v:carried_1e4-->1<!--/v--> percent.

## The temperatures in the core

![The temperatures in the core and the number of atoms against the height and the temperature of the molasses and the power of the lattice](images/fig2_conditions.png)

*__Fig. 20.2. What sets the temperatures and the number of atoms.__ (a to c) The temperatures in the core when the molasses cools the atoms in every direction or along the lattice alone. (d to f) The atoms that reach the core per million atoms in the molasses. The gray lines mark the design.*

Atoms that start low follow the adiabatic compression (Fig. 20.1b). It conserves the ratio of the energy to the frequency of each motion, so that the radial temperature grows as the square of the ratio of the beam radii. Above about 6 mm the depth of the lattice is at most four times the temperature of the molasses. The lattice then holds the coldest atoms alone, and the temperature in the core grows no further.

A molasses closer to the tip therefore gives a colder cloud. At <!--v:low_height-->4<!--/v--> mm the atoms arrive at <!--v:low_T_r-->61<!--/v--> µK across the fiber (Fig. 20.2a). A hotter molasses changes the temperature little and the number much. At 16 µK the core receives <!--v:hot_number-->0.2<!--/v--> times the atoms of the design, at <!--v:hot_T_r-->118<!--/v--> µK (Fig. 20.2b and e). A lattice of 2 W per beam carries <!--v:strong_number-->2.8<!--/v--> times more atoms, at <!--v:strong_T_r-->182<!--/v--> µK.

If the molasses cools the atoms along the lattice alone, they stay spread across its beams. They then arrive at about <!--v:sites_T_r-->121<!--/v--> µK from every height, a fourth of the depth in the core.

The other chapters take 200/30 µK from a compression that keeps every atom. This is hotter than every case of Fig. 20.2 at 0.5 W per beam, so that their clouds are conservative.

## The cooling of the carried atoms

![The radial energy of the carried atoms, their cooling and the mean axial occupation against that of the thermal cloud](images/fig3_clouds.png)

*__Fig. 20.3. The cooling of the carried atoms.__ (a) Their radial energy over the depth of the trap in the core, beside that of the thermal cloud at 200/30 µK. (b) ⟨n⟩ of four clouds that start from them, at the settings of the design. (c) ⟨n⟩ between 7 and 10 ms from the carried atoms (filled) and from the thermal cloud (open).*

The transport brings no atoms above the depth of the trap. Of the atoms in the core <!--v:followed-->98<!--/v--> percent belong to the population that the clouds of the other chapters follow, the bound atoms whose orbits stay inside the cut. In the thermal cloud at 200/30 µK this share is <!--v:thermal_followed-->52<!--/v--> percent (Fig. 20.3a).

From the carried atoms ⟨n⟩ of the design to build now is <!--v:n_d2_tone-->0.038<!--/v--> between 7 and 10 ms, against <!--v:old_d2_tone-->0.037<!--/v--> from the thermal cloud (Fig. 20.3c). On the D2 line the stretched pair reaches <!--v:n_d2_stretched-->0.0097<!--/v--> and on the D1 line <!--v:n_d1_stretched-->0.011<!--/v-->. Of all the atoms that leave the molasses in the lattice <!--v:ground_d2_tone-->95<!--/v--> percent end in the axial ground level with the design to build now, and <!--v:ground_d2_stretched-->98<!--/v--> percent with the stretched pair.

The number and the temperature of the atoms in the core are therefore the first test of this chapter. The [appendix](APPENDIX.md) lists every case, and the [validation](VALIDATION.md) states what the trajectories leave out.
