# 26. Lattice power

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** The chapters so far hold the lattice at 500 mW per beam. The power sets the depth of the trap, its frequencies and the Lamb–Dicke parameter. How do ⟨n⟩, the survival and the optimal settings of the cloud depend on the lattice power? How much is lost when the power differs from the value for which the light was set? Where do the larger light shift across the core and the scattering of the lattice light take the gain of a deeper trap back?

**Physical model.** In the same mode the depth U, the Stark shift ω_S of the D1 line and the scattering rate of the lattice grow in proportion to the power P_t of each beam. The frequencies ω_z and ω_r grow as P_t^{1/2}, and η falls as P_t^{−1/4} ([Sect. T.7 of the theory](../../theory/motion.md#t7-the-trapped-atom-and-its-motional-sidebands)). Deeper sites bind more axial levels and more of the thermal distribution. At 500 mW 42.5 percent of it lies above the depth ([Limitations](../LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). At a fixed radial temperature T_r the thermal radius of the cloud shrinks,

```math
r_\mathrm{th} = \left(\frac{k_B T_r}{m\omega_r^2}\right)^{1/2} \propto \left(\frac{T_r}{P_t}\right)^{1/2}, \qquad (P1)
```

so that the atoms sample a smaller part of the profile ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). The compression into the fiber does not raise T_r. The adiabatic loading of the [apparatus page](../APPARATUS.md#optical-lattice-and-atom-loading) multiplies the trap frequencies at the molasses and in the fiber by the same factor. Their ratio stays the same, and so does the temperature after the compression. Against these gains stand three losses. The Stark shift of the D1 line on the axis (31.29 MHz at 500 mW) grows with the power. So does the spread of the detuning Δ(r) across the core. So does the scattering of [Photon scattering from the lattice](16_lattice_scattering.md). The heating by intensity noise, at the rate π²ν²S(2ν) times the energy with ν = ω_z/2π [1], grows with ν² ([Limitations](../LIMITATIONS.md#effects-omitted-from-the-cooling-models)).

**Numerical protocol.** The base is the model of Part IV at 500 mW per beam and the default initial temperature, which the argument above keeps as the estimate of the cloud. The search runs in the orbit-averaged model of [chapter 9](../../chapters/09_radial_motion/README.md) on a grid of the power per beam from 250 mW to 2 W. Each optimum is then checked with the quantum trajectories of [chapter 10](../../chapters/10_trajectories/README.md). At each power the chapter reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction lost and the bound share of the thermal distribution. It reports the rates of lattice scattering and of heating by intensity noise as estimated in the [limitations](../LIMITATIONS.md#effects-omitted-from-the-cooling-models). The settings of the optimum at 500 mW are also evaluated at every power. Their difference from each optimum is the cost of a power that differs from its design value. The trap of the code must follow the scalings above. At 500 mW the code must reproduce the base. ⟨n⟩ is converged in the number of axial levels, which deeper sites raise.

**Experimental decision.** Which lattice power the laser and the fiber must deliver, and how stable it must be. A higher power needs a stronger laser or amplifier and an intensity stabilization quiet near 2ω_z. It also puts a larger thermal load on the fiber tip and the optics. The test is ω_z and ⟨n⟩ at several lattice powers. Each axial frequency at a known delivered power also tests the mode ([Measurements](../MEASUREMENT.md)).

## References

1. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
