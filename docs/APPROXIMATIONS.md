# Approximations and initial temperatures

[← README](../README.md) · [Limitations](LIMITATIONS.md) · [Index](INDEX.md)

The approximations weigh differently for the three initial temperatures, since a hotter cloud fills higher levels of the site and spreads further from the axis.

<!-- begin approximations -->
| approximation | where it holds | colder, 100/15 µK | default, 200/30 µK | hotter, 400/60 µK |
|---|---|---|---|---|
| harmonic axial motion, 37 levels below the depth | chapter 1, replaced by the lowest 46 bound states of the site from chapter 2 on | ⟨n⟩ = 0.617, in the site 0.632 | ⟨n⟩ = 1.615, in the site 1.680 | ⟨n⟩ = 3.670, in the site 3.969 |
| Lamb–Dicke expansion, (2η)²(2⟨n⟩ + 1) ≪ 1, at the thermal ⟨n⟩ of the lattice site | the closed forms of the theory, while the master equation from chapter 1 on does not expand | 0.11 | 0.21 | 0.43 |
| only the bound levels: the start restricted to them, an atom recoiled above them lost | every chapter | highest bound level populated at 9 × 10⁻¹⁶ of the lowest. Lost in 10 ms: < 10⁻⁹ | highest bound level populated at 3 × 10⁻⁸ of the lowest. Lost in 10 ms: 6.2 × 10⁻⁸ | highest bound level populated at 2 × 10⁻⁴ of the lowest. Lost in 10 ms: 9.4 × 10⁻⁵ |
| atoms on the fiber axis, at the bottom of a site | chapters 1 to 7, while the clouds from chapter 8 on fill the core | radial rms size 4.7 µm | radial rms size 6.6 µm | radial rms size 9.4 µm |
| radial motion not cooled | every chapter | about 626 radial quanta | about 1252 radial quanta | about 2505 radial quanta |

*Table. The approximations of the model and their weight for each initial temperature. The losses are those of the optimum of chapter 7.*
<!-- end approximations -->

*Chapter 1 keeps harmonic levels up to the trap depth, which the real site does not have. From chapter 2 on, the bound states of the site replace them. In every chapter the thermal state is restricted to the bound levels. An atom recoiled above them counts as lost, and ⟨n⟩ refers to the atoms still trapped.*

**Independent atoms.** Every chapter computes one atom at a time, so the atoms do not collide and do not thermalize. A site may hold several atoms. With four in one site each atom collides on average once every <!--v:pair4_ground-->0.04<!--/v--> to <!--v:pair4_thermal-->0.08<!--/v--> s, at least four times the 10 ms of the cooling ([Design choices](DESIGN.md#atom-number-and-final-occupation)). The model leaves out the light-assisted collisions in one site. It also leaves out the absorption of the beams along the column of atoms. Their detuning of tens of megahertz and the dark state keep the column optically thin for 10⁴ atoms in the mode. The model neglects the interaction of the atoms through the light they scatter into the guided mode. This interaction grows with the number of atoms per unit length. The results therefore hold for a dilute filling of the lattice.

**Initial state.** Every atom starts in the sublevel \|F = 1, m_F = −1⟩, with every other sublevel empty. This is the state after a complete optical pumping, which the model does not include. Another starting sublevel changes ⟨n⟩ of the moving clouds by <!--v:all_state-->18<!--/v--> percent at most ([limitations](LIMITATIONS.md#the-mode-radius-the-lattice-and-the-start)). Its motion starts in the thermal distributions that the adiabatic loading of the molasses gives ([Apparatus](APPARATUS.md)). The axial motion starts in a thermal occupation of its levels at the axial temperature. From chapter 8 the radial motion starts in a thermal distribution at the radial temperature. The radial and axial motions are coupled only through the local depth of the site. This depth sets the axial levels at each radius and adds their energy to the radial potential ([chapter 9](../chapters/09_radial_motion/README.md)). The three initial temperatures test how much the results depend on this starting point.

**One setting for every initial temperature.** The optimum of chapter 7 was found at 200/30 µK. There an atom on the axis that starts from ⟨n⟩ = <!--v:transfer_nc-->0.63<!--/v--> or <!--v:transfer_nh-->3.97<!--/v--> still reaches <!--v:transfer_c-->4.8 × 10⁻³<!--/v--> or <!--v:transfer_h-->6.3 × 10⁻³<!--/v--> after 10 ms ([Design choices](DESIGN.md#cooling-scheme)).
