# 33. Light from acousto-optic modulators alone

<!-- begin nav -->
[← 32. Light with free tones](../32_free_tones/README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [34. Two and three cooling channels →](../34_cooling_channels/README.md)
<!-- end nav -->

The free tones of [chapter 32](../32_free_tones/README.md) cool the clock pair of the D2 line to ⟨n⟩ = <!--v:n_clock-->0.012<!--/v-->. They need light on both ground levels, <!--v:half_87_twice-->6.83<!--/v--> GHz apart in ⁸⁷Rb and <!--v:half_85_twice-->3.04<!--/v--> GHz in ⁸⁵Rb, and a separate beam for each tone. An acousto-optic modulator (AOM) deflects each order into a direction of its own. This chapter makes the four tones from one 780 nm laser of <!--v:laser_mW-->20<!--/v--> mW with five AOMs.

One AOM in the gigahertz range gives two arms of light, one near the lines of each ground level. A common AOM then makes each tone. No light has to return through the fiber, and no ratio ties the powers of the tones.

## Two arms from one modulator

![The laser halfway between the lines of the two ground levels, its two arms and the four tones, for both isotopes](images/fig1_arms.png)

*__Fig. 33.1. The laser, its arms and the tones__ on the D2 line, (a) and (b) for ⁸⁵Rb and (c) and (d) for ⁸⁷Rb. The vertical lines at the top are the hyperfine lines, with the F′ of each. The diamonds are the laser and its two arms. An arrow is the shift by one AOM, and the dotted line marks the line to which an arm is locked.*

A beam that passes N times through an AOM at the drive frequency f in the order ±1 has the frequency

```math
\nu_\pm = \nu_\mathrm{L} \pm N f, \qquad \nu_+ - \nu_- = 2 N f. \qquad (33.1)
```

The two orders of one AOM are thus two arms at the distance 2Nf. For ⁸⁵Rb one pass at <!--v:drive_85-->1.48<!--/v--> GHz bridges the ground splitting. Raman beams for atom interferometry with ⁸⁵Rb are made in this way [1]. For ⁸⁷Rb two passes at <!--v:drive_87-->1.70<!--/v--> GHz do the same.

The laser itself then stands <!--v:half_85_GHz-->1.5<!--/v--> or <!--v:half_87_GHz-->3.4<!--/v--> GHz from every line. A part of one arm passes a cell with rubidium vapor, and the lock holds this arm at a hyperfine line. For the clock pair of ⁸⁷Rb this is F = 2 → F′ = 2 (Fig. 33.1c). The control lies <!--v:control_drive-->83<!--/v--> MHz above this line and the repumper <!--v:repumper_drive-->138<!--/v--> MHz below it.

The other arm follows from the drive of the gigahertz AOM and can stand anywhere. For every pair of the D2 line the tones therefore take drives between <!--v:drive_low-->60<!--/v--> and <!--v:drive_high-->169<!--/v--> MHz, which common AOMs reach ([Appendix A](APPENDIX.md#a-the-drives)).

## From the laser to the fiber

![The path of the light from the laser through the modulators to the two ends of the fiber](images/fig2_layout.png)

*__Fig. 33.2. The path of the light,__ not to scale. Fiber couplers combine the tones for each end of the hollow-core fiber. The colors are those of the level schemes, and dashed lines run along −z.*

The last AOM of each tone sets its frequency and its power and switches it. The tones then travel in polarization-maintaining fibers (Fig. 33.2). A coupler combines the control and the pump for one end of the hollow-core fiber, and another one the probe and the repumper for the other end. A further tone takes one AOM and one input of a coupler.

The undiffracted light and the other orders leave each AOM at another angle, so that the fiber behind it takes one order alone.

## Efficiency and power

![The efficiency of published modulators against the shift, and the power of every tone in the fiber](images/fig3_power.png)

*__Fig. 33.3. The power.__ (a) The light left after the passes of published setups at gigahertz (square) and common drives (circles), with the shift that each arm needs. (b) The power of each tone in the hollow-core fiber for the pairs of the D2 line. The vertical bars mark the power at hand.*

An AOM at 1.5 GHz shifted light of 795 nm by 3 GHz in two passes, with 5 percent of it left [2]. More light is left after many passes at common drives. Eight passes gave 2.8 GHz with more than 20 percent [3], and twelve passes 4.2 GHz with 11 percent [4]. Every pass is one more alignment, and here the light is no concern.

With the efficiency of ref. [2] the arms of ⁸⁵Rb keep <!--v:left_85-->22<!--/v--> percent of their light and those of ⁸⁷Rb <!--v:left_87-->5<!--/v--> percent. Behind them come the splitting between two tones, a coupler with one output in use and two injections of 70 percent. From <!--v:laser_mW-->20<!--/v--> mW each tone can then have <!--v:have_85-->230<!--/v--> µW in the fiber for ⁸⁵Rb and <!--v:have_87-->52<!--/v--> µW for ⁸⁷Rb. The strongest one needs <!--v:need-->0.098<!--/v--> µW (Fig. 33.3b).

## Noise

Each pass of an AOM adds the phase of its drive. A drive with the phase noise S_k that acts in N_k passes enters the phase between the probe and the control as

```math
S_\varphi(f) = \sum_k N_k^2 S_k(f). \qquad (33.2)
```

This is <!--v:noise_85-->8<!--/v--> dB above one synthesizer for ⁸⁵Rb and <!--v:noise_87-->13<!--/v--> dB for ⁸⁷Rb. The atoms feel it <!--v:bright-->0.33<!--/v--> MHz from the carrier, where the bright state lies. A synthesizer of −130 dBc/Hz there makes an atom of ⁸⁷Rb scatter <!--v:scatter_87-->0.052<!--/v--> photons per second, and one of −110 dBc/Hz <!--v:scatter_poor-->5.2<!--/v--> ([Appendix B](APPENDIX.md#b-the-noise-of-the-drives)). It scatters <!--v:photons-->30<!--/v--> from the cooling light in 10 ms, so that common synthesizers are good enough.

The light behind a gigahertz AOM also carries the amplitude noise of its drive, unless the amplifier runs in saturation [6]. The noise of the laser is common to all tones up to the difference of their paths. The drift of these paths is slower than the dark state can feel ([chapter 32](../32_free_tones/README.md#the-power-of-each-tone)).

## An electro-optic modulator in one arm

One electro-optic modulator (EOM) can take the place of the gigahertz AOM. The laser is then locked to a line of the upper ground level and is one arm itself. The other arm passes the EOM, whose first sideband stands at the lines of the lower ground level. Every tone still has an AOM and a beam of its own.

The arm of the EOM also holds the light of the laser itself. It reaches the atoms near the lines of F = 2, where the dark state has only <!--v:theta2-->0.7<!--/v--> percent of its weight. With a drive 100 MHz from the ground splitting it changes the estimate of ⟨n⟩ by at most <!--v:leftover_good-->1<!--/v--> percent, even when it is as strong as the sideband (Fig. 33.4a). Only drives that make it resonant with F = 2 → F′ = 2 or F′ = 3 cost more. The arm thus needs no filter. Two experiments on EIT cooling in optical lattices made their light in this way, with an AOM for each beam and a filter behind the EOM [7, 8].

The two ways differ in their parts. The gigahertz AOM is a free-space optic with a focus of tens of micrometers and takes a source of 1.5 to 1.7 GHz. The EOM is a fiber component and takes a source at the full splitting, 3.0 or 6.8 GHz. It serves both isotopes without a change of the optics.

![The estimated occupation against the drive of an electro-optic modulator in one arm, and against the power of a tone that runs back along the fiber](images/fig4_leftover.png)

*__Fig. 33.4. Light beside the four tones.__ The estimate of ⟨n⟩ for two pairs of ⁸⁷Rb on the D2 line, over that of the four tones alone. (a) With light of the laser left in the arm of an EOM, as strong as the sideband (solid) or ten times weaker (dashed), against the drive of the modulator. (b) With a part of one tone that runs back along the fiber at its own frequency, in the colors of (a).*

## Light that runs back

No tone has to return through the fiber. A surface behind the fiber can still send a part of one back at its own frequency, and the two directions then form a standing wave. The control and the repumper of the clock pair shift its two-photon resonance, so that every site sees another shift. With 1 percent of the control the estimate of ⟨n⟩ rises from <!--v:base_clock-->0.0096<!--/v--> to <!--v:back_control_clock_1-->0.044<!--/v-->, and with 0.1 percent to <!--v:back_control_clock_0.1-->0.012<!--/v--> (Fig. 33.4b). The stretched pair rises by <!--v:rise_control_stretched-->20<!--/v--> percent at 1 percent of the control. The probe may return without harm.

The light that leaves one end of the fiber runs into the collimator of the other end. Its angled connector and a small tilt of every window keep this light out of the core.

## Two isotopes

Natural rubidium holds 72 percent of ⁸⁵Rb and 28 percent of ⁸⁷Rb [9]. The same vapor thus gives 2.6 times more atoms of ⁸⁵Rb. Its clouds end hotter. With free tones the stretched pair of the D2 line reaches <!--v:n_stretched_85-->0.027<!--/v-->, against <!--v:n_stretched_87-->0.0057<!--/v--> for ⁸⁷Rb ([chapter 32](../32_free_tones/README.md)).

The change of the isotope concerns the rest of the experiment as well. The light of the magneto-optical trap and of the molasses moves by <!--v:mot_cooling-->1.2<!--/v--> GHz, and that of their repumper by <!--v:mot_repump-->2.4<!--/v--> GHz. These beams carry milliwatts and need amplifiers or lasers of their own. This plan covers the cooling light in the fiber alone.

The [appendix](APPENDIX.md) lists the drives and the parts, and the [validation](VALIDATION.md) the tests.

## References

1. R. B. Li, Z. W. Yao, K. Wang, S. B. Lu, L. Cao, J. Wang, and M. S. Zhan, Phys. Rev. A **94**, 033613 (2016).
2. G. S. Pati, F. K. Fatemi, and M. S. Shahriar, Opt. Express **19**, 22388 (2011).
3. C. He, S. Yan, L. Zhou, S. Barthwal, R. Xu, C. Zhou, Y. Ji, Q. Wang, Z. Hou, J. Wang, and M. Zhan, Appl. Opt. **60**, 5258 (2021).
4. C. Zhou, C. He, S. Yan, Y. Ji, L. Zhou, J. Wang, and M. Zhan, Rev. Sci. Instrum. **91**, 033201 (2020).
5. B. Lu and D. Wang, Rev. Sci. Instrum. **88**, 076105 (2017).
6. Q. Glorieux, L. Guidoni, S. Guibal, J.-P. Likforman, and T. Coudreau, Proc. SPIE **7727**, 772703 (2010).
7. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
8. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
9. D. A. Steck, *Rubidium 85 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
