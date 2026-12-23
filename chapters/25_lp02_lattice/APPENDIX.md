# Appendix 25. Lattice in the LP₀₂ mode

<!-- begin nav -->
[← 24. Tolerances and tuning](../24_tolerances/README.md) · [25. Lattice in the LP₀₂ mode](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [26. An optically thick cloud →](../26_optical_depth/README.md)
<!-- end nav -->

## A. The settings in the lobe

<!-- begin settings -->
| Cloud | Lattice | Δ/2π (MHz) | Ω_p/Ω_c | ε/2π (kHz) | δ_eff/2π (kHz) | B (G) |
|---|---|---|---|---|---|---|
| D2 line, clock pair, second EOM tone | LP₀₁, 0.5 W | 52 | 0.086 | +25 | +4 | 3.23 |
| D2 line, clock pair, second EOM tone | LP₀₂, 0.21 W | 56 | 0.058 | −5 | +127 | 3.23 |
| D2 line, clock pair, second EOM tone | LP₀₂, 0.5 W | 70 | 0.061 | +5 | −90 | 3.23 |
| D1 line, clock pair, no pump | LP₀₁, 0.5 W | 38 | 0.113 | +82 | +8 | 0.05 |
| D1 line, clock pair, no pump | LP₀₂, 0.21 W | 34 | 0.074 | +62 | +60 | 0.04 |
| D1 line, clock pair, no pump | LP₀₂, 0.5 W | 44 | 0.080 | +66 | +0 | 0.05 |
| D2 line, stretched pair | LP₀₁, 0.5 W | 43 | 0.086 | +20 | +4 | −29 |
| D2 line, stretched pair | LP₀₂, 0.21 W | 41 | 0.059 | +6 | +60 | −28 |
| D1 line, stretched pair | LP₀₁, 0.5 W | 50 | 0.120 | +98 | +4 | −47 |
| D1 line, stretched pair | LP₀₂, 0.21 W | 39 | 0.048 | +38 | +39 | −50 |
| D1 line, stretched pair | LP₀₂, 0.5 W | 62 | 0.064 | +38 | −56 | −50 |
<!-- end settings -->

*Table 25.1. The settings of the clouds. Those in LP₀₁ belong to the chapters of the clouds. The offset ε of the narrow resonance and the two-photon detuning δ_eff hold on the axis.*

The search has two parts. The first one cools atoms at rest at six distances from the axis, which share the thermal atoms of the lobe evenly, and lowers their mean ⟨n⟩. It starts from the settings in LP₀₁. The second part follows <!--v:count_search-->1,100<!--/v--> moving atoms from there, for at most two rounds. Both use the model with the coherence of the pair alone. For the stretched pair of the D2 line the second part holds every coherence, since it also moves the field. The clouds of Fig. 25.4 follow <!--v:count-->2,200<!--/v--> atoms in the model with every coherence.

## B. The lobe and the ring

The orbits of the atoms of the lobe stay inside its cut, where the depth falls to a tenth of that on the axis. An atom that gets beyond the dark ring at <!--v:node-->11.4<!--/v--> µm counts as lost, although the ring could hold it.

An atom is bound in the lobe or in the ring when its energy lies below the light of the dark ring, where the lattice vanishes. For the thermal velocities across the core the fraction of the atoms at the distance r that are bound is 1 − exp(−Up(r)/k_BT_r), with U the depth on the axis and p the intensity relative to the axis. The integral of this fraction and of the Boltzmann factor over the lobe and over the ring gives the numbers of the atoms.

## C. Light beside LP₀₂

A beam centered on the core excites only the modes LP₀ₘ, with the fields J₀(u₀ₘr/a). The overlap of the field of the beam with that of a mode gives its share of the power. Behind the phase step a beam of <!--v:plate_waist-->20<!--/v--> µm sends <!--v:plate_shares-->0.4, 4.5, 4.4, 2.2 and 1.5<!--/v--> percent into LP₀₃ to LP₀₇. Every one of them beats with LP₀₂ over a length of its own, about a millimeter or less, so that its phase differs from site to site. The cloud of the phase step holds <!--v:plate_sets-->20<!--/v--> sets of random phases with the same number of atoms, at the settings of pure LP₀₂. The clouds of Fig. 25.5(b) hold ten even phases of the one mode beside LP₀₂.

A mask with the transmission t(r) shapes both the amplitude and the phase when

```math
t(r) g(r) = c J_0(u_{02} r/a), \qquad |t(r)| \le 1, \qquad (A1)
```

with g the field of the Gaussian beam. The largest possible c is the least value of |g/J₀| across the core. The power left is highest for a beam of 20 µm.
