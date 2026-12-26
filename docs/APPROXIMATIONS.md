# Approximations and initial temperatures

[← README](../README.md) · [Limitations](LIMITATIONS.md) · [Index](INDEX.md)

The approximations weigh differently for the three initial temperatures, since a hotter cloud fills higher levels of the site and spreads further from the axis.

## Axial motion

The master equation does not expand in η, so that Fig. 1a concerns the closed forms alone. Chapter 1 keeps harmonic levels up to the trap depth. From chapter 2 on the 46 lowest bound states of the site replace them. In every chapter the thermal state is restricted to the bound levels. An atom recoiled above them counts as lost, and ⟨n⟩ refers to the atoms still trapped.

![The weight of four approximations of the model for the three initial temperatures](../images/approximations.png)

*__Fig. 1. The weight of the approximations for the three initial temperatures.__ (a) The parameter of the Lamb–Dicke expansion, which must be small for the closed forms of the theory. (b) The thermal ⟨n⟩ of the harmonic oscillator of chapter 1 and of the lattice site. (c) The thermal population of the highest bound level relative to the lowest one, and the atoms lost in 10 ms at the optimum of chapter 7. At 100/15 µK the loss is below 10⁻⁹. (d) The rms radius of the cloud against the core.*

## Radial motion

Chapters 1 to 7 place the atoms on the fiber axis. The clouds from chapter 8 on fill the core, and from chapter 10 on each atom moves across it on a classical orbit. Clouds in Raman pulses whose whole motion is a wave function in three dimensions reach the same ⟨n⟩ within the errors ([chapter 36](../chapters/36_raman_cooling/README.md#tests-of-the-model)). The radial motion is not cooled in any chapter.

## Independent atoms

The chapters up to 22 compute one atom at a time, without collisions. Their results hold for a dilute filling of the lattice, up to about a thousand atoms in a cloud of 1.1 mm rms length. [Chapter 23](../chapters/23_density/README.md) puts several atoms in a site and follows the probe through the cloud. With 10⁴ atoms the collisions raise ⟨n⟩ of the design to build now to <!--v:dn_tone-->0.041<!--/v-->. The [first page](../README.md#cooling-with-one-laser) gives every scheme with 1.4 and with 14 partners in a site. The model leaves out light-assisted collisions and the light that the atoms exchange through the guided mode.

## Initial state

Every atom starts in the sublevel \|F = 1, m_F = −1⟩, with every other sublevel empty. Another starting sublevel changes ⟨n⟩ of the moving clouds by <!--v:all_state-->18<!--/v--> percent at most ([limitations](LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start)). Its motion starts in the thermal distributions that the adiabatic loading of the molasses gives ([Apparatus](APPARATUS.md)). The radial and axial motions are coupled only through the local depth of the site ([chapter 9](../chapters/09_radial_motion/README.md)).

## One setting for every initial temperature

The optimum of chapter 7 was found at 200/30 µK. There an atom on the axis that starts from ⟨n⟩ = <!--v:transfer_nc-->0.63<!--/v--> or <!--v:transfer_nh-->3.97<!--/v--> still reaches <!--v:transfer_c-->4.8 × 10⁻³<!--/v--> or <!--v:transfer_h-->6.3 × 10⁻³<!--/v--> after 10 ms ([Design choices](DESIGN.md#cooling-scheme)).
