# Approximations and initial temperatures

[← README](../README.md) · [Limitations](LIMITATIONS.md) · [Index](INDEX.md)

The approximations weigh differently for the three initial temperatures, since a hotter cloud fills higher levels of the site and spreads further from the axis.

![The weight of four approximations of the model for the three initial temperatures](../images/approximations.png)

*__Fig. 1. The weight of the approximations for the three initial temperatures.__ (a) The parameter of the Lamb–Dicke expansion, which must be small for the closed forms of the theory. (b) The thermal ⟨n⟩ of the harmonic oscillator of chapter 1 and of the lattice site. (c) The thermal population of the highest bound level relative to the lowest one, and the atoms lost in 10 ms at the optimum of chapter 7. At 100/15 µK the loss is below 10⁻⁹. (d) The rms radius of the cloud against the core.*

## Axial motion

The master equation does not expand in η, so that (a) concerns the closed forms alone. Chapter 1 keeps harmonic levels up to the trap depth. From chapter 2 on the 46 lowest bound states of the site replace them. In every chapter the thermal state is restricted to the bound levels. An atom recoiled above them counts as lost, and ⟨n⟩ refers to the atoms still trapped.

## Radial motion

Chapters 1 to 7 place the atoms on the fiber axis. The clouds from chapter 8 on fill the core. The radial motion is not cooled in any chapter.

## Independent atoms

Every chapter computes one atom at a time, so the atoms do not collide and do not thermalize. A site may hold several atoms. With four in one site each atom collides on average once every <!--v:pair4_ground-->0.04<!--/v--> to <!--v:pair4_thermal-->0.08<!--/v--> s, at least four times the 10 ms of the cooling ([Design choices](DESIGN.md#atom-number-and-final-occupation)). The model leaves out the light-assisted collisions in one site. The detuning of tens of megahertz and the dark state keep the column optically thin for 10⁴ atoms in the mode. The interaction of the atoms through the light they scatter into the guided mode grows with their number per unit length. The results therefore hold for a dilute filling of the lattice.

## Initial state

Every atom starts in the sublevel \|F = 1, m_F = −1⟩, with every other sublevel empty. Another starting sublevel changes ⟨n⟩ of the moving clouds by <!--v:all_state-->18<!--/v--> percent at most ([limitations](LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start)). Its motion starts in the thermal distributions that the adiabatic loading of the molasses gives ([Apparatus](APPARATUS.md)). The radial and axial motions are coupled only through the local depth of the site ([chapter 9](../chapters/09_radial_motion/README.md)).

## One setting for every initial temperature

The optimum of chapter 7 was found at 200/30 µK. There an atom on the axis that starts from ⟨n⟩ = <!--v:transfer_nc-->0.63<!--/v--> or <!--v:transfer_nh-->3.97<!--/v--> still reaches <!--v:transfer_c-->4.8 × 10⁻³<!--/v--> or <!--v:transfer_h-->6.3 × 10⁻³<!--/v--> after 10 ms ([Design choices](DESIGN.md#cooling-scheme)).
