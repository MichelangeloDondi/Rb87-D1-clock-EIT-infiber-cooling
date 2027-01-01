# 36. Raman sideband cooling of the same cloud

<!-- begin nav -->
[← 35. Raman thermometry by repeated pulses](../35_repeated_pulses/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [37. Cooling schemes under equal conditions →](../37_best_scheme/README.md)
<!-- end nav -->

Raman sideband cooling of ⁸⁵Rb has reached ⟨n⟩ = 0.25 inside a hollow-core fiber [1], to my knowledge the lowest axial occupation measured there. This chapter cools the clouds of the study with it, in the same lattice and in the same 10 ms, and compares the result with EIT cooling on the D2 line. The atoms start at the three initial temperatures of [chapter 18](../18_initial_temperature/README.md) and move across the core as before.

The pulses cool faster and to a lower ⟨n⟩ than EIT cooling with the light of one laser, from every initial temperature. From 200/30 µK pulses of one frequency reach ⟨n⟩ = <!--v:p_one_frequency_default-->0.0011<!--/v--> between 7 and 10 ms, compared with <!--v:p_d2_tone_default-->0.027<!--/v--> for the design of [chapter 13](../13_second_drive/README.md) and <!--v:own_clock_pure-->0.016<!--/v--> for the design to build now. They take the two beams of the thermometry and about <!--v:cycles_one_frequency_default-->450<!--/v--> timed cycles. [Chapter 37](../37_best_scheme/README.md) compares both methods with the same freedom of the light and under the same conditions.

## Pulses and pumping

![The red sidebands across the core with the frequencies of the pulses, and the cycle of pulses and pumping light](images/fig1_cycle.png)

*__Fig. 36.1. The pulses.__ (a) The red sidebands of an atom at each distance from the axis, the frequency of the single-frequency pulses and the sweep, at the settings found from 200/30 µK. The gray area is the distribution of the atoms. (b) The first 250 µs of both kinds of cycle.*

Two beams 500 GHz below the D2 line run along the fiber in opposite directions, as for the thermometry of [chapter 15](../15_raman_thermometry/README.md). A pulse on the red sideband takes an atom from |1,−1⟩ and the axial level n to |2,−1⟩ and n − 1. Resonant light then pumps it back to |1,−1⟩. This cycle repeats until the end of the 10 ms (Fig. 36.1b).

Three tones pump. σ⁻ light on F = 1 → F′ = 1 leaves |1,−1⟩ dark, σ⁻ light on F = 2 → F′ = 2 empties |2,−1⟩, and σ⁺ light on F = 2 → F′ = 1 empties the sublevels that σ⁻ light leaves. They can come from the D2 line or from the D1 line. On the D2 line F′ = 2 lies only 157 MHz above F′ = 1, so that the first tone also excites |1,−1⟩. This excitation sets the limit of the pulses. Without it the estimate of the search ([Appendix C](APPENDIX.md#c-the-search)) falls from <!--v:heat_on-->0.0011<!--/v--> to <!--v:heat_off-->0.000076<!--/v--> at the settings found below. The power of the first tone is therefore a setting of its own.

An atom at the distance r from the axis has the red sideband at

```math
\delta_\mathrm{sb}(r) = \omega_z \sqrt{p(r)}, \qquad \Omega_\mathrm{sb}(r) = \Omega_R \eta_R \sqrt{n} p(r)^{3/4}, \qquad (36.1)
```

with p(r) the profile of the guided mode and η_R the Lamb–Dicke parameter of the two-photon transition on the axis. A pulse of one frequency meets the condition at one distance from the axis, and its spectral width covers a range around it. A sweep from above ω_z downward is resonant with every atom once in each pulse. Both kinds are searched here, each with both lines for the pumping light. In a fifth scheme the Raman beams and the pumping light stay on together. The pumping then broadens |2,−1⟩, and its rate sets the width of the sideband.

## Tests of the model

![The measured and the computed spectrum of the published cooling, one atom with its whole density matrix against the rates, and clouds with the whole motion as a wave function against classical orbits](images/fig2_tests.png)

*__Fig. 36.2. Three tests of the model.__ (a) The spectrum of ⁸⁵Rb in a hollow-core fiber before and after its published cooling [1] (symbols, read from the figure of the paper) and that of the model (lines). (b) ⟨n⟩ of an atom at rest from its whole density matrix (symbols) and from the rates of the model (lines). (c) ⟨n⟩ of clouds from 200/30 µK with the whole motion of each atom as a wave function (symbols) and with classical orbits across the core (lines).*

The clouds hold the motion along the fiber and the two sublevels of a pulse as quantum states. The motion across the core is a classical orbit, and the pumping light acts through rates.

The first test is the published cooling in a hollow-core fiber [1], with its 120 cycles of 250 µs of Raman light and 25 µs of pumping light. The spectrum before the cooling gives the Rabi frequency, <!--v:spec_rabi-->45<!--/v--> kHz (Fig. 36.2a). The areas of the two sidebands after it give ⟨n⟩ = 0.25. With pulses at the axial frequency on the axis the model gives <!--v:read_axis-->0.46<!--/v-->. With the lower frequencies away from the axis, <!--v:within_low-->295<!--/v--> to <!--v:within_high-->345<!--/v--> kHz, it gives <!--v:read_low-->0.18<!--/v--> to <!--v:read_high-->0.22<!--/v-->. The measured value lies inside this range. After the cooling the model stays below the measured carrier and blue sideband.

This reading holds for a thermal distribution, which the long pulses do not leave. In the first case only <!--v:cold_axis-->75<!--/v--> percent of the atoms end in n = 0, and the others keep <!--v:hot_quanta-->4<!--/v--> quanta. Their orbits lie away from the axis, where the pulses miss their sideband (Fig. 36.4b). ⟨n⟩ of all the atoms is <!--v:true_axis-->1.0<!--/v-->. Pulses of 20 µs cover these sidebands and would reach <!--v:pub_short-->2 × 10⁻³<!--/v--> there.

The second test keeps every coherence of the pumping light. After twelve cycles the rates of the model lie up to <!--v:gap_end-->51<!--/v--> percent above the whole density matrix for the pulses on |1,−1⟩ (Fig. 36.2b). On |1,0⟩ the two agree within <!--v:gap_zero-->16<!--/v--> percent.

In the third test the whole motion of an atom is a wave function in three dimensions ([Appendix E](APPENDIX.md#e-the-motion-in-three-dimensions)). After 0.5 ms the wave functions of <!--v:motion_atoms-->896<!--/v--> atoms give ⟨n⟩ = <!--v:moved_end_500-->0.45 ± 0.05<!--/v--> for the pulses on |1,−1⟩, and their classical orbits <!--v:orbit_end_500-->0.50 ± 0.04<!--/v--> (Fig. 36.2c). After 2 ms the two give <!--v:moved_end_2000-->0.033 ± 0.014<!--/v--> and <!--v:orbit_end_2000-->0.026 ± 0.005<!--/v-->. With pulses of 120 µs ⟨n⟩ stays at <!--v:moved_long_2000-->1.24 ± 0.07<!--/v--> after 2 ms.

## The cooling from three temperatures

![The mean occupation against the time for four schemes of Raman cooling and for EIT cooling, from three initial temperatures](images/fig3_time.png)

*__Fig. 36.3. Raman sideband cooling and EIT cooling__ of the same clouds. The Raman pulses have one frequency or sweep over the sidebands, or the light stays on. The pumping light acts on the D1 or on the D2 line. The settings of the Raman schemes are those found from 200/30 µK. The EIT clouds are those of chapter 18, with settings optimized at each temperature.*

From 200/30 µK the pulses of one frequency reach <!--v:p_one_frequency_default-->0.0011<!--/v--> and the swept pulses <!--v:p_swept_default-->0.0014<!--/v--> (Fig. 36.3b). Pumping light on the D1 line, where F′ = 2 lies 817 MHz above F′ = 1, lowers them to <!--v:p_one_frequency_d1_pump_default-->0.00055<!--/v--> and <!--v:p_swept_d1_pump_default-->0.00034<!--/v-->. The detuning of the pumping light on F = 1 is fixed in these searches. When it is optimized as well, pumping light on the D2 line gives <!--v:end_default-->0.00051<!--/v--> (Fig. 36.5). Of the EIT clouds the design of chapter 13 reaches <!--v:p_d2_tone_default-->0.027<!--/v--> and the stretched pair <!--v:p_d2_stretched_default-->0.012<!--/v-->. Raman light that stays on reaches <!--v:p_continuous_default-->0.050<!--/v-->, above both.

A higher initial temperature delays both methods and changes their final ⟨n⟩ little. From 400/60 µK the pulses of one frequency reach <!--v:p_one_frequency_hotter-->0.0017<!--/v-->, and from 100/15 µK <!--v:p_one_frequency_colder-->0.0011<!--/v-->. From 400/60 µK the pulses reach <!--v:ms3_one_frequency_hotter-->0.028<!--/v--> after 3 ms. With an AOM for each tone the stretched pair of EIT cooling has <!--v:ms3_free_hotter-->0.035<!--/v--> there ([chapter 37](../37_best_scheme/README.md)).

## Across the core

![The rate of the cooling against the distance from the axis for pulses of three lengths and for EIT cooling, and the atoms that long pulses leave hot against the mean sideband of their orbits](images/fig4_across.png)

*__Fig. 36.4. The pulses away from the axis.__ (a) The rate at which an atom at rest falls from n = 1 to n = 0, for pulses of three lengths and equal area and for EIT cooling with free tones. The gray area is the radial distribution of the atoms. (b) The atoms that the published cooling of Fig. 36.2a leaves above half a quantum, against the axial frequency of their sites averaged over the orbit. The dotted lines are the detunings of the pulses.*

A pulse cools the atoms whose red sideband lies within its spectrum. The sideband falls from 301 kHz on the axis to <!--v:sideband_11-->229<!--/v--> kHz at 11 µm. A long pulse of the same area therefore cools in a thin ring alone. With 120 µs the rate at 8 µm is <!--v:rate_long_8-->2.5<!--/v--> per millisecond and close to zero 2 µm away (Fig. 36.4a).

The long pulses of the published cooling show this effect in a cloud. With pulses at the axial frequency <!--v:far_hot-->45<!--/v--> percent of the atoms whose mean sideband lies between 260 and 290 kHz stay above the ground level. Of those above 345 kHz it is <!--v:near_hot-->9<!--/v--> percent (Fig. 36.4b).

The search gives short pulses for this reason. Pulses of 17 µs cover the sidebands of nearly every atom. Their rate changes by <!--v:rate_flat-->3<!--/v--> percent out to 8 µm, falls to half at <!--v:half_um-->12<!--/v--> µm and holds <!--v:rate_14-->4<!--/v--> per millisecond at 14 µm. Such a pulse needs a peak Rabi frequency of 210 kHz on the axis, close to its detuning from the carrier. The smooth shape brings the atoms on the carrier back to where they started.

EIT cooling is slower than the pulses of 17 µs at every distance, by a factor of <!--v:eit_slower-->4<!--/v--> on the axis.

## Degenerate Raman cooling

Degenerate Raman cooling needs no Raman beams [2, 3]. The lattice itself couples |1, m⟩ and the level n to |1, m − 1⟩ and n − 1, which a magnetic field brings to the same energy. The coupling comes from the vector light shift between two lattice beams whose linear polarizations enclose an angle θ. In a field tilted by θ_B from the fiber axis its Rabi frequency for n = 1 is

```math
\Omega_\mathrm{dr} = \sqrt{2} \frac{|g_F| \mu_B B_c}{\hbar} k_t z_0 \sin\theta \sin\theta_B, \qquad (36.2)
```

where B_c is the field that fully circular lattice light equals ([appendix of chapter 29](../29_field_noise/APPENDIX.md#c-the-vector-light-shift-of-the-lattice)), k_t the wave number of the lattice and z₀ the extent of the axial ground level. At 1064 nm B_c is only <!--v:dr_full-->0.17<!--/v--> G. With θ = <!--v:dr_angle-->45<!--/v-->° and θ_B = <!--v:dr_tilt-->15<!--/v-->° the coupling is <!--v:dr_rabi-->2.5<!--/v--> kHz.

A field of <!--v:dr_field-->0.43<!--/v--> G makes the two states degenerate for an atom on the axis. The sideband falls by <!--v:dr_spread-->61<!--/v--> kHz within 10 µm from the axis, so that this weak coupling acts in a thin ring alone. The tilt also turns <!--v:dr_pi-->3<!--/v--> percent of the pumping light into π light, which excites the dark sublevel. In free space the pumping light can travel along the field and across the lattice. In the fiber all the light travels along the lattice.

Two further beams of one frequency along the fiber cannot replace the weak coupling. Their vector light shift is at rest. Its part across the field couples the two sublevels and goes with sin θ_B. Its part along the field goes with cos θ_B and shifts them against each other, by an amount that changes from site to site.

At θ_B = 5° a pulse of 17 µs with a peak Rabi frequency of 210 kHz moves <!--v:dr_moved-->1<!--/v--> percent of the atoms in n = 1. Without the shift it would move <!--v:dr_moved_free-->45<!--/v--> percent.

## Pulses on |1,0⟩ and on ⁸⁵Rb

![The pumping light that leaves |1,0⟩ dark, and the mean occupation of three pairs against the scatter of the field and the extinction ratio](images/fig5_pairs.png)

*__Fig. 36.5. Pulses on three pairs of sublevels.__ (a) The pumping light of the pulses on |1,0⟩ on the D2 line. Equal letters mark the two ends of a coupling, and a star marks a tone within a linewidth of a transition. (b) ⟨n⟩ from 200/30 µK against the scatter of the field from run to run and (c) against the extinction ratio. Every point has settings of its own.*

The transition |1,0⟩ → |2,0⟩ moves by 3.7 Hz/mG at 3.23 G, 380 times less than |1,−1⟩ → |2,−1⟩. Its pumping light runs along the fiber with both circular polarizations (Fig. 36.5a). On F = 1 → F′ = 0 this light leaves |1,0⟩ dark, since F′ = 0 holds m′ = 0 alone. On F = 2 its σ⁻ part drives F′ = 2 and its σ⁺ part F′ = 1. With one frequency for both parts some superpositions of F = 2 can stay dark ([validation](VALIDATION.md#b-one-atom-with-its-whole-density-matrix)).

In Fig. 36.5 the detuning of the tone on F = 1 is a setting too. In pure light and a steady field the pulses on |1,−1⟩ then reach <!--v:end_default-->0.00051<!--/v--> and those on |1,0⟩ <!--v:zero_default-->0.0025<!--/v-->. A field that scatters by 50 mG along the fiber raises the first to <!--v:end_mG50-->0.018<!--/v--> and leaves the second as they are (Fig. 36.5b). At 10 dB the first reach <!--v:end_10-->0.021<!--/v--> and the second <!--v:zero_10-->0.0031<!--/v-->, since their light holds both polarizations from the start (Fig. 36.5c). In impure light the Raman beams are ellipses. Their circular parts shift |1,−1⟩ against |2,−1⟩, and the frequency of the beams follows this shift on the axis. Pulses on |2,−2⟩ → |3,−2⟩ of ⁸⁵Rb reach <!--v:heavy_default-->0.0034<!--/v-->.

A field across the fiber turns the axis of the atoms, and the pumping light then has parts of every polarization. With 100 mG the estimate of the two pairs rises by a factor of <!--v:across_end_100-->1.3<!--/v--> and <!--v:across_zero_100-->1.1<!--/v-->, and with 300 mG by <!--v:across_end_300-->3.5<!--/v--> and <!--v:across_zero_300-->1.7<!--/v-->.

The area of the pulse has an edge above the settings found. With 10 percent more the estimate of the pulses on |1,−1⟩ rises from <!--v:area_end_100-->0.00047<!--/v--> to <!--v:area_end_110-->0.00095<!--/v-->, and with 20 percent more to <!--v:area_end_120-->0.0048<!--/v-->. A pulse of this area turns the atoms of n = 6 and above on the axis by nearly a whole period, and at most <!--v:turned_end_120-->12<!--/v--> percent of them change their sublevel. With 20 percent less the estimate is <!--v:area_end_80-->0.00052<!--/v-->. A laboratory should therefore aim 10 to 15 percent below the area of the search.

## Errors of the light and of the field

![The mean occupation of two schemes of Raman cooling and of two clouds of EIT cooling in impure light, with an error of the field and with Raman beams of another power](images/fig6_errors.png)

*__Fig. 36.6. Errors of the light and of the field__ for the clouds from 200/30 µK, with every other setting held. (a) Light with the opposite circular polarization at the extinction ratio given. (b) The error of the field in the worse direction. (c) The Rabi frequency of the Raman beams.*

With the settings of pure light the pulses of one frequency reach <!--v:e_db20_one_frequency-->0.0032<!--/v--> at 20 dB and <!--v:e_db10_one_frequency-->0.024<!--/v--> at 10 dB (Fig. 36.6a). The design of chapter 13 has <!--v:eit_db20-->0.041<!--/v--> and <!--v:eit_db10-->0.23<!--/v--> with its settings held. Settings optimized for 10 dB lower ⟨n⟩ of the pulses to <!--v:end_10-->0.021<!--/v-->. The stretched pair of EIT cooling then reaches <!--v:own_pair-->0.0085<!--/v--> and the clock pair <!--v:own_clock-->0.053<!--/v--> ([chapter 14](../14_polarization/README.md#optimized-light-at-each-purity)). The tone on F = 1 → F′ = 1 causes this rise. With the opposite polarization in this tone alone ⟨n⟩ at 20 dB is <!--v:e_db20_on1_one_frequency-->0.0029<!--/v-->, and with it in the other two tones <!--v:e_db20_on2_one_frequency-->0.0012<!--/v-->.

The transition |1,−1⟩ → |2,−1⟩ moves by 1.4 kHz/mG. An error of the field of 20 mG leaves ⟨n⟩ as it is, and one of 50 mG raises it to <!--v:e_mG-50_one_frequency-->0.0084<!--/v--> in the worse direction (Fig. 36.6b). The clock pair of EIT cooling tolerates a gauss. A change of the Rabi frequency by 20 percent has no effect within the errors (Fig. 36.6c).

The Raman beams carry <!--v:beam_one_frequency-->0.32<!--/v--> mW each in the fiber, 500 GHz below the D2 line. A generator has to time the cycles and to update the amplitude of every pulse each microsecond. With an update every 2 µs ⟨n⟩ rises to <!--v:e_update2_one_frequency-->0.0092<!--/v-->, since the spectrum of the pulse then repeats every 500 kHz and reaches the blue sidebands. The three pumping tones come from the D2 laser. The thermometry of [chapter 30](../30_thermometry_claims/README.md) uses the same two beams.

An atom scatters <!--v:photons_d2_tone_default-->48<!--/v--> photons in the design of chapter 13 and <!--v:photons_one_frequency_default-->11<!--/v--> with the pulses.

Both methods are computed here without noise of the lasers, of the lattice and of the field, and with one atom in each site. Their ⟨n⟩ is the limit that the light and the motion set. Raman sideband cooling in a fiber has measured 0.25, with 120 longer pulses in another lattice [1]. Whether EIT cooling or Raman pulses come closer to their limits is a question for the experiment.

## References

1. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
2. V. Vuletić, C. Chin, A. J. Kerman, and S. Chu, Phys. Rev. Lett. **81**, 5768 (1998).
3. A. J. Kerman, V. Vuletić, C. Chin, and S. Chu, Phys. Rev. Lett. **84**, 439 (2000).
