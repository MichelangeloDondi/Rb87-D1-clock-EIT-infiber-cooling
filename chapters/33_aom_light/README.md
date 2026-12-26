# 33. Light from acousto-optic modulators alone

<!-- begin nav -->
[← 32. Light with free tones](../32_free_tones/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [34. Two and three cooling channels →](../34_cooling_channels/README.md)
<!-- end nav -->

The free tones of [chapter 32](../32_free_tones/README.md) cool the clock pair of the D2 line to ⟨n⟩ = <!--v:n_clock-->0.012<!--/v-->. They need a separate beam for each tone and light on both ground levels. These levels lie <!--v:split_87-->6.83<!--/v--> GHz apart in ⁸⁷Rb and <!--v:split_85-->3.04<!--/v--> GHz in ⁸⁵Rb. An acousto-optic modulator (AOM) deflects each order into a direction of its own.

This chapter makes the four tones from one 780 nm laser of <!--v:laser_mW-->20<!--/v--> mW with AOMs alone, <!--v:mods_85-->five<!--/v--> for ⁸⁵Rb and <!--v:mods_87-->six<!--/v--> for ⁸⁷Rb. No light has to return through the fiber, and no ratio ties the powers of the tones.

## The reference line and the two arms

![The absorption of a rubidium cell with the laser and its upper arm, and the signal near the lines of each ground level with the arms and the four tones](images/fig1_arms.png)

*__Fig. 33.1. The frequency plan__ on the D2 line. (a) The computed absorption of a cell with natural rubidium, with the laser (diamonds) of each isotope and its shift to the upper arm. (b) to (e) The signal of the pump beam near the lines of each ground level. The numbers name the lines by F′, and the peaks between two lines are their crossover resonances. An arrow is the shift by the AOM of a tone, for the stretched pair of ⁸⁵Rb and the clock pair of ⁸⁷Rb.*

The laser is locked to a line of a vapor cell. This line needs a strong signal, which Fig. 33.1 gives for a pump beam at the saturation intensity. The transition F = 2 → F′ = 1 of ⁸⁷Rb reaches <!--v:weak_line-->1<!--/v--> percent of the strongest signal. Above <!--v:least-->20<!--/v--> percent lie <!--v:candidates-->12<!--/v--> lines and crossover resonances of both isotopes, which can hold a laser.

For each of them the search goes through every plan of AOMs that reaches the four tones ([Appendix A](APPENDIX.md#a-the-choice-of-the-reference)). One plan takes the fewest AOMs for each isotope. Its laser stands at the closed transition F = 3 → F′ = 4 of ⁸⁵Rb or F = 2 → F′ = 3 of ⁸⁷Rb. Modulation transfer spectroscopy locks lasers to these two transitions [1].

The light of the laser is the lower arm, from which common AOMs make the control and the repumper. A part of it passes N times through AOMs in the gigahertz range at the drive frequency f and becomes the upper arm for the probe and the pump,

```math
\nu_\mathrm{u} = \nu_\mathrm{L} + N f. \qquad (33.1)
```

For ⁸⁵Rb two passes at <!--v:giga_85-->1.51<!--/v--> GHz bridge the ground splitting, as published for rubidium [2]. For ⁸⁷Rb four passes at <!--v:giga_87-->1.56<!--/v--> GHz do the same with two such AOMs. The tones then take drives between <!--v:drive_low-->79<!--/v--> and <!--v:drive_high-->225<!--/v--> MHz, which common AOMs reach ([Appendix B](APPENDIX.md#b-the-drives)). Both pairs of ⁸⁷Rb use the same <!--v:mods_87-->six<!--/v--> AOMs at other drives.

The plan follows a change of the lattice. The lines of the trapped atoms lie <!--v:line_shift-->29<!--/v--> MHz above those of the free ones and move in proportion to the depth. Every tone can move by <!--v:margin-->8<!--/v--> MHz within the range of its AOM, enough for a change of the depth by <!--v:depth_margin-->25<!--/v--> percent.

## From the laser to the fiber

![The path of the light from the laser through the modulators to the two ends of the fiber](images/fig2_layout.png)

*__Fig. 33.2. The path of the light,__ not to scale. Fiber couplers combine the tones for each end of the hollow-core fiber. The colors are those of the level schemes, and dashed lines run along −z.*

The last AOM of each tone sets its frequency and its power and switches it. The tones then travel in polarization-maintaining fibers (Fig. 33.2). A coupler combines the control and the pump for one end of the hollow-core fiber, and another one the probe and the repumper for the other end. A further tone takes one AOM and one input of a coupler.

The undiffracted light and the other orders leave each AOM at another angle, so that the fiber behind it takes one order alone.

## Efficiency and power

![The efficiency of published modulators against the shift, and the power of every tone in the fiber](images/fig3_power.png)

*__Fig. 33.3. The power.__ (a) The light left after the passes of published setups at gigahertz drives [2] (filled square) and at common drives [3 to 5] (circles). The open square is that expected from four passes near 1.6 GHz. The vertical lines mark the shift of each upper arm. (b) The power in the hollow-core fiber that each tone needs (filled) and can have (open).*

An AOM at 1.5 GHz shifted light of 795 nm by 3 GHz in two passes, with 5 percent of it left [2]. More light is left after many passes at common drives. Eight passes gave 2.8 GHz with more than 20 percent [3], and twelve passes 4.2 GHz with 11 percent [4]. Every pass is one more alignment, and here the light is no concern.

With the efficiency of ref. [2] the upper arm keeps <!--v:left_85-->5.0<!--/v--> percent of its light for ⁸⁵Rb and <!--v:left_87-->0.25<!--/v--> percent for ⁸⁷Rb. This arm serves the two weak tones, whose larger one needs <!--v:need_weak-->0.64<!--/v--> nW. It can have <!--v:have_weak_85-->44<!--/v--> µW for ⁸⁵Rb and <!--v:have_weak_87-->2.2<!--/v--> µW for ⁸⁷Rb.

The control needs up to <!--v:need-->0.098<!--/v--> µW and does not pass the gigahertz AOM. Behind the splittings, a coupler with one output in use and two injections of 70 percent it can have <!--v:have_strong-->1.0<!--/v--> mW. Every tone thus keeps a reserve of a factor of <!--v:reserve-->3000<!--/v--> or more (Fig. 33.3b).

## Noise

Each pass of an AOM adds the phase of its drive. A drive with the phase noise S_k that acts in N_k passes enters the phase between the probe and the control as

```math
S_\varphi(f) = \sum_k N_k^2 S_k(f). \qquad (33.2)
```

This is <!--v:noise_85-->8<!--/v--> dB above one synthesizer for ⁸⁵Rb and <!--v:noise_87-->13<!--/v--> dB for ⁸⁷Rb. The atoms feel it <!--v:bright-->0.33<!--/v--> MHz from the carrier, where the bright state lies. A synthesizer of −130 dBc/Hz there makes an atom of ⁸⁷Rb scatter <!--v:scatter_87-->0.060<!--/v--> photons per second, and one of −110 dBc/Hz <!--v:scatter_poor-->6.0<!--/v--> ([Appendix C](APPENDIX.md#c-the-noise-of-the-drives)). It scatters <!--v:photons-->30<!--/v--> from the cooling light in 10 ms, so that common synthesizers are good enough.

The light behind a gigahertz AOM also carries the amplitude noise of its drive, unless the amplifier runs in saturation [6]. The noise of the laser is common to all tones up to the difference of their paths. The drift of these paths is slower than the dark state can feel ([chapter 32](../32_free_tones/README.md#the-power-of-each-tone)).

## Light of the laser in the fiber

The laser stands near the closed transition of the trapped atoms, so that its own light has to stay out of the fiber. With <!--v:share-->0.1<!--/v--> percent of the power of the control the estimate of ⟨n⟩ rises by <!--v:leak3_low-->12<!--/v--> to <!--v:leak3_high-->40<!--/v--> percent, and with a tenth of this light by at most <!--v:leak4_high-->4<!--/v--> percent (Fig. 33.4a). In moving clouds the rise is <!--v:rise_cloud_clock_87-->29 ± 5<!--/v--> percent for the clock pair and <!--v:rise_cloud_stretched_87-->38 ± 19<!--/v--> percent for the stretched pair of ⁸⁷Rb ([validation](VALIDATION.md#e-the-light-beside-the-tones)). The extinction of each path behind its AOM thus has to reach 40 dB, which a photodiode measures with the drives off.

The harm depends on where the laser stands. Light <!--v:worst_above-->56<!--/v--> MHz above this transition raises the estimate of the clock pair of ⁸⁷Rb by a factor of <!--v:worst_factor-->2.8<!--/v-->. For the stretched pair light <!--v:worst_below-->8<!--/v--> MHz below it gives a factor of <!--v:worst_pair-->3.3<!--/v-->. Between the lines the light of the laser does nothing. One more AOM in front of the cell moves the laser to such a place. This is <!--v:guard_clock-->65<!--/v--> MHz below the transition for the clock pair and <!--v:guard_stretched-->327<!--/v--> MHz for the stretched pair of ⁸⁷Rb, and <!--v:guard_85-->277<!--/v--> MHz for ⁸⁵Rb. The same light then changes the estimate by less than 2 percent.

![The estimated occupation against the frequency of laser light in the fiber, against the drive of an electro-optic modulator in one arm, and against the power of a tone that runs back along the fiber](images/fig4_leftover.png)

*__Fig. 33.4. Light beside the four tones.__ The estimate of ⟨n⟩ on the D2 line over that of the four tones alone. (a) With light of the laser itself in the fiber, <!--v:share-->0.1<!--/v--> percent of the control, against its frequency. The diamond marks the plan. (b) With light of the laser left in the arm of an electro-optic modulator, as strong as the sideband (solid) or ten times weaker (dashed), against the drive of the modulator. (c) With a part of one tone that runs back along the fiber at its own frequency, in the colors of (a).*

## An electro-optic modulator in one arm

One electro-optic modulator (EOM) can take the place of the gigahertz AOMs. Its first sideband then stands at the lines of the lower ground level. Every tone still has an AOM and a beam of its own.

The arm of the EOM also holds the light of the laser itself. It reaches the atoms near the lines of F = 2, where the dark state has only <!--v:theta2-->0.7<!--/v--> percent of its weight. With a drive 100 MHz from the ground splitting it changes the estimate of ⟨n⟩ by at most <!--v:leftover_good-->2<!--/v--> percent, even when it is as strong as the sideband (Fig. 33.4b). Only drives that make it resonant with F = 2 → F′ = 2 or F′ = 3 raise it more. The arm thus needs no filter. Two experiments on EIT cooling in optical lattices made their light in this way, with an AOM for each beam and a filter behind the EOM [7, 8].

The gigahertz AOM is a free-space optic with a focus of tens of micrometers and takes a source near 1.5 GHz. The EOM is a fiber component and takes a source at the full splitting. It serves both isotopes without a change of the optics.

## Light that runs back

No tone has to return through the fiber. A surface behind the fiber can still send a share ρ of one back at its own frequency. The two directions then form a standing wave, whose phase φ differs from site to site,

```math
\frac{I(\phi)}{I_0} = 1 + \rho + 2 \sqrt{\rho}~\cos\phi. \qquad (33.3)
```

A share of 1 percent varies the intensity by 20 percent. The control and the repumper of the clock pair shift its two-photon resonance, so that every site sees another shift. With 1 percent of the control the estimate of ⟨n⟩ rises from <!--v:base_clock-->0.011<!--/v--> to <!--v:back_control_clock_1-->0.050<!--/v-->, and with 0.1 percent to <!--v:back_control_clock_0.1-->0.014<!--/v--> (Fig. 33.4c). The stretched pair rises by <!--v:rise_control_stretched-->21<!--/v--> percent at 1 percent of the control. The probe may return without harm.

The light that leaves one end of the fiber runs into the collimator of the other end. Its angled connector and a small tilt of every window keep this light out of the core.

## Two isotopes

Natural rubidium holds 72 percent of ⁸⁵Rb and 28 percent of ⁸⁷Rb [9]. The same vapor thus gives 2.6 times more atoms of ⁸⁵Rb. Its clouds end hotter. With free tones the stretched pair of the D2 line reaches <!--v:n_stretched_85-->0.027<!--/v-->, against <!--v:n_stretched_87-->0.0057<!--/v--> for ⁸⁷Rb ([chapter 32](../32_free_tones/README.md)).

The light of the magneto-optical trap and of the molasses has to change with the isotope, by <!--v:mot_cooling-->1.1<!--/v--> GHz, and that of their repumper by <!--v:mot_repump-->2.5<!--/v--> GHz. These beams carry milliwatts, and this plan covers the cooling light in the fiber alone.

The [appendix](APPENDIX.md) gives the choice of the reference line, the drives and the parts, and the [validation](VALIDATION.md) the tests.

## References

1. D. J. McCarron, S. A. King, and S. L. Cornish, Meas. Sci. Technol. **19**, 105601 (2008).
2. G. S. Pati, F. K. Fatemi, and M. S. Shahriar, Opt. Express **19**, 22388 (2011).
3. C. He, S. Yan, L. Zhou, S. Barthwal, R. Xu, C. Zhou, Y. Ji, Q. Wang, Z. Hou, J. Wang, and M. Zhan, Appl. Opt. **60**, 5258 (2021).
4. C. Zhou, C. He, S. Yan, Y. Ji, L. Zhou, J. Wang, and M. Zhan, Rev. Sci. Instrum. **91**, 033201 (2020).
5. B. Lu and D. Wang, Rev. Sci. Instrum. **88**, 076105 (2017).
6. Q. Glorieux, L. Guidoni, S. Guibal, J.-P. Likforman, and T. Coudreau, Proc. SPIE **7727**, 772703 (2010).
7. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
8. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
9. D. A. Steck, *Rubidium 85 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
