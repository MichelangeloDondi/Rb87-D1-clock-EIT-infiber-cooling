# The apparatus and the guided mode

[← README](../README.md) · [Limitations](LIMITATIONS.md) · [The measurement](MEASUREMENT.md) · [Index](INDEX.md)

## Optical lattice and atom loading

The lattice is the standing wave of two counter-propagating 1064 nm beams of <!--v:power-->500<!--/v--> mW each, with a 532 nm period. Each beam passes an acousto-optic modulator driven near <!--v:aom-->110<!--/v--> MHz. A small difference Δf between the two drive frequencies moves the lattice at λΔf/2. This makes the lattice an optical conveyor belt [1].

The atoms are cooled in a molasses about 3 to 4 mm across, <!--v:height-->7<!--/v--> mm above the fiber tip. The light at 780 nm of the magneto-optical trap and of the molasses comes from an all-fiber laser system [2]. The measured temperature of the molasses is about <!--v:T_mol-->4<!--/v--> µK. The atoms are loaded into the lattice there and carried by the moving lattice into the fiber. In the apparatus, trapping in the lattice is demonstrated. The transport into the hollow core is under test. Moving lattices have carried ⁸⁸Sr atoms [6] and rubidium atoms into hollow-core fibers, the latter with an efficiency of about 40 percent [3].

![The depth and the radius of the lattice beams and the temperatures of the atoms against the height above the fiber tip](../images/loading.png)

*__Fig. 1. The loading by the moving lattice.__ (a) The depth of the lattice and the 1/e² radius of its beams against the height above the fiber tip. (b) The radial and the axial temperature of an adiabatic compression from the molasses at <!--v:height-->7<!--/v--> mm. The circles give the temperatures in the guided mode at equal power, and the diamonds the default initial temperature of the model.*

Outside the fiber the lattice beams are Gaussian beams with their waist at the fiber tip, w₀ = <!--v:w0-->19<!--/v--> µm, the 1/e² radius of the guided mode. Their Rayleigh length is <!--v:zR-->1.07<!--/v--> mm. At the molasses their radius is <!--v:w_load-->126<!--/v--> µm and the depth about <!--v:depth_load-->10<!--/v--> µK. On the way into the fiber the axial trap frequency grows as 1/w and the radial one as 1/w². Adiabatic compression conserves T/ω along each direction, so that the temperatures grow as

```math
\frac{T_z}{T_\mathrm{mol}} = \frac{w}{w_0}, \qquad \frac{T_r}{T_\mathrm{mol}} = \left(\frac{w}{w_0}\right)^{2}. \qquad (1)
```

With w the radius at the molasses the atoms would arrive at about <!--v:T_ax-->27<!--/v--> µK axially and <!--v:T_rad-->177<!--/v--> µK radially (Fig. 1b).

Inside the fiber the lattice is the guided J₀² mode of the same radius, whose radial curvature is smaller. The same compression then gives about <!--v:T_ax_mode-->26<!--/v--> µK axially and <!--v:T_rad_mode-->153<!--/v--> µK radially (`loading` in [`core/trap.py`](../core/trap.py)). Neither estimate includes the finite depth of the lattice at the molasses, which captures only the atoms of lowest energy. The trajectories of [chapter 20](../chapters/20_transport/README.md) include it and give about <!--v:tr_r-->100<!--/v--> µK radially and <!--v:tr_z-->17<!--/v--> µK axially. The chapters start from 200/30 µK (radial/axial) by default, and chapters 1 to 7 also from 100/15 and 400/60 µK.

