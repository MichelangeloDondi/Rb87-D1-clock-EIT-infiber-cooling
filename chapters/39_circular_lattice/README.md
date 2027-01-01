# 39. Circularly polarized lattice

<!-- begin nav -->
[← 38. Time-dependent cooling light](../38_changing_light/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [40. Applications of the cooled cloud →](../40_uses/README.md)
<!-- end nav -->

A memory for light keeps a pulse as a superposition of two ground sublevels in every atom. The lattice shifts the two sublevels by different amounts, and the difference depends on the orbit of the atom. The atoms then lose their common phase within a millisecond, however cold they are along the fiber. In a lattice in free space circular light and a chosen field have removed this difference, and stored light had a lifetime of 0.4 s [1]. This chapter applies the method to the fiber and tests the cooling in this light.

Circular light and a field of <!--v:zero-->5.25<!--/v--> G remove the shift from the clock pair. In a uniform field a stored pulse then returns 90 percent of what comes back at once for <!--v:t_still-->87<!--/v--> ms, compared with <!--v:t_linear-->0.41<!--/v--> ms in linear light. The gradient of the field along the cloud limits this time. In the cloud of this study coils can keep it small enough without a magnetic shield, and none of the cooling schemes needs one ([below](#the-field-without-and-with-a-shield)).

The clock pair cools in this lattice as well, and slightly further. With the light of the EOM and in the field of the memory ⟨n⟩ falls from <!--v:n_eom_lin_still_pure-->0.015<!--/v--> in linear to <!--v:n_eom_plus_still_pure-->0.014<!--/v--> in circular lattice light. One lattice and one field therefore serve the cooling and the storage. The same light gives the stretched pair of the D1 line the light shift that EIT cooling needs across the core, and its ⟨n⟩ falls from <!--v:circle_one_lin-->0.0064<!--/v--> to <!--v:circle_one_plus-->0.0034<!--/v-->.

## The light shift of the clock pair

![The light shift of the clock pair against the field in linear and in circular lattice light, and the field without a shift against the wavelength of the lattice](images/fig1_shift.png)

*__Fig. 39.1. The light shift of the transition between the two sublevels of the clock pair.__ (a) The shift on the axis of this lattice against the field, for linear light and for both senses of circular light. (b) The field at which it vanishes in σ⁺ light, against the wavelength, for a lattice 30 recoil energies deep. The squares are measured [1, 2], and the circle is the lattice of this study, 180 times deeper.*

The lattice shifts |2,+1⟩ by <!--v:shift_linear-->820<!--/v--> Hz more than |1,−1⟩, out of 11 MHz. Most of this difference comes from the 6.8 GHz by which the transitions of F = 2 lie closer to the light than those of F = 1. The rest is a small change of the dipole elements by the hyperfine interaction ([Appendix B](APPENDIX.md#b-the-light-shift-of-each-sublevel)). Linear light has no wavelength at which the difference vanishes [2].

Circular light shifts the sublevels as a magnetic field along the beam does, here by 0.17 G on the axis. It acts on the electron alone, whereas a real field acts on the nucleus as well. At the clock field the two parts of a real field cancel in the difference of the pair. The field of the light lacks the part of the nucleus, so that a shift remains, and in σ⁺ light it has the opposite sign [2]. At 3.23 G it leaves <!--v:left-->36<!--/v--> percent of the shift.

A field above 3.23 G completes the cancellation, since the pair then moves with any field to first order (Fig. 39.1a). At <!--v:zero-->5.25<!--/v--> G the shift on the axis is zero. The pair still changes by only <!--v:slope-->1.9<!--/v--> kHz/G there, against 1400 kHz/G for the stretched pair. Light of the other sense adds both shifts. The fields measured in two experiments agree with the model within <!--v:fields_percent-->1.2<!--/v--> percent ([validation](VALIDATION.md#a-four-published-measurements)).

## The storage of a light pulse

![The returned part of a stored light pulse against the storage time, for the clock pair in linear and in circular lattice light and for the stretched pair](images/fig2_storage.png)

*__Fig. 39.2. The memory in the cooled cloud.__ The light that comes back into the guided mode after a storage time, over that of a pulse returned at once. The atoms move on thermal orbits at 200 µK across the core, in the axial ground level. The curves are smooth through the light of <!--v:orbits-->8000<!--/v--> atoms. The thin line marks 90 percent. The circles are linear light with two echo pulses.*

The two beams of the memory have the same profile, so that every atom stores the same amplitude. After the time t the atom j returns it with the profile p of the mode at its place and with the phase φ_j that the shift has given it on its orbit. The part of the pulse that comes back is

```math
\mathcal{R}(t) = \frac{\left|\left\langle p(r_j(t)) e^{i\varphi_j(t)} \right\rangle\right|^2}{\left\langle p(r_j) \right\rangle^2}, \qquad \varphi_j(t) = \int_0^t \delta(r_j(t')) dt', \qquad (39.1)
```

with δ the shift of the pair at the distance r_j from the axis and the mean over the atoms ([Appendix A](APPENDIX.md#a-the-model-of-the-memory)). It holds for two beams that run in the same direction, which the axial motion disturbs little. The part that comes back at once depends on the optical depth ([chapter 23](../23_density/README.md#the-optical-depth-of-the-cold-cloud)).

In linear light 90 percent come back up to <!--v:t_linear-->0.41<!--/v--> ms. The motion across the core sets this time, and the axial cooling does not change it. A cloud at 10 µK across the core would keep the pulse for <!--v:t_cold-->4.8<!--/v--> ms. Circular light gives <!--v:t_clock-->1.1<!--/v--> ms at the clock field and <!--v:t_still-->87<!--/v--> ms at <!--v:zero-->5.25<!--/v--> G with the hot orbits.

Two echo pulses remove the shift as well. They exchange the two sublevels after a quarter and after three quarters of the storage time. The phases of both intervals then cancel, since an orbit keeps its mean shift. With pulses that transfer 99 percent, <!--v:echo_low-->94<!--/v--> percent of the light come back at every time up to 100 ms (circles in Fig. 39.2).

These pulses act on every atom, whereas a stored photon is one excitation in the whole cloud. An error of 1 percent leaves about <!--v:echo_left-->200<!--/v--> of 10⁴ atoms in the sublevel from which the photon is read. A collision changes the orbit, so that the echo misses this atom. With one partner in its site an atom has about nine per second ([chapter 23](../23_density/README.md)). Circular light needs no pulse and gives every orbit the same phase.

Two beams from opposite ends write a grating of half a wavelength into the atoms, which their axial motion blurs. The cloud as loaded then returns <!--v:both_loaded-->0.53<!--/v--> of the pulse and the cooled one <!--v:both-->0.89<!--/v-->. The axial cooling has its largest effect in this geometry.

The stretched pair reaches a low ⟨n⟩, and it keeps a stored pulse for a short time only. With a field that differs by 0.1 mG along the cloud it holds 90 percent for only <!--v:t_stretched-->0.29<!--/v--> ms. The clock pair is therefore the pair of the memory.

## The tolerances of the memory

![The light shift of the clock pair against the depth at the atom, and the time up to which 90 percent of the light comes back against the field, its spread and the polarization of the lattice](images/fig3_tolerance.png)

*__Fig. 39.3. Requirements of the memory.__ (a) The light shift of the clock pair against the depth at the atom, without a shift on the axis and at the field of the longest storage. The circles mark the largest shift, and the gray area is the distribution of the mean depth of the orbits. The time up to which 90 percent of the pulse come back (b) against the field, (c) against the circular part of the lattice light and (d) against the rms spread of the field along the cloud.*

The light also shifts the pair in second order. The shift that vanishes on the axis is therefore <!--v:half_Hz-->−3<!--/v--> Hz at half the depth, and orbits of different depths collect different phases. A field lower by <!--v:lower_mG-->22<!--/v--> mG moves the largest shift to <!--v:least_depth-->0.63<!--/v--> of the depth, close to the mean of the orbits (Fig. 39.3a). A small change of the depth then leaves the shift as it is, and the phases of the orbits differ least. After 100 ms <!--v:late_best-->95<!--/v--> percent of the light come back, compared with <!--v:late_still-->87<!--/v--> percent without this step, and the time grows to <!--v:t_best-->142<!--/v--> ms.

An error of 0.1 G leaves <!--v:t_100mG-->19<!--/v--> ms (Fig. 39.3b). One percent more vector polarizability moves the best field by <!--v:zero_percent-->0.06<!--/v--> G. The laboratory therefore searches it, with runs that retrieve the pulse at once and after 50 ms by turns.

The polarization need not be pure. With 90 percent of circular light and the field set again the pulse lasts for <!--v:t_own-->109<!--/v--> ms (Fig. 39.3c).

The spread of the field along the cloud also limits the time. With 1 mG rms it is <!--v:t_1mG-->26<!--/v--> ms, and with 10 mG <!--v:t_10mG-->2.9<!--/v--> ms (Fig. 39.3d). The lower field lengthens the storage only where the spread is below 0.5 mG. What a laboratory reaches is the subject of the [last section](#the-field-without-and-with-a-shield).

## Cooling in circular light

![The mean axial occupation of the moving clouds in linear and in circular lattice light, with an AOM for each tone and with the EOM, and against the power of the lattice](images/fig4_cooling.png)

*__Fig. 39.4. The clock pair of the D2 line in linear and in circular lattice light.__ ⟨n⟩ of the moving clouds from 200/30 µK in pure cooling light, with the settings optimized for each point. (a) In the lattice of the study, at two fields. (b) With the EOM, against the power of the lattice. The field is <!--v:zero-->5.25<!--/v--> G in circular light. In linear light it is searched as well ([chapter 28](../28_lattice_map/README.md)).*

With the EOM ⟨n⟩ falls from <!--v:n_eom_lin_still_pure-->0.015<!--/v--> in linear to <!--v:n_eom_plus_still_pure-->0.014<!--/v--> in σ⁺ lattice light at the field of the memory. An AOM for each tone gives <!--v:n_free_lin_still_pure-->0.013<!--/v--> and <!--v:n_free_plus_still_pure-->0.010<!--/v-->. At the clock field the values differ from these by less than 10 percent (Fig. 39.4a).

The two lattices differ in two respects. Circular light adds vector light shifts, and linear light couples sublevels of 5P₃/₂ that differ by two units of m ([Appendix B](APPENDIX.md#b-the-light-shift-of-each-sublevel)). Without the vector shifts the estimate for the EOM in circular light is <!--v:cause_eom-->0.013<!--/v-->, compared with <!--v:est_eom_plus-->0.012<!--/v--> with them and <!--v:est_eom_lin-->0.014<!--/v--> in linear light. The coupling in linear light therefore causes the difference.

This coupling grows with the depth of the lattice, and so does the difference between the two lattices (Fig. 39.4b). At <!--v:deep_W-->2<!--/v--> W per beam ⟨n⟩ is <!--v:deep_lin-->0.015<!--/v--> in linear and <!--v:deep_plus-->0.0083<!--/v--> in circular light. A lattice this deep holds almost every atom of the cloud.

## Optical requirements

Both lattice fields have to turn in the same sense about the axis of the fiber, σ⁺ for the clock pair. The standing wave then keeps its full contrast. A half-wave and a quarter-wave plate in each arm of the lattice make this light. They are in front of the dichroic mirror that joins the arm with the cooling light, and they also undo the phase that this mirror adds between two polarizations. The cooling light keeps its own plates. An error of their angles changes the shift in second order only. A spectrum of the transition |1,+1⟩ → |2,+1⟩ measures the circular part in the core, since the line moves by <!--v:circle_percent-->2.3<!--/v--> kHz for each percent of it.

The direction of the field determines which sense is the right one. If the memory is worse than in linear light, the current in the coils has to be reversed. The clock pair cools in either direction once probe and control exchange their polarizations.

## The stretched pair in circular light

![The estimate of the stretched pairs against the circular part of the lattice light, the offset of the dark resonance, and the moving clouds in linear and in circular lattice light](images/fig5_stretched.png)

*__Fig. 39.5. The stretched pair in circular lattice light.__ (a) The estimate of ⟨n⟩ against the circular part of the lattice light, with every setting optimized for each point, in a field of 50 G. (b) The offset of the dark resonance on the D₁ line with one laser, from the search and from Eq. (34.2). (c) The moving clouds of the same light in linear and in circular lattice light, optimized for each condition.*

Circular light moves the two sublevels of the stretched pair apart, by <!--v:circle_kHz-->230<!--/v--> kHz on the axis. This shift falls with the intensity of the lattice across the core. With a shift S of this form the narrow resonance follows the red sideband, Eq. (34.2) of [chapter 34](../34_cooling_channels/README.md#light-shift-by-a-further-tone).

In linear light the search fulfills Eq. (34.2) with S close to zero. It sets the tones <!--v:circle_d_lin-->−0.43<!--/v--> ω_z from the dark resonance (Fig. 39.5b), so that the atoms absorb on the carrier. In circular light S is <!--v:circle_S-->0.77<!--/v--> ω_z and the offset <!--v:circle_d_plus-->0.21<!--/v--> ω_z. The estimate falls from <!--v:circle_est_lin-->0.0048<!--/v--> to <!--v:circle_est_plus-->0.0021<!--/v-->, and a circular part of 0.4 already gives <!--v:circle_est_half-->0.0029<!--/v-->.

The moving cloud reaches <!--v:circle_one_plus-->0.0034<!--/v--> with one laser, compared with <!--v:circle_one_lin-->0.0064<!--/v--> in linear lattice light (Fig. 39.5c). With an AOM for each tone it reaches <!--v:circle_d1_aoms_plus-->0.0026<!--/v-->, and <!--v:circle_free_20-->0.0030<!--/v--> and <!--v:circle_free_10-->0.0070<!--/v--> for extinction ratios of 20 and 10 dB. With the EOM and 10 dB the two values are <!--v:circle_10_plus-->0.0098<!--/v--> and <!--v:circle_10_lin-->0.016<!--/v-->. With 14 partners in a site they are <!--v:circle_many_plus-->0.025<!--/v--> and <!--v:circle_many_lin-->0.043<!--/v-->. The Raman pulses reach <!--v:pulses_many-->0.026<!--/v--> there ([chapter 37](../37_best_scheme/README.md#several-atoms-in-a-site)). The estimate rises by half for an error of <!--v:circle_mG-->7<!--/v--> mG in the field, or of <!--v:circle_power-->4<!--/v--> percent in the power of the lattice.

The pair |1,+1⟩, |2,+1⟩ takes σ⁻ light. In σ⁺ light the shift has the wrong sign. Eq. (34.2) then gives offsets below −0.5 ω_z, and the search stays above them (Fig. 39.5b). With a circular part of 0.4 the clouds reach <!--v:sense_right-->0.0049<!--/v--> in the right sense and <!--v:sense_wrong-->0.017<!--/v--> in the wrong one, each in the light searched for it. Turning the wave plates of the lattice can thus test Eq. (34.2).

On the D₂ line the level F′ = 3 supplies a large part of the shift. Circular light lowers ⟨n⟩ with one laser from <!--v:circle_d2_eom_lin-->0.0068<!--/v--> to <!--v:circle_d2_eom_plus-->0.0053<!--/v-->. With independent tones it changes ⟨n⟩ from <!--v:circle_d2_aoms_lin-->0.0058<!--/v--> to <!--v:circle_d2_aoms_plus-->0.0077<!--/v-->.

## The field without and with a shield

![The mean axial occupation of four cooling schemes against an error of the field, and the time of the memory against the gradient of the field, with the fields measured in laboratories without and with a magnetic shield](images/fig6_shield.png)

*__Fig. 39.6. Field tolerances with and without a magnetic shield.__ (a) ⟨n⟩ of the moving clouds in pure light on the D₂ line against an error of the field along the fiber. (b) The time up to which 90 percent of a stored pulse come back against the gradient of the field, for clouds of three rms lengths. The gray areas are measured fields, without a shield [1, 3, 4, 6, 7] and in one [5, 8].*

The cooling needs the same field in every run. The clock pair and the Raman pulses on |1,0⟩ tolerate an error of 1 G. At [25 G](../14_polarization/README.md#impure-light-in-a-stronger-field) the clock pair tolerates <!--v:high_bears-->0.3<!--/v--> G. For the stretched pair ⟨n⟩ doubles at <!--v:bear_stretched-->11<!--/v--> mG and for the pulses on |1,−1⟩ at <!--v:bear_end-->27<!--/v--> mG (Fig. 39.6a). A laboratory without a shield measured 0.5 mG rms from the power line and jumps of about 10 mG from activity around it [3]. Probes with feedback to coils held the field within 0.5 mG there. The cooling needs no shield. The stretched pair needs this feedback, and at its field of 50 G a current stable to 2 × 10⁻⁴.

The memory needs the same field along the cloud. A change that all atoms share turns only the phase of the returned light. In a hollow-core fiber the field differed by 11 mG over 5 mm, mostly from magnetic parts of its holder [6]. This gradient leaves <!--v:t_found-->12<!--/v--> ms in the cloud of this study, <!--v:cloud_mm-->1.1<!--/v--> mm long (rms). A lattice in free space had about <!--v:free_gradient-->1.5<!--/v--> mG/cm in the ambient field of its laboratory [1]. The same cloud then keeps the pulse for <!--v:t_held-->110<!--/v--> ms (Fig. 39.6b). Without a shield a short cloud needs a nonmagnetic holder and a pair of gradient coils.

An efficient memory needs an optical depth of 100 and with it a cloud of centimeters ([chapter 23](../23_density/README.md#the-optical-depth-of-the-cold-cloud)). For 10 mm rms length 1 mG/cm leaves <!--v:t_long-->27<!--/v--> ms. More time takes a shield, in which the gradient can be 1000 times smaller [8]. The coils of the bias field then set the limit. A Helmholtz pair of 10 cm radius spreads <!--v:zero-->5.25<!--/v--> G by <!--v:coil_10-->5.3<!--/v--> mG rms over this cloud, and one of 20 cm radius by <!--v:coil_20-->0.36<!--/v--> mG. Microwave pulses that exchange both sublevels also undo a constant spread. With them a memory in a fiber has stored light for more than 50 ms [9].

The [appendix](APPENDIX.md) gives the model, and the [validation](VALIDATION.md) compares it with four published measurements.

## References

1. Y. O. Dudin, R. Zhao, T. A. B. Kennedy, and A. Kuzmich, Phys. Rev. A **81**, 041805(R) (2010).
2. R. Chicireanu, K. D. Nelson, S. Olmschenk, N. Lundblad, A. Derevianko, and J. V. Porto, Phys. Rev. Lett. **106**, 063002 (2011).
3. J. Li *et al.*, AVS Quantum Sci. **4** (2022), doi:10.1116/5.0126745.
4. A. Smith, B. E. Anderson, S. Chaudhury, and P. S. Jessen, J. Phys. B **44**, 205002 (2011).
5. A. Farolfi *et al.*, Rev. Sci. Instrum. **90**, 115114 (2019).
6. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Phys. Rev. Lett. **122**, 163901 (2019).
7. B. I. Robertson *et al.*, Phys. Rev. A **96**, 053622 (2017).
8. E. Wodey *et al.*, Rev. Sci. Instrum. **91**, 035117 (2020).
9. W. S. Leong, M. Xin, C. Huang, Z. Chen, and S.-Y. Lan, Phys. Rev. Research **2**, 033320 (2020).
