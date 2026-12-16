# 24. Lattice of 1 W per beam

[← All chapters](../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** Twice the lattice power deepens the trap. It is 1 W per beam. It raises the axial frequency and lowers the Lamb–Dicke parameter. Does the cloud cool better? Or do the larger light shift across the core and the scattering of the lattice light take the gain back?

**Physical model.** In the same mode the depth U, the Stark shift ω_S of the D1 line and the scattering rate of the lattice grow in proportion to the power P_t of each beam. The frequencies ω_z and ω_r grow as P_t^{1/2}, and η falls as P_t^{−1/4} ([Sect. 0.7 of chapter 0](../00_theory/README.md#07-the-trapped-atom-and-its-motional-sidebands)). Deeper sites bind more axial levels and more of the thermal distribution. At 500 mW 42.5 percent of it lies above the depth ([Limitations](../docs/LIMITATIONS.md#cloud-selection-in-chapters-810)). At a fixed radial temperature T_r the thermal radius of the cloud shrinks,

```math
r_\mathrm{th} = \left(\frac{k_B T_r}{m\omega_r^2}\right)^{1/2} \propto \left(\frac{T_r}{P_t}\right)^{1/2}, \qquad (P1)
```

so that the atoms sample a smaller part of the profile ([chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core)). The compression into the fiber does not raise T_r. The adiabatic loading of the [apparatus page](../docs/APPARATUS.md#optical-lattice-and-atom-loading) multiplies the trap frequencies at the molasses and in the fiber by the same factor. Their ratio stays the same, and so does the temperature after the compression. Against these gains stand three losses. The Stark shift of the D1 line on the axis (31.29 MHz at 500 mW) doubles. So does the spread of the detuning Δ(r) across the core. The scattering of [Photon scattering from the lattice](16_lattice_scattering.md) doubles. The heating by intensity noise, at the rate π²ν²S(2ν) times the energy with ν = ω_z/2π [1], grows with ν² ([Limitations](../docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models)).

**Numerical protocol.** The base is the model of Part IV, with 1 W per lattice beam and every other element unchanged. It starts from the default initial temperature, which the argument above keeps as the estimate of the cloud. The search starts at the optimum of the base. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost and the bound share of the thermal distribution. Finally it reports the rates of lattice scattering and of heating by intensity noise as estimated in the [limitations](../docs/LIMITATIONS.md#effects-omitted-from-the-cooling-models). The trap of the code must follow the scalings above. At 500 mW the code must reproduce the base. ⟨n⟩ is converged in the number of axial levels, which the deeper site raises.

**Experimental decision.** Whether 1 W per beam is worth a stronger laser or amplifier, the thermal load on the fiber tip and the optics, and an intensity stabilization quiet near 2ω_z. The test is ω_z and ⟨n⟩ at two lattice powers. Each axial frequency at a known delivered power also tests the mode ([Measurements](../docs/MEASUREMENT.md)).

## References

1. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
