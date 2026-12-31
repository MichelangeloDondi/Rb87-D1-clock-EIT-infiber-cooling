# 26. Optically thick cloud

<!-- begin nav -->
[← 25. Lattice in the LP₀₂ mode](../25_lp02_lattice/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [27. Dark states and standing waves →](../27_dark_states/README.md)
<!-- end nav -->

The probe and the control enter the fiber from opposite ends. A cloud that absorbs them could therefore reach a low ⟨n⟩ only where both are strong. This chapter follows the two beams through clouds of up to <!--v:atoms_most-->3 × 10⁷<!--/v--> atoms and gives the difference of ⟨n⟩ between the last atoms and the first ones.

The control changes little along the cloud. The probe has <!--v:control_over_probe-->57<!--/v--> times fewer photons in the design of [chapter 13](../13_second_drive/README.md), and the hot atoms absorb it. At the optical depth of <!--v:depth-->100<!--/v--> that a good memory needs, the last atoms of this design have ⟨n⟩ = <!--v:last_20_d2_tone-->0.029<!--/v--> after 20 ms, against <!--v:first_20_d2_tone-->0.027<!--/v--> for the first ones. In the light of one EOM the probe of the D1 line cools <!--v:more_d1-->12<!--/v--> times more atoms.

## The light along the cloud

![The power of the control and of the probe along a cloud, and the photons that one atom takes from the probe against time](images/fig1_light.png)

*__Fig. 26.1. The light of the two beams.__ (a) The power of the probe from the left and of the control from the right, along a cloud of the design of chapter 13 at the optical depth <!--v:depth-->100<!--/v-->. (b) The photons that one atom takes from the probe at its power until the time t.*

An atom scatters photons of both beams. The populations of F = 1 and F = 2 are steady after a few cycles. Every photon that leaves the atom in F = 1 therefore stands for one taken from the light on F = 1, which is the probe and the repumper on F = 1. A probe of the relative power f brings an atom after the time t to about the state that the full power reaches after the effective time τ = ft. The atom has then taken

```math
W(\tau, f) = W_\mathrm{p}(\tau) + \frac{W_0(\tau)}{f} \qquad (26.1)
```

photons from the light on F = 1, W_p of them from the probe. Clouds with the probe at its power and at a quarter of it give both terms. Eq. (26.1) then returns the photons of a cloud at twice the power within <!--v:photon_check-->6<!--/v--> percent.

A cold atom of the design of chapter 13 still takes <!--v:rate_d2_tone-->1.4<!--/v--> photons per ms from the probe (Fig. 26.1b). On the D2 line the probe also drives |1,−1⟩ to F′ = 0 and F′ = 1, two transitions that the dark state does not protect. Without them an atom at rest at <!--v:rest_um-->8<!--/v--> µm from the axis takes <!--v:rest_without_d2_tone-->0.68<!--/v--> photons per ms, compared with <!--v:rest_all_d2_tone-->1.4<!--/v-->. On the D1 line F′ = 1 lies 817 MHz away. A cold atom of the clock pair takes <!--v:rate_d1-->0.43<!--/v--> photons per ms there, from a probe with <!--v:flux_ratio_d1-->1.9<!--/v--> times the photons.

## Cooling at both ends of the cloud

![The mean axial occupation along the cloud against time, and that of the first and of the last atoms for two clouds](images/fig2_cloud.png)

*__Fig. 26.2. Cooling along the cloud,__ at the optical depth <!--v:depth-->100<!--/v--> on the transition of the probe. (a) ⟨n⟩ of the design of chapter 13 against the position and the time. (b) The first and the last atoms of this cloud and of that of the stretched pair on the D2 line.*

Behind x atoms the power f of the probe over that in front of the cloud follows

```math
\frac{\partial f}{\partial x} = -\frac{f}{\Phi} \frac{dW_\mathrm{p}}{d\tau}, \qquad \frac{\partial\tau}{\partial t} = f, \qquad (26.2)
```

with Φ the photons of the probe per unit time. At first the hot atoms let only <!--v:end_1ms-->15<!--/v--> percent of it reach the far end (Fig. 26.1a). The front of the cloud cools and becomes transparent, and after 20 ms <!--v:end_20ms-->69<!--/v--> percent arrives.

The last atoms follow the first ones with a delay of a few milliseconds (Fig. 26.2). Their ⟨n⟩ is also higher. A weaker probe cools more slowly against the same heating by the other light, and at a quarter of its power ⟨n⟩ reaches <!--v:quarter_d2_tone-->0.048<!--/v-->, compared with <!--v:settled_d2_tone-->0.027<!--/v-->. The position of the narrow resonance changes little along the cloud. It follows the control, which loses at most <!--v:control_lost-->3<!--/v--> percent of its power.

## Number of atoms cooled by one probe

![The mean axial occupation of the warmest atoms after twenty milliseconds against the number of atoms, for a probe from one end and from both ends in turn](images/fig3_atoms.png)

*__Fig. 26.3. The atoms with the highest ⟨n⟩ of a cloud after 20 ms__ against its number of atoms, for a probe (a) from one end and (b) from both ends in turn. The circles mark the optical depth <!--v:depth-->100<!--/v--> on the transition of the probe.*

The probe that has crossed the cold cloud is weaker by the factor

```math
e^{-N/N_\mathrm{c}}, \qquad N_\mathrm{c} = \frac{\Phi}{w_\mathrm{c}}, \qquad (26.3)
```

with w_c the photons that a cold atom takes from it per unit time. N_c is <!--v:Nc_d2_tone-->7.3 × 10⁶<!--/v--> atoms for the design of chapter 13 and <!--v:Nc_d1_tone-->8.5 × 10⁷<!--/v--> for the same light on the D1 line. The stretched pair on the D2 line has <!--v:Nc_d2_stretched-->2.6 × 10⁶<!--/v-->. Below N_c the whole cloud cools (Fig. 26.3a). Above it the probe never reaches the last atoms.

Four measures lower this effect. The first is time, since the cold atoms wait in the dark state for the others. In the design of chapter 13 <!--v:lost_d2_tone-->3<!--/v--> percent of them leave the trap within 15 ms. The second is a stronger probe. With twice the power at its entry the last atoms of the design of chapter 13 reach <!--v:last_double_d2_tone-->0.026<!--/v--> at the optical depth <!--v:depth-->100<!--/v-->, and the first ones <!--v:first_double_d2_tone-->0.027<!--/v-->. The third is a probe from both ends in turn, for which the two beams exchange their roles. It cools about twice as many atoms (Fig. 26.3b).

The fourth is a memory on another transition than the cooling. On |1,−1⟩ → |1′,0⟩ of the D2 line the cloud has 4.4 times the optical depth that the probe meets ([chapter 23](../23_density/README.md#the-optical-depth-of-the-cold-cloud)). The optical depth <!--v:depth-->100<!--/v--> then takes <!--v:atoms_strong-->6.3 × 10⁵<!--/v--> atoms, far below N_c, and the collisions in the sites limit the cloud before the probe does.

The [validation](VALIDATION.md) lists what the model leaves out.