[Fig. 2b of the README](../README.md#the-apparatus) draws the molasses, the fiber tip and the lattice beams to scale.

In the fiber the axial trap frequency is ω_z/2π = <!--v:omega_z-->301.2<!--/v--> kHz and the radial one ω_r/2π = <!--v:omega_r-->3.33<!--/v--> kHz. The Lamb–Dicke parameter of a 795 nm photon along the axis is η = <!--v:eta-->0.110<!--/v-->. A cloud at 200/30 µK holds ⟨n⟩ = <!--v:nbar_z-->1.7<!--/v--> axial quanta and about <!--v:nbar_r-->1252<!--/v--> radial ones. Radially it is far from the Lamb–Dicke regime, and this study cools the axial motion only. Our group is also studying radial cooling with the control beam in the LP11 and LP21 modes of the fiber. The low radial frequency makes this cooling difficult.

## The guided mode

Every chapter takes the lattice and the cooling light in the fundamental mode of the hollow core. The 1/e² radius is w = <!--v:w0-->19<!--/v--> µm and the intensity profile is J₀²(j₀₁r/a_c) for a circular hollow core of radius a_c [4]. The radius w sets a_c = <!--v:a_c-->26.1<!--/v--> µm. This exceeds the <!--v:r_in-->24.5<!--/v--> µm radius of the circle inscribed in the core, where the model places the wall on which atoms are lost. A profile that vanishes on the inscribed circle would have w = <!--v:w_in-->17.8<!--/v--> µm and a lattice <!--v:deeper-->13<!--/v--> percent deeper at the same power.

The fiber is an inhibited-coupling hollow-core photonic crystal fiber with a kagome-lattice cladding and a negative-curvature (hypocycloid) core contour [5]. The core guides many modes. The manufacturer gives an outer diameter of 316 µm and a hollow core of 49 µm across its inscribed circle, and my images of the end face agree with both.

<img src="../images/apparatus/fiber_face.png" alt="The fiber face, under my microscope and a second camera" width="760">

*__Fig. 2. The fiber face.__ (a) Guided 1064 nm light in the test fiber under my microscope. (b) The core under a second camera. (c) The core in LED light under my microscope.*

The light guided in the test fiber has a second-moment radius of 18.7 µm in my images, with a standard deviation of 0.8 µm over 31 frames. The mode of the model has 17.2 µm, for its 1/e² radius of 19 µm. The measured light is therefore about 9 percent wider, and its profiles are flatter than a Gaussian.

The fiber in the vacuum chamber is about 1.5 m long, with one end outside the chamber. At this core diameter the fiber guides many modes at 1064 nm, and the glass around the core can transmit as much light or more. I designed and characterized the injection optics at both ends to excite a good mode in the core. A few months after the installation the transmission first measured at 1064 nm exceeded 50 percent. It degraded slowly, to about 20 percent six months later. This measurement includes the coupling, so it does not separate the loss along the fiber from the loss at its ends. The most efficient coupling was usually reached for a mode smaller than the fundamental one and displaced by a few micrometers from the axis.

While I designed the injection, I worked with a 50 cm test fiber outside vacuum. Of the 1064 nm light sent to it 96 to 97 percent came out, in a mode with a nearly flat hexagonal profile. The figures of the guided light on this page come from it.

Three instruments serve the alignment of the fiber in the vacuum chamber. A horizontal microscope of about 40× magnification views the fiber. I built it from two stages in 4f configuration, which keep the aberrations low. A dichroic mirror on the upper breadboard turns the collimated vertical beam horizontal and lets the cooling light enter along the same path. A powermeter behind this mirror measures the transmitted 1064 nm power in real time.

The trap depth, the trap frequencies and every Rabi frequency follow from w. The axial trap frequency tests the assumption ([Measurements](MEASUREMENT.md)).

## Guided-mode imaging

<p><img src="../images/apparatus/unfiltered/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, before the fringe filter" width="45%"> <img src="../images/apparatus/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, after the fringe filter" width="45%"></p>
<p><img src="../images/apparatus/unfiltered/guided_mode_closeup.jpg" alt="A closer image of the guided light, before the fringe filter" width="45%"> <img src="../images/apparatus/guided_mode_closeup.jpg" alt="A closer image of the guided light, after the fringe filter" width="45%"></p>

*__Fig. 3. The images of the guided light before and after the fringe filter.__ Left, the images as recorded. Right, the same images after the fringe filter. The top one is Fig. 2a. Top, 1064 nm light guided in the core with the kagome region lit around it in the false colors of the camera. Bottom, a closer image of the guided light.*

The guided light was photographed with an Allied Vision Manta G-419 NIR camera, with its automatic gain and exposure off. A reflecting surface in the imaging path superimposed straight interference fringes on the images of the guided light. The fringes multiply the image. The filter of [`tools/fringe_filter.py`](../tools/fringe_filter.py) therefore estimates them at each of their wave vectors and divides the image by them. It estimates each fringe from the image divided by its smooth envelope. The amplitude and the phase of each fringe vary slowly across the image.

Where a feature of the scene carries as much power beside a wave vector as at it, the filter removes no part of it. Such features are a dust ring or the edge of the light. The error of the filter is measured on synthetic images with known fringes. It leaves an error of 0.5 to 1 percent of the peak there. On the photographs it lowers the fringe amplitude from 16 to 21 percent to 0.5 to 1.6 percent. Fig. 3 shows each image before and after the filter. The fringe frequencies removed from each image are stored beside the unfiltered one, in [`images/apparatus/unfiltered/`](../images/apparatus/unfiltered).

## Transverse intensity profile

![The fitted intensity against the distance from the axis for both powers of the laser, and the rms residual of three models](../images/mode.png)

*__Fig. 4. The guided light against the mode of the model.__ (a) The fitted profile of two photographs of the guided 1064 nm light, against the inscribed radius of the rounded hexagon, with the uncertainty of the fit (bands). The dotted line is the J₀² mode of the model. (b) The rms residual of each photograph against a Gaussian and against flat-topped hexagons with sharp and with rounded corners.*

The two photographs show the 50 cm test fiber outside vacuum at 96 to 97 percent transmission, <!--v:mode_photo-->with the laser at 6.5 W<!--/v--> and <!--v:mode10_photo-->with the laser at 10 W<!--/v-->. The powers are those that the laser emits. The power in the fiber was much lower, and no pixel is saturated. The fits compare a two-dimensional elliptical Gaussian with a flat-topped hexagon whose edge falls as a logistic function,

```math
I(d) = \frac{H}{1 + e^{(d - r_0)/s}}. \qquad (2)
```

Here d is the inscribed radius of the hexagon through the point. Its corners are circular arcs of radius κd, with κ = 0 for sharp corners and κ = 1 for a disk. The fit has seven free parameters. Besides H, r₀ and s they are κ, the orientation and the two coordinates of the center. The uncertainties are those of a jackknife, in which each of twelve equal sectors around the center is left out in turn.

The rounded hexagon fits best (Fig. 4b). With the laser at 6.5 W the inscribed radius at half the height is r₀ = <!--v:mode_r0-->15.9<!--/v--> ± 0.5 µm, the edge width s = <!--v:mode_s-->2.5<!--/v--> ± 0.2 µm and the corner radius 11.7 ± 3.1 µm. The light falls to 90 percent of its height at <!--v:mode_r90-->10.3<!--/v--> µm and to 10 percent at <!--v:mode_r10-->21.4<!--/v--> µm. Most of the residual, <!--v:mode_rms_f-->7.1<!--/v--> percent of the peak against <!--v:mode_rms_g-->9.5<!--/v--> percent for the Gaussian, is the uneven top of the light. The half-widths along the vertices and the sides differ by a factor of <!--v:mode_hratio-->1.05<!--/v-->, against 1.155 for a uniformly lit hexagon.

No single mode of the core has a flat top. The fundamental mode with a part of the power in LP₀₂ reproduces both photographs, with at least <!--v:md_high-->1.3<!--/v--> percent at 6.5 W and <!--v:md_low-->0.8<!--/v--> percent at 10 W ([chapter 19](../chapters/19_guided_mode/README.md#two-modes-in-the-core)). The two modes beat, so that the same light is peaked a millimeter further.

The waist and the divergence of the beam of the 1064 nm fiber laser (IPG Photonics) change with its pump current, and so with its output power. With the laser at 10 W the transmission was slightly lower. The light keeps its outer size, <!--v:mode10_r10-->21.2<!--/v--> µm at 10 percent, and its flat top narrows to <!--v:mode10_r90-->8.7<!--/v--> µm at 90 percent. The fit gives r₀ = <!--v:mode10_r0-->15.0<!--/v--> ± 0.5 µm, s = <!--v:mode10_s-->2.8<!--/v--> ± 0.2 µm and a corner radius of 11.5 ± 3.4 µm, with half-widths in the ratio <!--v:mode10_hratio-->1.05<!--/v-->. The residual is <!--v:mode10_rms_f-->5.7<!--/v--> percent, compared with <!--v:mode10_rms_g-->7.4<!--/v--> percent for the Gaussian. Its scale is coarser, so that the imaging may soften its edge.

The scales come from the inscribed circle of the core (49 µm) or from the kagome period and hold within 2.5 percent. Figs. 7 to 10 show both photographs with their fits. [`tools/fiber_figures.py`](../tools/fiber_figures.py) fits and draws them from the crops in [`images/apparatus/profiles/data/`](../images/apparatus/profiles/data). The full photographs are not in the repository.

## Independent imaging of the test fiber

![The core of the test fiber under a second camera, as recorded and processed](../images/apparatus/test_fiber_core_flir_figure.png)

*__Fig. 5. The core of the test fiber with the guided 1064 nm light.__ (a) As recorded. (b) With the fringes removed within the core, the noise reduced, the illumination flattened and the contrast stretched. The light in the core is the guided 1064 nm light. The light in the kagome cells around it is the LED light coupled into the far end at about 20°.*

A FLIR Blackfly S camera of 720 × 540 pixels imaged the core of the 50 cm test fiber at a higher magnification. The 1064 nm light was guided in the core. LED light coupled into the far end of the fiber at about 20° lit the kagome region around it. The interference fringes of the image form a two-dimensional grid of three wave vectors. These rise above the spectrum of the image only within the core, where the coherent light is.

The processing has three steps. The fringe filter removes the fringes within the core until no wave vector lies five times above the local level of the spectrum. The strongest one was 24 times above it before. An edge-preserving (bilateral) filter then averages each pixel with similar neighbors within 2 pixels, which lowers the noise from 1.3 to 0.85 camera counts. Last, a plane fitted to the logarithm of the intensity outside the core is divided out. The brightness of the walls then varies by 13 percent across the frame, compared with 23 percent before.

The contrast is then stretched linearly between the 0.5th and the 99.9th percentiles ([`tools/fiber_figures.py`](../tools/fiber_figures.py) `test-fiber`). The scale comes from the circle through the six nearest apices of the core contour (49 µm across), as in Fig. 2c. Fig. 2b shows the processed image over the widest crop centered on the core. Its false colors lift the dark kagome cells.

## Photographs of the trap and of the guided light

![The magneto-optical trap through a viewport of the vacuum chamber](../images/apparatus/mot_chamber_viewport.jpg)

*__Fig. 6. The magneto-optical trap, through a viewport of the vacuum chamber.__ The thin straight line is a resonant 780 nm beam focused on the trap. It marked the axis on which the photodiode that monitors the trap and its collection lens were aligned.*

Figs. 7 to 10 show the two photographs of the [transverse profile](#transverse-intensity-profile) with their fits, in three dimensions and along six cuts.

<details>
<summary><b>The guided light with the laser at 6.5 W and at 10 W (Figs. 7 to 10)</b></summary>

![The guided 1064 nm light, against a Gaussian and a rounded hexagonal mode, with the residuals of both fits](../images/apparatus/profiles/6.5W__20_3d.png)

*__Fig. 7. The guided 1064 nm light at 96 to 97 percent transmission, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ The photograph (a to c), the two fits (d and e) and their residuals (f and g).*

![The profile of the guided light along six cuts, with the laser at 6.5 W](../images/apparatus/profiles/6.5W__20.png)

*__Fig. 8. The guided light along six cuts, with the laser at 6.5 W.__ (a) The fitted hexagons and the cuts. (b to i) The residuals and the intensity along each cut.*

![The guided light with the laser at 10 W, in three dimensions](../images/apparatus/profiles/10W__3_3d.png)

*__Fig. 9. The guided light with the laser at 10 W, against a Gaussian and a flat-topped hexagonal mode with rounded corners.__ As Fig. 7.*

![The profile of the guided light along six cuts, with the laser at 10 W](../images/apparatus/profiles/10W__3.png)

*__Fig. 10. The guided light along six cuts, with the laser at 10 W.__ As Fig. 8.*

</details>

## References

1. D. Schrader, S. Kuhr, W. Alt, M. Müller, V. Gomer, and D. Meschede, Appl. Phys. B **73**, 819 (2001).
2. M. Marchesini, M. Dondi, L. Rossi, G. Bolognini, M. Prevedelli, and F. Minardi, Opt. Continuum **3**, 1868 (2024).
3. M. Langbecker, R. Wirtz, F. Knoch, M. Noaman, T. Speck, and P. Windpassinger, New J. Phys. **20**, 083038 (2018).
4. E. A. J. Marcatili and R. A. Schmeltzer, Bell Syst. Tech. J. **43**, 1783 (1964).
5. B. Debord, M. Alharbi, T. Bradley, C. Fourcade-Dutin, Y. Y. Wang, L. Vincetti, F. Gérôme, and F. Benabid, Opt. Express **21**, 28597 (2013).
6. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
