# The apparatus and the guided mode

[← README](../README.md) · [Approximations](APPROXIMATIONS.md) · [Measurements](MEASUREMENT.md) · [Index](../INDEX.md)

## Optical lattice and atom loading

The lattice is the standing wave of two counter-propagating 1064 nm beams of <!--v:power-->500<!--/v--> mW each, with a 532 nm period. Each beam passes an acousto-optic modulator driven near <!--v:aom-->110<!--/v--> MHz. A small difference Δf between the two drive frequencies moves the lattice at λΔf/2. This makes the lattice an optical conveyor belt [1].

The atoms are cooled in a molasses about 3 to 4 mm across, <!--v:height-->7<!--/v--> mm above the fiber tip. The light at 780 nm of the magneto-optical trap and of the molasses comes from an all-fiber laser system [2]. The measured temperature of the molasses is about <!--v:T_mol-->4<!--/v--> µK. The atoms are loaded into the lattice there and carried by the moving lattice into the fiber. In the apparatus, trapping in the lattice is demonstrated. The transport into the hollow core is under test. An optical conveyor belt has carried cold atoms into a hollow-core fiber with an efficiency of about 40 percent [3].

Outside the fiber the lattice beams are Gaussian beams with their waist at the fiber tip. The waist is w₀ = <!--v:w0-->19<!--/v--> µm, the 1/e² radius of the guided mode. The Rayleigh length is z_R = πw₀²/λ = <!--v:zR-->1.07<!--/v--> mm. At the molasses the trap depth is about <!--v:depth_load-->10<!--/v--> µK. On the way into the fiber the axial trap frequency scales as 1/w and grows by the compression factor of the table. The radial one scales as 1/w² and grows by its square. Adiabatic compression conserves T/ω along each direction. The atoms would therefore arrive at the temperatures of the table.

| Quantity | Value |
|---|---|
| Beam radius at the molasses | <!--v:w_load-->126<!--/v--> µm, <!--v:compression-->6.6<!--/v--> times w₀ |
| Axial temperature on arrival | about <!--v:T_ax-->27<!--/v--> µK |
| Radial temperature on arrival | about <!--v:T_rad-->177<!--/v--> µK |

This scaling takes the trap inside the fiber as the Gaussian beam at its waist. Inside the fiber the lattice is the guided J₀² mode of the same 1/e² radius. Its radial curvature is smaller. With this mode inside and equal powers, the same compression gives about <!--v:T_ax_mode-->26<!--/v--> µK axially and <!--v:T_rad_mode-->153<!--/v--> µK radially (`loading` in [`core/trap.py`](../core/trap.py)). This shows the effect of the shape of the mode alone. Neither estimate includes a finite capture, the loss of the hottest atoms at the core or a transport that is not adiabatic.

The default initial temperature of every chapter is 200/30 µK (radial/axial). It is a default value of the model, since both estimates are uncertain. Chapters 1 to 7 also start from 100/15 and 400/60 µK.

