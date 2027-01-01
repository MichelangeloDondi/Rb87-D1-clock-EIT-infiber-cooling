# 33. Light from acousto-optic modulators alone

<!-- begin nav -->
[← 32. Light with free tones](../32_free_tones/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [34. Two and three cooling channels →](../34_cooling_channels/README.md)
<!-- end nav -->

The free tones of [chapter 32](../32_free_tones/README.md) cool the clock pair of the D2 line to ⟨n⟩ = <!--v:n_clock-->0.011<!--/v-->. They need a separate beam for each tone and light on both ground levels. These levels lie <!--v:split_87-->6.83<!--/v--> GHz apart in ⁸⁷Rb and <!--v:split_85-->3.04<!--/v--> GHz in ⁸⁵Rb. An acousto-optic modulator (AOM) deflects each order into a direction of its own.

This chapter makes the four tones from one 780 nm laser of <!--v:laser_mW-->20<!--/v--> mW with AOMs alone, <!--v:mods_85-->five<!--/v--> for ⁸⁵Rb and <!--v:mods_87-->six<!--/v--> for ⁸⁷Rb. No light has to return through the fiber, and no ratio ties the powers of the tones.

## The reference line and the two arms

![The absorption of a rubidium cell with the laser and its upper arm, and the signal near the lines of each ground level with the arms and the four tones](images/fig1_arms.png)

*__Fig. 33.1. The frequency plan__ on the D2 line. (a) The computed absorption of a cell with natural rubidium, with the laser (diamonds) of each isotope and its shift to the upper arm. (b) to (e) The signal of the pump beam near the lines of each ground level. The numbers name the lines by F′, and the peaks between two lines are their crossover resonances. An arrow is the shift by the AOM of a tone, for the stretched pair of ⁸⁵Rb and the clock pair of ⁸⁷Rb.*

The laser is locked to a line of a vapor cell. This line needs a strong signal, which Fig. 33.1 gives for a pump beam at the saturation intensity. The transition F = 2 → F′ = 1 of ⁸⁷Rb reaches <!--v:weak_line-->1<!--/v--> percent of the strongest signal. Above <!--v:least-->20<!--/v--> percent lie <!--v:candidates-->12<!--/v--> lines and crossover resonances of both isotopes, which can hold a laser.

For each of them the search goes through every plan of AOMs that reaches the four tones ([Appendix A](APPENDIX.md#a-the-choice-of-the-reference)). One plan takes the fewest AOMs for each isotope. Its laser lies at the closed transition F = 3 → F′ = 4 of ⁸⁵Rb or F = 2 → F′ = 3 of ⁸⁷Rb. Modulation transfer spectroscopy locks lasers to these two transitions [1].

The light of the laser is the lower arm, from which common AOMs make the control and the repumper. A part of it passes N times through AOMs in the gigahertz range at the drive frequency f and becomes the upper arm for the probe and the pump,

```math
\nu_\mathrm{u} = \nu_\mathrm{L} + N f. \qquad (33.1)
```

For ⁸⁵Rb two passes at <!--v:giga_85-->1.50<!--/v--> GHz bridge the ground splitting, as published for rubidium [2]. For ⁸⁷Rb four passes at <!--v:giga_87-->1.56<!--/v--> GHz do the same with two such AOMs. The tones then take drives between <!--v:drive_low-->79<!--/v--> and <!--v:drive_high-->227<!--/v--> MHz, which common AOMs reach ([Appendix B](APPENDIX.md#b-the-drives)). In ⁸⁵Rb the control and the repumper are <!--v:one_apart-->9<!--/v--> MHz apart, so that one AOM can make both and four are enough. The estimate of ⟨n⟩ is then higher by <!--v:one_pure-->5<!--/v--> percent in pure light and by <!--v:one_10-->15<!--/v--> percent at 10 dB. Both pairs of ⁸⁷Rb use the same <!--v:mods_87-->six<!--/v--> AOMs at other drives. In impure light a weak line that empties |1,0⟩ lowers ⟨n⟩ of the stretched pair as a fifth tone, with one more AOM ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)).

The plan follows a change of the lattice. The lines of the trapped atoms lie <!--v:line_shift-->29<!--/v--> MHz above those of the free ones and move in proportion to the depth. Every tone can move by <!--v:margin-->8<!--/v--> MHz within the range of its AOM, enough for a change of the depth by <!--v:depth_margin-->25<!--/v--> percent.

## Path from the laser to the fiber

![The path of the light from the laser through the modulators to the two ends of the fiber](images/fig2_layout.png)

*__Fig. 33.2. The path of the light,__ not to scale. Fiber couplers combine the tones for each end of the hollow-core fiber. The colors are those of the level schemes, and dashed lines run along −z.*

The last AOM of each tone sets its frequency and its power and switches it. The tones then travel in polarization-maintaining fibers (Fig. 33.2). A coupler combines the control and the pump for one end of the hollow-core fiber, and another one the probe and the repumper for the other end. A further tone takes one AOM and one input of a coupler.

The undiffracted light and the other orders leave each AOM at another angle, so that the fiber behind it takes one order alone.

## Efficiency and power

![The efficiency of published modulators against the shift, and the power of every tone in the fiber](images/fig3_power.png)

*__Fig. 33.3. The power.__ (a) The light left after the passes of published setups at gigahertz drives [2] (filled square) and at common drives [3 to 5] (circles). The open square is that expected from four passes near 1.6 GHz. The vertical lines mark the shift of each upper arm. (b) The power in the hollow-core fiber that each tone needs (filled) and can have (open).*

An AOM at 1.5 GHz shifted light of 795 nm by 3 GHz in two passes, with 5 percent of it left [2]. More light is left after many passes at common drives. Eight passes gave 2.8 GHz with more than 20 percent [3], and twelve passes 4.2 GHz with 11 percent [4]. Every pass requires one more alignment, and here the power of the light is sufficient.

With the efficiency of ref. [2] the upper arm keeps <!--v:left_85-->5.0<!--/v--> percent of its light for ⁸⁵Rb and <!--v:left_87-->0.25<!--/v--> percent for ⁸⁷Rb. This arm serves the two weak tones, whose larger one needs <!--v:need_weak-->1.3<!--/v--> nW. It can have <!--v:have_weak_85-->52<!--/v--> µW for ⁸⁵Rb and <!--v:have_weak_87-->2.2<!--/v--> µW for ⁸⁷Rb.

The control needs up to <!--v:need-->0.20<!--/v--> µW and does not pass the gigahertz AOM. Behind the splittings, a coupler with one output in use and two injections of 70 percent it can have <!--v:have_strong-->1.0<!--/v--> mW. Every tone thus keeps a reserve of a factor of <!--v:reserve-->1000<!--/v--> or more (Fig. 33.3b).

## Noise

Each pass of an AOM adds the phase of its drive. A drive with the phase noise S_k that acts in N_k passes enters the phase between the probe and the control as

```math
S_\varphi(f) = \sum_k N_k^2 S_k(f). \qquad (33.2)
```

This is <!--v:noise_85-->8<!--/v--> dB above one synthesizer for ⁸⁵Rb and <!--v:noise_87-->13<!--/v--> dB for ⁸⁷Rb. It acts on the atoms <!--v:bright-->0.33<!--/v--> MHz from the carrier, where the bright state lies. A synthesizer of −130 dBc/Hz there makes an atom of ⁸⁷Rb scatter <!--v:scatter_87-->0.060<!--/v--> photons per second, and one of −110 dBc/Hz <!--v:scatter_poor-->6.0<!--/v--> ([Appendix C](APPENDIX.md#c-the-noise-of-the-drives)). It scatters <!--v:photons-->30<!--/v--> from the cooling light in 10 ms, so that common synthesizers are sufficient.

The light behind a gigahertz AOM also carries the amplitude noise of its drive, unless the amplifier runs in saturation [6]. The noise of the laser is common to all tones up to the difference of their paths. The drift of these paths is too slow to affect the dark state ([chapter 32](../32_free_tones/README.md#the-power-of-each-tone)).

## Light of the laser in the fiber

The laser lies near the closed transition of the trapped atoms, so that its own light has to stay out of the fiber. With <!--v:share-->0.1<!--/v--> percent of the power of the control the estimate of ⟨n⟩ rises by <!--v:leak3_low-->12<!--/v--> to <!--v:leak3_high-->40<!--/v--> percent, and with a tenth of this light by at most <!--v:leak4_high-->4<!--/v--> percent (Fig. 33.4a). In moving clouds the rise is <!--v:rise_cloud_clock_87-->29 ± 5<!--/v--> percent for the clock pair of ⁸⁷Rb, <!--v:rise_cloud_stretched_87-->38 ± 19<!--/v--> percent for its stretched pair and <!--v:rise_cloud_stretched_85-->13 ± 7<!--/v--> percent for that of ⁸⁵Rb ([validation](VALIDATION.md#e-the-light-beside-the-tones)). The extinction of each path behind its AOM thus has to reach 40 dB, which a photodiode measures with the drives off.

The effect depends on the frequency of the laser. Light <!--v:worst_above-->56<!--/v--> MHz above this transition raises the estimate of the clock pair of ⁸⁷Rb by a factor of <!--v:worst_factor-->2.8<!--/v-->. For the stretched pair light <!--v:worst_below-->8<!--/v--> MHz below it gives a factor of <!--v:worst_pair-->3.3<!--/v-->. Between the lines the light of the laser has no effect. One more AOM in front of the cell moves the laser to such a place. This is <!--v:guard_clock-->65<!--/v--> MHz below the transition for the clock pair and <!--v:guard_stretched-->327<!--/v--> MHz for the stretched pair of ⁸⁷Rb, and <!--v:guard_85-->284<!--/v--> MHz for ⁸⁵Rb. The same light then changes the estimate by less than 2 percent.

![The estimated occupation against the frequency of laser light in the fiber, against the drive of an electro-optic modulator in one arm, and against the power of a tone that runs back along the fiber](images/fig4_leftover.png)

*__Fig. 33.4. Light beside the four tones.__ The estimate of ⟨n⟩ on the D2 line over that of the four tones alone. (a) With light of the laser itself in the fiber, <!--v:share-->0.1<!--/v--> percent of the control, against its frequency. The diamond marks the plan. (b) With light of the laser left in the arm of an electro-optic modulator, as strong as the sideband (solid) or ten times weaker (dashed), against the drive of the modulator. (c) With a part of one tone that runs back along the fiber at its own frequency, in the colors of (a).*

## Electro-optic modulator in one arm

One electro-optic modulator (EOM) can take the place of the gigahertz AOMs. Its first sideband then lies at the lines of the lower ground level. Every tone still has an AOM and a beam of its own.

The arm of the EOM also holds the light of the laser itself. It reaches the atoms near the lines of F = 2, where the dark state has only <!--v:theta2-->0.7<!--/v--> percent of its weight. With a drive 100 MHz from the ground splitting it changes the estimate of ⟨n⟩ by at most <!--v:leftover_good-->2<!--/v--> percent, even when it is as strong as the sideband (Fig. 33.4b). Only drives that make it resonant with F = 2 → F′ = 2 or F′ = 3 raise it more. The arm thus needs no filter. Two experiments on EIT cooling in optical lattices made their light in this way, with an AOM for each beam and a filter behind the EOM [7, 8].

The gigahertz AOM is a free-space optic with a focus of tens of micrometers and takes a source near 1.5 GHz. The EOM is a fiber component and takes a source at the full splitting. It serves both isotopes without a change of the optics.

## Electro-optic modulator in each beam

Two EOMs need no AOM for each tone. In each beam the carrier is the tone on the upper ground level and the first sideband that on the lower one (Fig. 33.5a). For the clock pair of ⁸⁷Rb the EOM of the control takes a drive of <!--v:two_pump-->6587<!--/v--> MHz for the pump, and that of the other beam <!--v:two_probe-->7060<!--/v--> MHz for the probe. Their indices are <!--v:two_index_pump-->0.065<!--/v--> and <!--v:two_index_probe-->0.17<!--/v-->. One AOM sets the <!--v:two_apart-->225<!--/v--> MHz between the two carriers.

![The power of every line of two electro-optic modulators against its frequency, for the clock pair and for the stretched pair](images/fig5_combs.png)

*__Fig. 33.5. The light of two EOMs at the atoms,__ (a) for the clock pair and (b) for the stretched pair of ⁸⁷Rb in pure light. Each line is drawn at its frequency with its power over that of the control. The beam of the control points up and that of the probe down. Colored lines are the four tones, and gray ones the further lines with their orders. The bands hold the transitions from F = 2 and from F = 1. The dashed line comes from an AOM.*

For the stretched pair the carrier beside the probe is not needed (Fig. 33.5b). A drive of <!--v:two_parked-->8.3<!--/v--> GHz holds it 1.5 GHz below the lines. The repumper of F = 2 has the other circular polarization. It comes from the laser through an AOM and joins the beam at a polarizing beam splitter.

Every further line of both modulators lies gigahertz from a transition. With all of them the estimate of ⟨n⟩ of either pair changes by at most <!--v:two_change-->0.4<!--/v--> percent, in pure light, at 20 dB and at 10 dB. The values of this study for independent tones therefore hold for two EOMs as well as for AOMs alone.

## Back-reflected light

No tone has to return through the fiber. A surface behind the fiber can still send a share ρ of one back at its own frequency. The two directions then form a standing wave, whose phase φ differs from site to site,

```math
\frac{I(\phi)}{I_0} = 1 + \rho + 2 \sqrt{\rho}~\cos\phi. \qquad (33.3)
```

A share of 1 percent varies the intensity by 20 percent. The control and the repumper of the clock pair shift its two-photon resonance, so that this shift differs from site to site. With 1 percent of the control the estimate of ⟨n⟩ rises from <!--v:base_clock-->0.011<!--/v--> to <!--v:back_control_clock_1-->0.050<!--/v-->, and with 0.1 percent to <!--v:back_control_clock_0.1-->0.014<!--/v--> (Fig. 33.4c). The stretched pair rises by <!--v:rise_control_stretched-->21<!--/v--> percent at 1 percent of the control. A return of the probe has no effect.

The light that leaves one end of the fiber runs into the collimator of the other end. Its angled connector and a small tilt of every window keep this light out of the core.

## Both isotopes from the same vapor

Natural rubidium holds 72 percent of ⁸⁵Rb and 28 percent of ⁸⁷Rb [9]. The same vapor thus gives <!--v:more-->2.6<!--/v--> times more atoms of ⁸⁵Rb. Every pair of both isotopes was searched in the same way, with the shifting tone of [chapter 34](../34_cooling_channels/README.md#light-shift-by-a-further-tone) beside the four tones. The searches cover one atom in a site and the clouds that this vapor gives. Where the clouds of ⁸⁷Rb are given in chapters [14](../14_polarization/README.md), [34](../34_cooling_channels/README.md) and [37](../37_best_scheme/README.md) they are taken from there. Searches from other starts agree with them within 8 percent in the estimate.

![The mean axial occupation of both isotopes for one atom in a site and in the clouds from the same vapor, and the atoms that end in the axial ground level](images/fig6_isotopes.png)

*__Fig. 33.6. Both isotopes from the same vapor,__ in the light of an AOM for each tone, optimized for each cloud. ⟨n⟩ (a) on the D2 line and (b) on the D1 line, for one atom in a site and for the clouds that the vapor of 10⁴ and of 10⁵ atoms of ⁸⁷Rb gives. (c) The atoms that end trapped in the axial ground level for each atom of ⁸⁷Rb that is loaded, in the clouds of 10⁴ atoms.*

On the D1 line the two isotopes reach the same ⟨n⟩ in the smaller cloud. The stretched pairs reach <!--v:sv_85_d1s_4-->0.010<!--/v--> with ⁸⁵Rb and <!--v:sv_87_d1s_4-->0.010<!--/v--> with ⁸⁷Rb (Fig. 33.6b). In the larger cloud ⁸⁵Rb has the lower one, <!--v:sv_85_d1s_5-->0.020<!--/v--> against <!--v:sv_87_d1s_5-->0.034<!--/v-->. With one atom in a site it reaches <!--v:sv_85_d1s_one-->0.0083<!--/v-->, and ⁸⁷Rb <!--v:sv_87_d1s_one-->0.0044<!--/v-->.

On the D2 line ⁸⁷Rb keeps the lower ⟨n⟩. Its stretched pair reaches <!--v:sv_87_d2s_4-->0.011<!--/v--> in the smaller cloud, and that of ⁸⁵Rb <!--v:sv_85_d2s_4-->0.022<!--/v-->. No other pair of ⁸⁵Rb cools on this line.

Nearly every atom that stays trapped is in n = 0 all the same. The smaller cloud of ⁸⁵Rb thus holds <!--v:cold_85_d1s-->2.5<!--/v--> atoms in the axial ground level for each atom of ⁸⁷Rb that is loaded on the D1 line, and <!--v:cold_85_d2s-->2.5<!--/v--> on the D2 line. ⁸⁷Rb gives <!--v:cold_87_d1s-->1.0<!--/v--> and <!--v:cold_87_d2s-->1.0<!--/v--> (Fig. 33.6c).

The stretched pairs take a field that repeats from run to run. In light optimized for a steady field ⟨n⟩ on the D1 line rises by half when the field deviates by <!--v:borne_85_d1s-->4<!--/v--> mG for ⁸⁵Rb and by <!--v:borne_87_d1s-->3<!--/v--> mG for ⁸⁷Rb. With a scatter by 10 mG and light optimized for it they reach <!--v:sv_85_d1s_10mG-->0.013<!--/v--> and <!--v:sv_87_d1s_10mG-->0.0074<!--/v-->. The clock pair of ⁸⁷Rb tolerates an error of a tenth of a gauss. In ⁸⁵Rb the pair that is insensitive to the field shares its atoms with three other Λ systems ([chapter 31](../31_rubidium85/README.md#the-moving-clouds)). The isotope ⁸⁵Rb therefore suits the uses that need many atoms in the ground level. These optima lie between 23 and 50 G. In a field of at most 5 G the stretched pair of ⁸⁷Rb ends on the D2 line at <!--v:weak_87_stretched_pure-->0.0083<!--/v--> in pure light and at <!--v:weak_87_stretched_10-->0.033<!--/v--> at 10 dB. The clock pair then reaches <!--v:weak_87_clock_pure-->0.013<!--/v--> and <!--v:weak_87_clock_10-->0.055<!--/v-->, and the stretched pair of ⁸⁵Rb <!--v:weak_85_stretched_pure-->0.038<!--/v--> and <!--v:weak_85_stretched_10-->0.10<!--/v-->.

The collisions cause the difference between the isotopes in dense clouds. An atom with N partners in its site gains axial quanta at the rate

```math
\left( \frac{\mathrm{d}\langle n \rangle}{\mathrm{d}t} \right)_\mathrm{coll} = N \gamma \overline{\Delta n}, \qquad (33.4)
```

with the rate γ of the collisions with one partner and the mean number $`\overline{\Delta n}`$ of axial quanta that one of them leaves to the atom. For ⁸⁵Rb γ is <!--v:met_85-->2.7<!--/v--> per second and $`\overline{\Delta n}`$ is <!--v:quanta_85-->0.9<!--/v-->. For ⁸⁷Rb they are <!--v:met_87-->7.1<!--/v--> per second and <!--v:quanta_87-->2.0<!--/v-->. The scattering length of ⁸⁵Rb is negative, so that its s wave vanishes near 0.37 mK, a Ramsauer–Townsend minimum. In ⁸⁷Rb the d wave has a resonance at this energy ([chapter 23](../23_density/README.md)). Each partner thus heats an atom of ⁸⁵Rb <!--v:heat_partner-->6<!--/v--> times less, and the whole cloud from the same vapor <!--v:heat_vapor-->2.3<!--/v--> times less.

Collisions that change the hyperfine level are left out. They need an atom of ⁸⁵Rb in F = 3, where fewer than <!--v:upper_85-->4<!--/v--> percent of the atoms are while they are cooled. With a rate coefficient of 10⁻¹¹ cm³/s, near the largest that an s wave allows here, about <!--v:exchange-->0.73<!--/v--> percent of the atoms would meet such a partner within 10 ms in the densest cloud on the D1 line.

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
