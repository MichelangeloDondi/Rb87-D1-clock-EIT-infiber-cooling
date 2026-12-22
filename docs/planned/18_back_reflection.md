# 18. Back-reflection of the cooling light

[← All chapters](../../README.md#chapters) · [Index](../INDEX.md) · [Planned chapters](README.md)

## Research objective

The fraction R of the forward power that returns to the atoms carries the probe and the F = 2 repumper ([design](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). From chapter 4 on every D1 optimum sits at its bound R = 0.5, and R has not been measured in the apparatus. How robust is the cooling of the cloud against a smaller R? How far is the optimum at the bound from the optimum without it? Which configurations reach the settings that the bound excludes?

## Physical model

R is the product of the two diffraction efficiencies of the double pass through the acousto-optic modulator, the coupling back into the hollow core and the loss along the fiber ([modulators](../MODULATORS.md#the-acousto-optic-modulator)). R sets the Rabi frequencies of the probe and the F = 2 repumper relative to those of the forward beam. A larger forward power makes up for a smaller R in part, at the cost of more scattering from the dark state ([chapter 7](../../chapters/07_f1_interference/README.md#clock-state-light-shifts-and-scattering)). The configurations that separate the probe and the control before the fiber free the powers of the two beams ([Probe and control separated before the fiber](24_separated_probe_control.md)).

## Numerical protocol

The base is the model of Part IV. The search runs in the orbit-averaged model of [chapter 9](../../chapters/09_radial_motion/README.md) on a grid of R below the bound, with every other setting free. Each optimum is then checked with the quantum trajectories of [chapter 10](../../chapters/10_trajectories/README.md). At each R the chapter reports ⟨n⟩ after 10 ms and 1 − P₀, with the fraction lost and the optimal settings. The settings of the optimum at R = 0.5 are also evaluated at every R. Their difference from each optimum is the cost of an R below the design value. A search with R free gives the optimum without the bound and the backward power that it asks for. At R = 0.5 the code must reproduce the base.

## Experimental decision

Which R the double pass and the coupling back must deliver, and whether the gain beyond the bound is worth a configuration without back-reflection. The R at which ⟨n⟩ doubles sets the efficiency that the acousto-optic modulator and the coupling back must reach. The optimum without the bound is the target of the configurations without back-reflection, each priced on the [design page](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift). R itself follows from the power that returns through the fiber, with the transmission of the fiber measured.
