# 16. The measured guided mode

[← All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [Planned chapters](README.md)

**The question.** Every chapter places all the light in the fundamental mode of the core, of 1/e² radius w = 19 µm, while the photographs of the guided 1064 nm light at 96 to 97 percent transmission show a flat top on a hexagon ([README, Fig. 5](../README.md#apparatus)). How does the cloud cool in the measured profile, and how much of the result rests on the assumed mode?

**The physics.** The mode sets the depth, the trap frequencies and every Rabi frequency ([The guided mode](../docs/APPARATUS.md#the-guided-mode)), and in the cloud the variation of the light across the core sets the result ([chapter 8](../08_cloud/details/MODEL.md#the-dressed-states-across-the-core)). For a measured profile the local quantities become

```math
\frac{U(x, y)}{U} = \left[\frac{\omega_z(x, y)}{\omega_z}\right]^2 = p_t(x, y), \qquad \left[\frac{\Omega(x, y)}{\Omega}\right]^2 = p_{795}(x, y), \qquad (P1)
```

with p_t and p₇₉₅ the measured profiles of the lattice and of a cooling beam in the plane of the core, each relative to its maximum, and U, ω_z and Ω the values there. A flat top spreads the power over a larger area, so that the lattice is shallower at the same power and more uniform near the axis. The hexagon makes the radial potential depend on the azimuth, which breaks the conservation of angular momentum and makes the radial motion of chapters 9 and 10 planar. If several guided modes form the flat top, they beat along the fiber and the depth changes from site to site ([Known limitations](../docs/LIMITATIONS.md#what-no-chapter-includes)). In the fiber in the vacuum chamber, the best coupling usually gave a smaller mode, displaced by a few micrometers. The size of the guided 795 nm mode remains to be measured.

**The plan.** The base is the model completed in Part IV. The lattice takes the profile fitted to the photograph, scaled to the power of each beam, and the cooling beams the profile photographed at 795 nm with the same microscope. The orbits become planar, and the cloud and its cut are defined again. The search, from the optimum of the base, reports ⟨n⟩ after 10 ms, 1 − P₀, the fraction of atoms lost and the spread of ω_z across the cloud. With LP01 profiles the code must reproduce the base, the azimuthal average of the profile measures the weight of the hexagonal symmetry, and the two fits of Fig. 5 show how much the fitted form matters.

**What it will tell the experiment.** Whether the design holds for the light that the fiber guides, and how to set the launch. The first test is the axial trap frequency, by motional sideband spectroscopy at two lattice powers and two launch settings, with near-field images of both beams ([From prediction to measurement](../docs/MEASUREMENT.md)): a change of ω_z at equal delivered power tells the profiles apart. Both use the existing apparatus.
