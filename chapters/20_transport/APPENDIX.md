# Appendix 20. Loading and transport

<!-- begin nav -->
[← 19. Light in two guided modes](../19_guided_mode/README.md) · [20. Loading and transport](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [21. The anti-trapped excited state →](../21_anti_trapping/README.md)
<!-- end nav -->

## A. The adiabatic compression

A lattice site at the height h has the depth D of the beams there. Their radius is w(h) = w₀(1 + h²/z_R²)^(1/2), so that D falls as 1/w². In a harmonic site the axial frequency is proportional to √D and the radial one to √D/w. A slow change of the site keeps the ratio of the energy to the frequency of each motion. Atoms that stay bound therefore arrive in the core at

```math
\frac{T_r(0)}{T_r(h)} = \left[\frac{w(h)}{w_0}\right]^2, \qquad \frac{T_z(0)}{T_z(h)} = \frac{w(h)}{w_0}. \qquad (A1)
```

At <!--v:height-->7<!--/v--> mm the beams are <!--v:grow_load-->6.6<!--/v--> times wider than at the tip and the lattice is <!--v:depth_load-->12<!--/v--> µK deep. Eq. (A1) takes atoms at <!--v:T_mol-->4<!--/v--> µK there to <!--v:law_r-->177<!--/v--> µK across the fiber and <!--v:law_z-->27<!--/v--> µK along it. It assumes that the lattice holds every one of them. The energies of the captured atoms, however, end at the edge of their sites. Their mean temperatures at the height of the molasses are <!--v:start_r-->2.2<!--/v--> µK across the beams and <!--v:start_z-->2.4<!--/v--> µK along them, below those of the molasses.

## B. The conditions computed

<!-- begin cases -->
| Condition | Captured (10⁻³) | Carried (%) | Across the fiber (µK) | Along the fiber (µK) |
|---|---|---|---|---|
| design | 2.2 | 99 | 100 | 17 |
| speed 0.05 m/s | 2.2 | 98 | 105 | 17 |
| speed 0.1 m/s | 2.2 | 99 | 106 | 17 |
| speed 0.3 m/s | 2.2 | 99 | 104 | 17 |
| acceleration 30 m/s² | 2.2 | 100 | 103 | 17 |
| acceleration 300 m/s² | 2.2 | 96 | 99 | 17 |
| acceleration 1,000 m/s² | 2.2 | 83 | 99 | 17 |
| acceleration 10,000 m/s² | 2.2 | 1 | 32 | 33 |
| 0.25 W per beam | 1.0 | 96 | 58 | 10 |
| 1 W per beam | 4.0 | 99 | 158 | 26 |
| 2 W per beam | 6.1 | 100 | 182 | 30 |
| molasses at 4 mm | 1.7 | 100 | 61 | 16 |
| molasses at 5 mm | 2.0 | 100 | 76 | 18 |
| molasses at 9 mm | 2.1 | 98 | 113 | 14 |
| molasses at 2 µK | 4.0 | 99 | 76 | 13 |
| molasses at 8 µK | 1.0 | 98 | 111 | 19 |
| molasses at 16 µK | 0.4 | 98 | 118 | 21 |
| cooled along the lattice alone | 2.2 | 97 | 121 | 16 |
| lattice after the molasses | 1.6 | 97 | 122 | 20 |
<!-- end cases -->

*Table 20.1. The atoms captured per thousand of the molasses, the share of them that reaches the core, and their temperatures there. Every row after the first changes one condition of the design.*

## C. The heating by a reflection

The reflected light and the beam that it comes from add the potential −½Dρ cos(2kz + φ) to that of the moving lattice, with D the depth of a site and φ an arbitrary phase. An atom at the distance z′ from the bottom of its moving site experiences the force

```math
F = -D \rho k \sin(2\pi\Delta\nu t + \varphi) \qquad (kz' \ll 1). \qquad (A2)
```

When its frequency passes that of the oscillator with the rate β, such a force transfers the energy πF₀²/4mβ on average over the phase, with F₀ = Dρk. The depth is D = mω_z²/2k². The energy over ħω_z is Eq. (20.2).

The reflected light also beats with the other beam, which has the same direction. This changes the depth of every site by the factor 1 + ρ cos(2πΔνt + φ). In the trajectories of Fig. 20.3 this part alone loses no atoms ([validation](VALIDATION.md#b-the-trajectories)).
