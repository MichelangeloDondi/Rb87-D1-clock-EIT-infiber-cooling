# 20. Initial temperature of the cloud

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

The chapters of the cloud start from a default of 200 µK radially and 30 µK axially. The temperature of the atoms after their transport into the fiber is not measured, and its estimates are uncertain ([Apparatus](../APPARATUS.md#optical-lattice-and-atom-loading)). On the axis the optimum moves with the initial temperature ([chapter 7](../../chapters/07_f1_interference/README.md#temperature-dependence-of-the-optimum)). How do ⟨n⟩, the survival and the optimal settings of the cloud depend on its initial temperature? How much is lost when the light is set for the default before the temperature is known?

## Physical model

The radial temperature sets how far the atoms reach across the core. There the lattice is shallower, the trap frequency lower and the cooling light weaker ([chapter 8](../../chapters/08_cloud/README.md#the-dressed-states-across-the-core)). It also sets which atoms the cloud keeps, those bound on orbits inside the radial cut ([cloud selection](../LIMITATIONS.md#cloud-selection-in-chapters-8-to-10)). The axial temperature sets the initial occupation of the axial levels and the time the cooling needs. An adiabatic compression ties the two temperatures through the ratio of the trap frequencies. A transport that is not adiabatic, a finite capture or the loss of the hottest atoms change that ratio. The chapter therefore varies the two temperatures independently.

## Numerical protocol

The base is the model of Part IV. The search runs in the orbit-averaged model of [chapter 9](../../chapters/09_radial_motion/README.md) on a grid of radial and axial temperatures around the default. Each optimum is then checked with the quantum trajectories of [chapter 10](../../chapters/10_trajectories/README.md). At each temperature the chapter reports ⟨n⟩ after 10 ms and 1 − P₀. It also reports the fraction of the thermal distribution kept, the fraction lost and the optimal settings. The settings of the default optimum are also evaluated at every temperature. Their difference from each optimum is the cost of setting the light before the temperature is measured. At the default temperature the code must reproduce the base.

## Experimental decision

Which temperature the transport must deliver, and whether the settings must follow it. The radial temperature after the transport and the axial occupation from the ratio of the Raman sidebands place the cloud on the grid of this chapter ([Measurements](../MEASUREMENT.md), [Thermometry](../../chapters/15_raman_thermometry/README.md)). Both use the existing apparatus.