[Fig. 2b of the README](../README.md#apparatus) draws the molasses above the fiber tip and the lattice beams along which the moving lattice is to carry the atoms into the core. It is to scale, with the same unit length on both axes. The opacity of the red light is proportional to the depth of the lattice integrated along the line of sight. Above the tip this depth falls as the inverse of the radius of the beams. On the axis the depth falls from about <!--v:depth_tip-->500<!--/v--> µK inside the fiber and at its tip to about <!--v:depth_load-->10<!--/v--> µK at the molasses. The lattice itself is too fine for this scale.

The zoom shows its depth 0.5 mm above the tip in a plane through the axis, with its heights stretched 4 times against its widths. It shows sheets of light 532 nm apart with a 1/e² radius of 21 µm, which hold the atoms. The two beams have equal power and share the mode of the fiber. They thus form a standing wave whose depth is sinusoidal along the axis and whose sheets follow the wavefronts of the beams. The sheets are bent toward the tip by r²/2R. This is 0.08 µm at the 1/e² radius for the radius of curvature R = 2.8 mm at that height.

In the fiber the trap frequencies, the Lamb–Dicke parameter and the occupations are those of the table.

| Quantity | Value |
|---|---|
| Axial trap frequency ω_z/2π | <!--v:omega_z-->301.2<!--/v--> kHz |
| Radial trap frequency ω_r/2π | <!--v:omega_r-->3.33<!--/v--> kHz |
| Axial Lamb–Dicke parameter η of a 795 nm photon | <!--v:eta-->0.110<!--/v--> |
| Axial ⟨n⟩ of a 30 µK cloud | <!--v:nbar_z-->1.7<!--/v--> |
| Radial quanta of a 200 µK cloud | about <!--v:nbar_r-->1252<!--/v--> |

The radial trap frequency is much lower than the axial one. It leaves the 200 µK cloud far from the Lamb–Dicke regime, which is much harder to reach radially. This study therefore cools the axial motion only. Our group is also studying radial cooling with the control beam in the LP11 and LP21 modes of the fiber. The low radial frequency is one of its challenges.

## The guided mode

Every chapter takes the lattice and the cooling light in the fundamental mode of the hollow core. The 1/e² radius is w = <!--v:w0-->19<!--/v--> µm and the intensity profile is J₀²(j₀₁r/a_c) for a circular hollow core of radius a_c [4]. The radius w sets a_c = <!--v:a_c-->26.1<!--/v--> µm. This exceeds the <!--v:r_in-->24.5<!--/v--> µm radius of the circle inscribed in the core, where the model places the wall on which atoms are lost. A profile that vanishes on the inscribed circle would have w = <!--v:w_in-->17.8<!--/v--> µm and a lattice <!--v:deeper-->13<!--/v--> percent deeper at the same power.

The fiber is an inhibited-coupling hollow-core photonic crystal fiber with a kagome-lattice cladding and a negative-curvature (hypocycloid) core contour [5]. The core guides many modes. The manufacturer gives an outer diameter of 316 µm and a hollow core of 49 µm across its inscribed circle, and my images of the end face agree with both.

<img src="../images/apparatus/fiber_face.png" alt="The fiber face, under my microscope and a second camera" width="760">

*__README, Fig. 5. The fiber face.__ (a) Guided 1064 nm light in the test fiber under my microscope. (b) The core under a second camera. (c) The core in LED light under my microscope.*

The light guided in the test fiber has a second-moment radius of 18.7 µm in my images, with a standard deviation of 0.8 µm over 31 frames. The mode of the model has 17.2 µm, for its 1/e² radius of 19 µm. The measured light is therefore about 9 percent wider, and its profiles are flatter than a Gaussian.

The fiber in the vacuum chamber is about 1.5 m long. One end lies in the vacuum chamber and the other outside it, horizontally. Coupling the 1064 nm light into its hollow core is not easy. At this core diameter the fiber guides many modes at 1064 nm. Modes guided in the glass around the core can transmit as much light or more. I designed and characterized the injection optics at both ends to excite a good mode in the core. The coupling at 1064 nm was reached a few months after the installation of the fiber. The transmission then first measured exceeded 50 percent. It degraded slowly, to about 20 percent six months later. This measurement includes the coupling, so it does not separate the loss along the fiber from the loss at its ends. Under operating conditions the most efficient coupling of nearly Gaussian modes was usually reached for a guided mode smaller than the fundamental one. This mode was displaced by a few micrometers from the axis.

While I designed and characterized the injection, I worked for a while with a 50 cm test fiber outside vacuum. It transmitted 96 to 97 percent of 1064 nm light coupled into a nearly Gaussian mode. The figures of the guided light on the README and on this page come from it. The light left the fiber with an intensity that was nearly flat over a wide part of the core. The table lists the instruments with which I aligned the coupling into the fiber in the vacuum chamber.

| Instrument | Role in the alignment |
|---|---|
| Horizontal microscope of about 40× magnification | It views the fiber in the vacuum chamber. I built it from two stages in 4f configuration, which keep the aberrations low |
| Mirror on the upper breadboard | It turns the collimated vertical beam horizontal. It is dichroic, so that the 795 nm cooling light can be sent into the fiber along the same path. A small fraction of the 1064 nm light passes it |
| Powermeter behind this mirror | It reads the transmitted 1064 nm power in real time during the alignment. Its reading is calibrated with the polarization optimized |

The trap depth, the axial and radial frequencies and every Rabi frequency follow from w. Chapters 8 to 10 show how strongly the cooling depends on the local intensity. The axial trap frequency tests the assumption ([Measurements](MEASUREMENT.md)). Fig. 2d of the README shows the end face under my microscope, with its dimensions and the 1/e² diameter of the mode that the model assumes. This image agrees well with an image of the cross section that the manufacturer of the fiber sent us.

## Guided-mode imaging

The guided light was photographed with an Allied Vision Manta G-419 NIR camera, with its automatic gain and exposure off. A reflecting surface in the imaging path superimposed straight interference fringes on the images of the guided light. The fringes multiply the image. The filter of [`tools/fringe_filter.py`](../tools/fringe_filter.py) therefore estimates them at each of their wave vectors and divides the image by them. It estimates each fringe from the image divided by its smooth envelope. The amplitude and the phase of each fringe vary slowly across the image.

Where a feature of the scene carries as much power beside a wave vector as at it, the filter removes nothing. Such features are a dust ring or the edge of the light. The error of the filter is measured on synthetic images with known fringes. It leaves an error of 0.5 to 1 percent of the peak there. On the photographs it lowers the fringe amplitude from 16 to 21 percent to 0.5 to 1.6 percent. Fig. 12 shows each image before and after the filter. The fringe frequencies removed from each image are stored beside the unfiltered one, in [`images/apparatus/unfiltered/`](../images/apparatus/unfiltered).

<p><img src="../images/apparatus/unfiltered/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, before the fringe filter" width="45%"> <img src="../images/apparatus/guided_mode_in_core.png" alt="1064 nm light guided in the hollow core, after the fringe filter" width="45%"></p>
<p><img src="../images/apparatus/unfiltered/guided_mode_closeup.jpg" alt="A closer image of the guided light, before the fringe filter" width="45%"> <img src="../images/apparatus/guided_mode_closeup.jpg" alt="A closer image of the guided light, after the fringe filter" width="45%"></p>

*__Fig. 12. The images of the guided light before and after the fringe filter.__ Left, the images as recorded. Right, the same images after the fringe filter. The top one is Fig. 5a of the README. Top, 1064 nm light guided in the core with the kagome region lit around it in the false colors of the camera. Bottom, a closer image of the guided light.*

## Transverse intensity profile

Figs. 6 and 7 of the README compare a photograph of the guided 1064 nm light with two models. It was taken <!--v:mode_photo-->with the laser at 6.5 W<!--/v--> in the 50 cm test fiber outside vacuum, at 96 to 97 percent transmission ([before and after the fringe filter](#guided-mode-imaging)). The powers of 6.5 and 10 W are those set on the laser, which it emits. The power in the fiber was much lower, so that the camera did not saturate without neutral-density filters after the fiber. The models are fitted by least squares to the image freed of its fringes. No pixel of either photograph is saturated. The fits take the counts of the camera as proportional to the intensity. One is a two-dimensional elliptical Gaussian. The other is a flat-topped regular hexagon with rounded corners whose edge falls as a logistic function, I = H/[1 + exp((d − r₀)/s)].

Here d is the inscribed radius of the rounded hexagon through the point. This hexagon is a regular hexagon whose corners are circular arcs of radius κd. Every line of constant intensity is thus the same rounded hexagon, scaled. The line at half the height has the inscribed radius r₀ and the corner radius ρ = κr₀. The value κ = 0 gives sharp corners and κ = 1 a disk. Seven parameters are free. They are the two coordinates of the center, the height H and the size r₀. The others are the edge width s, the orientation and κ.

The cuts run through the center of the hexagonal fit, along the directions of its vertices and of the midpoints of its sides. The cut panels show the sections of the two two-dimensional fits. The half-width h of each cut is taken at 1/e² of its own maximum.

| Quantity, laser at 6.5 W | Value |
|---|---|
| Inscribed radius r₀ | <!--v:mode_r0-->15.9<!--/v--> ± 0.5 µm |
| Edge width s | <!--v:mode_s-->2.5<!--/v--> ± 0.2 µm |
| Corner radius ρ | 11.7 ± 3.1 µm |
| Inscribed radius at 90 percent of the height | <!--v:mode_r90-->10.3<!--/v--> µm |
| Inscribed radius at 10 percent of the height | <!--v:mode_r10-->21.4<!--/v--> µm |
| Rms residual, hexagon with rounded corners | <!--v:mode_rms_f-->7.1<!--/v--> percent of the peak |
| Rms residual, hexagon with sharp corners | 7.4 percent |
| Rms residual, Gaussian | <!--v:mode_rms_g-->9.5<!--/v--> percent |
| Ratio of the mean half-widths, vertex to side | <!--v:mode_hratio-->1.05<!--/v--> |

The uncertainties are those of a jackknife. The photograph is fitted again with each of twelve equal sectors around the center left out in turn. The scale adds its own uncertainty. The corner radius is more than three times its uncertainty. The fit does not trade it against the other parameters. Its correlation with r₀ is 0.64 from the Jacobian of the fit. With the other parameters it is at most 0.12.

Fig. 7a of the README draws the rounded hexagons where the fit falls to 90 and 10 percent of its height. Their inscribed radii are in the table. Six cuts run through their center. V1 to V3 pass through opposite corners and S1 to S3 through the midpoints of opposite sides. Most of the residual of the fit is the uneven top of the light, which neither model describes. For a uniformly lit regular hexagon the ratio of the mean half-widths along the vertex and the side cuts is 2/√3 = 1.155, and for a circle it is 1.

The panels of the two figures show the following.

| Figure | Panels | Content |
|---|---|---|
| Fig. 6 of the README | (a) | The photograph freed of its interference fringes, in the false colors in which the camera saved it and in units of its peak. It is centered on the center of the hexagonal fit, over the largest square within the frame |
| Fig. 6 | (b) | Its lines of constant intensity at 0.1, 0.5 and 0.9 of the peak, beside those of the two fits |
| Fig. 6 | (c) | The photograph as a surface in the colors of (a) |
| Fig. 6 | (d), (e) | The fits by a two-dimensional Gaussian and by the rounded hexagon |
| Fig. 6 | (f), (g) | The photograph minus each fit, on one height and color scale |
| Fig. 7 of the README | (a) | The photograph with the rounded hexagons of the fit at 90 and 10 percent of its height and the six cuts |
| Fig. 7 | (b), (c) | The residuals of the Gaussian and of the hexagonal fit, in percent of the peak |
| Fig. 7 | (d) to (i) | The intensity along each cut with the sections of both fits, and under each the residuals of both |

The waist and the divergence of the beam of the 1064 nm fiber laser (IPG Photonics) change with its pump current, and so with its output power. I used this dependence to fine-tune the transmission of the test fiber. With the laser at 10 W the transmission of the same fiber was slightly lower, and the guided light is rounder at the top. Figs. 8 and 9 of the README show it in a photograph taken <!--v:mode10_photo-->with the laser at 10 W<!--/v-->. Its outer size is the same, the inscribed radius at 10 percent being <!--v:mode10_r10-->21.2<!--/v--> µm against <!--v:mode_r10-->21.4<!--/v--> µm. Its flat top is narrower, <!--v:mode10_r90-->8.7<!--/v--> µm at 90 percent against <!--v:mode_r90-->10.3<!--/v--> µm.

| Quantity, laser at 10 W | Value |
|---|---|
| Inscribed radius r₀ | <!--v:mode10_r0-->15.0<!--/v--> ± 0.5 µm |
| Edge width s | <!--v:mode10_s-->2.8<!--/v--> ± 0.2 µm |
| Corner radius ρ | 11.5 ± 3.4 µm |
| Rms residual, hexagon with rounded corners | <!--v:mode10_rms_f-->5.7<!--/v--> percent of the peak |
| Rms residual, hexagon with sharp corners | 6.0 percent |
| Rms residual, Gaussian | <!--v:mode10_rms_g-->7.4<!--/v--> percent |
| Ratio of the half-widths | <!--v:mode10_hratio-->1.05<!--/v--> |

The corners have the same radius as with the laser at 6.5 W within the uncertainty. This photograph has a coarser scale than the other, so part of the softer edge may come from the imaging. The scales of both are 2.4 to 2.5 percent uncertain. They come from the fiber itself. The reference is either the circle inscribed in the core (49 µm across) or the period of the kagome lattice.

[`tools/fiber_figures.py`](../tools/fiber_figures.py) prepares the data of a photograph, fits it and draws its figures. Its widths files hold every fitted parameter with its uncertainty and the correlations of the hexagonal fit. Its self-test checks the fits on synthetic images. The repository stores the prepared crops in [`images/apparatus/profiles/data/`](../images/apparatus/profiles/data), from which `profile` repeats every fit and figure. The step `prepare` cuts these crops from the full photographs and the analysis of their fringes. It needs files that the repository does not store.

## Independent imaging of the test fiber

A FLIR Blackfly S camera of 720 × 540 pixels imaged the core of the 50 cm test fiber at a higher magnification. The 1064 nm light was guided in the core. LED light coupled into the far end of the fiber at about 20° lit the kagome region around it. The interference fringes of the image form a two-dimensional grid of three wave vectors. These stand out of the spectrum of the image only within the core, where the coherent light is. The processing has three steps.

| Step | Operation | Result |
|---|---|---|
| Fringes | The fringe filter removes them within the core, with a further pass at what still stands out beside them, until no wave vector stands five times above the local level of the spectrum | The strongest, 24 times above that level before, stands 4.9 times above it and the others 1.7 to 2.3 times. Away from the core no wave vector stands more than 3.1 times above it |
| Noise | An edge-preserving (bilateral) filter averages each pixel with its neighbors within 2 pixels, weighted by their distance and by how little their levels differ from its own in units of the noise | The noise falls from 1.3 to 0.85 camera counts, and 91 to 96 percent of the contrast of the rings that the dust specks draw remains |
| Illumination | A plane fitted to the logarithm of the intensity outside the core is divided out | The brightness of the walls is even to 13 percent across the frame instead of 23 percent |

The contrast is then stretched linearly between the 0.5th and the 99.9th percentiles ([`tools/fiber_figures.py`](../tools/fiber_figures.py) `test-fiber`). The dust specks on the optics and their rings stay. The scale comes from the circle through the six nearest apices of the core contour (49 µm across), as in Fig. 5c of the README. Each step is recorded with its numbers in [`images/apparatus/unfiltered/`](../images/apparatus/unfiltered). Fig. 5b of the README shows the processed image over the widest crop centered on the core. It uses false colors through a tone curve that lifts the dark kagome cells, with a color bar in camera counts.

![The core of the test fiber under a second camera, as recorded and processed](../images/apparatus/test_fiber_core_flir_figure.png)

*__Fig. 13. The core of the test fiber with the guided 1064 nm light.__ (a) As recorded. (b) With the fringes removed within the core, the noise reduced, the illumination flattened and the contrast stretched. The light in the core is the guided 1064 nm light. The light in the kagome cells around it is the LED light coupled into the far end at about 20°.*

## References

1. D. Schrader, S. Kuhr, W. Alt, M. Müller, V. Gomer, and D. Meschede, Appl. Phys. B **73**, 819 (2001).
2. M. Marchesini, M. Dondi, L. Rossi, G. Bolognini, M. Prevedelli, and F. Minardi, Opt. Continuum **3**, 1868 (2024).
3. M. Langbecker, R. Wirtz, F. Knoch, M. Noaman, T. Speck, and P. Windpassinger, New J. Phys. **20**, 083038 (2018).
4. E. A. J. Marcatili and R. A. Schmeltzer, Bell Syst. Tech. J. **43**, 1783 (1964).
5. B. Debord, M. Alharbi, T. Bradley, C. Fourcade-Dutin, Y. Y. Wang, L. Vincetti, F. Gérôme, and F. Benabid, Opt. Express **21**, 28597 (2013).
