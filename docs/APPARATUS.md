# The apparatus and the guided mode

[← README](../README.md) · [Approximations](APPROXIMATIONS.md) · [From prediction to measurement](MEASUREMENT.md) · [Index](../INDEX.md)

## The lattice and the loading

The lattice is the standing wave of two counter-propagating 1064 nm beams of <!--v:power-->500<!--/v--> mW each, with a 532 nm period. Each beam passes an acousto-optic modulator driven near <!--v:aom-->110<!--/v--> MHz. A small difference Δf between the two drive frequencies moves the lattice at λΔf/2, which makes it an optical conveyor belt. In the loading sequence the model assumes, the atoms are cooled in a molasses to <!--v:T_mol-->4<!--/v--> µK, <!--v:height-->7<!--/v--> mm above the fiber tip, loaded into the lattice there, and carried by the moving lattice into the fiber. In the apparatus, trapping in the lattice is demonstrated, and the transport into the hollow core is under test.

Outside the fiber the lattice beams are Gaussian beams with their waist at the fiber tip, w₀ = <!--v:w0-->19<!--/v--> µm, the 1/e² radius of the guided mode. With the Rayleigh length z_R = πw₀²/λ = <!--v:zR-->1.07<!--/v--> mm, the beam radius at the molasses is <!--v:w_load-->126<!--/v--> µm, <!--v:compression-->6.6<!--/v--> times w₀, and the trap depth there is <!--v:depth_load-->12<!--/v--> µK. On the way into the fiber the axial trap frequency, which scales as 1/w, grows by this factor, and the radial one, which scales as 1/w², by its square. Adiabatic compression conserves T/ω along each direction, so the atoms would arrive at about <!--v:T_ax-->27<!--/v--> µK axially and <!--v:T_rad-->177<!--/v--> µK radially. The default initial temperature of every chapter, 200/30 µK (radial/axial), is a model input chosen to describe this estimated cloud.

In the fiber, ω_z/2π = <!--v:omega_z-->301.2<!--/v--> kHz and ω_r/2π = <!--v:omega_r-->3.33<!--/v--> kHz. Along the axis the Lamb–Dicke parameter of a 795 nm photon is η = <!--v:eta-->0.110<!--/v-->, and a 30 µK cloud has ⟨n⟩ = <!--v:nbar_z-->1.7<!--/v-->. Radially, a 200 µK cloud occupies about <!--v:nbar_r-->1252<!--/v--> quanta of the much weaker confinement, far from the Lamb–Dicke regime. This study therefore cools the axial motion only. Radial cooling with the LP11 and LP21 fiber modes is under study in our group.

## The guided mode

**The guided mode is the strongest assumption.** Every chapter takes the lattice and the cooling light in the fundamental mode of the hollow core, with the 1/e² radius w = <!--v:w0-->19<!--/v--> µm and the intensity profile J₀²(j₀₁r/a_c) of the fundamental mode of a circular hollow core of radius a_c. The radius w sets a_c = <!--v:a_c-->26.1<!--/v--> µm, beyond the <!--v:r_in-->24.5<!--/v--> µm radius of the circle inscribed in the core, where the model places the wall on which atoms are lost. A profile that vanishes on the inscribed circle would have w = <!--v:w_in-->17.8<!--/v--> µm and a lattice <!--v:deeper-->13<!--/v--> percent deeper at the same power. The fiber is an inhibited-coupling hollow-core photonic crystal fiber with a kagome-lattice cladding and a negative-curvature (hypocycloid) core contour [1]: the circle inscribed in the core is 49 µm in diameter, the kagome region 122 µm and the cladding 316 µm, and the core guides many modes. In a 50 cm test fiber outside vacuum, 1064 nm light coupled into a nearly Gaussian mode with a transmission of 96 to 97 percent left the fiber with an intensity that was nearly flat over a wide part of the core. In the fiber that holds the atoms, under operating conditions, the most efficient coupling of nearly Gaussian modes was usually reached for a guided mode smaller than the fundamental one and displaced by a few micrometers from the axis. The trap depth, the axial and radial frequencies and every Rabi frequency follow from w, and chapters 8 to 10 show how strongly the cooling depends on the local intensity. The axial trap frequency tests the assumption ([From prediction to measurement](MEASUREMENT.md)).

## The images of the guided light

A reflecting surface in the imaging path superimposed straight interference fringes on the images of the guided light. A two-dimensional Fourier notch filter suppresses them ([`tools/fringe_filter.py`](../tools/fringe_filter.py)), and Fig. 8 shows each image before and after it. The fringe frequencies removed from each image are stored beside the unfiltered one, in [`images/apparatus/unfiltered/`](../images/apparatus/unfiltered/).

<p><img src="../images/apparatus/unfiltered/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, before the fringe filter" width="45%"> <img src="../images/apparatus/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, after the fringe filter" width="45%"></p>
<p><img src="../images/apparatus/unfiltered/guided_mode_closeup.jpg" alt="A closer image of the guided light, before the fringe filter" width="45%"> <img src="../images/apparatus/guided_mode_closeup.jpg" alt="A closer image of the guided light, after the fringe filter" width="45%"></p>

*__Fig. 8. The images of the guided light before and after the fringe filter.__ Left, the images as recorded. Right, the same images after the notch filter, as Fig. 5 of the README shows them. Top, 1064 nm light guided in the core with the kagome region lit around it, in the false colors of the camera. Bottom, a closer image of the guided light. Images: M. Dondi.*

## References

1. B. Debord, M. Alharbi, T. Bradley, C. Fourcade-Dutin, Y. Y. Wang, L. Vincetti, F. Gérôme, and F. Benabid, Opt. Express **21**, 28597 (2013).
