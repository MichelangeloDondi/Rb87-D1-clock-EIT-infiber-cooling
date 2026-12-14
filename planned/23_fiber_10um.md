# 23. Fiber with a 10 µm mode

[← All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [Planned chapters](README.md)

**Research objective.** A fiber with a smaller core concentrates the same power into a smaller mode. With every beam in the fundamental mode of 1/e² radius w = 10 µm and 500 mW per lattice beam, does the cloud cool better? What does the smaller core cost in loading?

**Physical model.** At a fixed power P_t of each lattice beam the trap scales with the radius of the mode as

```math
U \propto \frac{P_t}{w^2}, \qquad \omega_z \propto \frac{P_t^{1/2}}{w}, \qquad \omega_r \propto \frac{P_t^{1/2}}{w^2}, \qquad \eta \propto \frac{w^{1/2}}{P_t^{1/4}}, \qquad (P1)
```

and the intensity of the cooling light per unit power scales as 1/w². The deeper lattice binds more of the thermal distribution. The higher ω_z resolves the sidebands better against Γ ([Sect. 0.1 of chapter 0](../00_theory/README.md#01-motivation)). The smaller η brings the atoms closer to the Lamb–Dicke regime ([Sect. 0.7](../00_theory/README.md#07-the-trapped-atom-and-its-motional-sidebands)). The Stark shift of the D1 line spreads the detuning across the core. It grows as 1/w² as well ([chapter 8](../08_cloud/README.md#the-dressed-states-across-the-core)). How much of that spread the cloud samples depends on its thermal radius (k_BT_r/mω_r²)^{1/2} relative to w. This ratio goes as (k_BT_r/U)^{1/2}. At the default initial temperature the cloud fills a smaller part of the deeper mode. The radial temperature in the fiber, however, follows from the compression into it. A beam from a smaller waist diverges faster, as its Rayleigh length πw₀²/λ shrinks. The molasses then meets a wider and shallower lattice ([Optical lattice and atom loading](../docs/APPARATUS.md#optical-lattice-and-atom-loading)).

**Numerical protocol.** The base is the model of Part IV, with w = 10 µm for every beam at 500 mW per lattice beam. The bound states, the orbits and the cut of the cloud are computed again for the new trap. Two initial temperatures are used. One is the default, 200/30 µK. The other is the set of temperatures that the adiabatic compression of the apparatus page gives for the smaller mode. The search starts at the optimum of the base, expressed in the coordinates of the new trap. It reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of atoms lost, the bound share of the thermal distribution and the radial energy gained. The trap of the code must follow Eq. (P1). With w = 19 µm the code must reproduce the base. ⟨n⟩ is converged in the number of axial levels, which the deeper site raises.

**Experimental decision.** Whether a smaller core is worth a new fiber, a harder loading through the smaller waist and fewer atoms. The first measurement after the change is the axial trap frequency, which Eq. (P1) predicts from that of the present fiber. The cost is the fiber itself, a new launch and a molasses placed for the shorter Rayleigh length.
