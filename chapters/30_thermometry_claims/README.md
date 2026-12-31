# 30. Raman thermometry in impure light

<!-- begin nav -->
[← 29. Magnetic noise and lattice polarization](../29_field_noise/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [31. ⁸⁵Rb in the same lattice →](../31_rubidium85/README.md)
<!-- end nav -->

A Raman pulse measures the atoms of one ground sublevel ([chapter 15](../15_raman_thermometry/README.md)). Impure cooling light leaves more atoms in the other sublevels, and these have a higher ⟨n⟩. The reading then lies below the ⟨n⟩ of the cloud. This chapter follows the two designs of the D2 line through light of several extinction ratios. It gives the sequence of one run, the value that the pulse measures after it, and the ⟨n⟩ that follows from this value.

## The sequence of one run

![The outputs of the control system during one run, from the end of the cooling to the count of the atoms](images/fig1_sequence.png)

*__Fig. 30.1. Sequence of one run after the cooling.__ Each row is an output of the control system. The ramp of the first drive takes the probe away, and the control and the pump then collect the atoms in one sublevel. The cooling is cut.*

The control system switches eleven outputs (Fig. 30.1). A field programmable gate array (FPGA) can hold the sequence, since no pulse is shorter than 10 µs and 1 µs is precise enough for every edge. Two parts add to the optics of [chapter 15](../15_raman_thermometry/README.md#optics-and-timing). An acousto-optic modulator (AOM) in front of the electro-optic one (EOM) switches the forward light. The light of the magneto-optical trap, on F = 2 → F′ = 3 and on F = 1 → F′ = 2, also enters the fiber. Each lattice beam has a modulator ([apparatus](../../docs/APPARATUS.md#optical-lattice-and-atom-loading)).

The first drive of the modulator falls to zero within 20 µs and takes the probe away. The dark state holds the part (Ω_p/Ω_c)² of each atom in the other sublevel of the pair. It then turns without a photon into the sublevel that the pulse addresses. For the collection of the atoms in this sublevel the control and the pump stay on for 200 µs more. They empty every other sublevel and leave the addressed sublevel nearly dark.

Light on F = 2 → F′ = 3 then removes the atoms left in F = 2. The lattice moves this transition up by <!--v:shift-->35<!--/v--> MHz at the antinodes on the axis. Light of thirty times the saturation intensity, 0.3 µW in the core and 20 MHz above the line of the free atom, frees <!--v:free-->99<!--/v--> percent of them in 100 µs. At about <!--v:velocity-->6<!--/v--> m/s they still give <!--v:seen-->17<!--/v--> percent of their signal in the count. An atom in F = 1 scatters <!--v:home_photons-->0.009<!--/v--> photons.

The Raman pulse follows with the detuning of the run. Its two beams run along the fiber, so that they drive |1,m⟩ → |2,m⟩ alone, and an extinction ratio of 20 dB in each lowers the Rabi frequency by at most <!--v:raman_loss-->2<!--/v--> percent. The other sublevels of F = 2 receive less than <!--v:raman_other-->10⁻⁴<!--/v--> of it. The lattice is off during the two counts, since it shifts the lines. The first counts the atoms in F = 2. The second follows light on F = 1 → F′ = 2 and counts all of them. The free atoms spread by about 10 µm meanwhile, and runs without the Raman pulse calibrate the ratio of the two counts.

## Atoms outside the addressed sublevel

![The share of the atoms outside the addressed sublevel and the mean occupation of all the atoms and of those inside, against the extinction ratio](images/fig2_clouds.png)

*__Fig. 30.2. The two clouds in impure light__ after 10 ms of cooling. The bars reach from one orientation of the ellipse to the other. At 15 and 10 dB the stretched pair has the weak line of [chapter 27](../27_dark_states/README.md) and the clock pair a third of its pump. (a) The atoms outside the addressed sublevel, |1,−1⟩ for the clock pair and |1,+1⟩ for the stretched pair. (b) ⟨n⟩ of all the atoms and, as dotted lines, of those in the addressed sublevel.*

In pure light <!--v:out_d2_tone_pure-->4.0<!--/v--> percent of the atoms of the clock pair and <!--v:out_d2_stretched_pure-->2.7<!--/v--> percent of the stretched pair on the D2 line are outside the addressed sublevel. At 20 dB these shares are <!--v:out_d2_tone_20-->5.8<!--/v--> and <!--v:out_d2_stretched_20-->6.6<!--/v--> percent, and at 10 dB <!--v:out_d2_tone_10-->22.0<!--/v--> and <!--v:out_d2_stretched_10-->20.0<!--/v--> percent (Fig. 30.2a). A cloud without a pump spreads over the sublevels in any light ([Fig. 12.4](../12_pump_laser/README.md#the-cloud-with-the-pump)).

The atoms outside have scattered photons more recently and have a higher ⟨n⟩. The pulse therefore gives an ⟨n⟩ below that of the cloud. Right after the cooling the reading at 20 dB is <!--v:ratio_d2_tone_20-->0.77<!--/v--> of ⟨n⟩ for the clock pair and <!--v:ratio_d2_stretched_20-->0.57<!--/v--> for the stretched pair.

## The measurement after the collection

![The reading of the Raman pulse over the mean occupation of all the atoms before and after the collection, and the share of the atoms addressed](images/fig3_readings.png)

*__Fig. 30.3. Collection and measurement.__ The ⟨n⟩ given by the pulse over ⟨n⟩ of all the atoms at the end of the cooling, (a) without the collection and (b) after it. (c) The atoms that the pulse addresses after the collection.*

The collection brings the hot atoms into the addressed sublevel, so that the pulse measures them as well. At 20 dB it then addresses <!--v:share_d2_tone_20-->96.8<!--/v--> percent of the atoms of the clock pair and <!--v:share_d2_stretched_20-->94.8<!--/v--> percent of the stretched pair (Fig. 30.3c). The reading rises to <!--v:ratio2_d2_tone_20-->1.00<!--/v--> and <!--v:ratio2_d2_stretched_20-->0.74<!--/v--> of ⟨n⟩.

The remaining difference comes from the pulse. Its Rabi frequency follows the profile of the mode, so that it weights the atoms near the axis, whose ⟨n⟩ is lower. It also saturates the red sideband of the hottest atoms. In pure light the pulse gives <!--v:cause_d2_tone-->0.88<!--/v--> of the ⟨n⟩ that the clock pair has after the collection in |1,−1⟩ and <!--v:cause_d2_stretched-->0.81<!--/v--> for the stretched pair. With a quarter of its area and the same axial levels at every distance it would give <!--v:cause_both_d2_tone-->0.96<!--/v--> and <!--v:cause_both_d2_stretched-->0.93<!--/v-->. The photons of the collection add a few thousandths of a quantum.

## Interpretation of the measured ⟨n⟩

![The uncertainty of the mean occupation of all the atoms against the number of atoms per point of the spectrum](images/fig4_claim.png)

*__Fig. 30.4. The uncertainty of ⟨n⟩__ of all the atoms at an extinction ratio of 20 dB. The counting noise falls with the number of atoms per point. The correction from the reading to ⟨n⟩ has an uncertainty of its own when the purity is known to be above 20 dB and no better.*

A measurement can make three statements, each with its own uncertainty. The first is the reading itself, ⟨n⟩_R of the atoms that the pulse addresses. It needs no model of the cooling. With 10⁴ atoms per point its uncertainty is <!--v:stat_d2_tone_10000-->8<!--/v--> percent for the clock pair and <!--v:stat_d2_stretched_10000-->18<!--/v--> percent for the stretched pair.

The second is ⟨n⟩ of all the atoms. The model gives the factor by which the reading has to be multiplied, <!--v:factor_d2_tone-->1.02 ± 0.05<!--/v--> for the clock pair and <!--v:factor_d2_stretched-->1.28 ± 0.27<!--/v--> for the stretched pair. Its uncertainty covers every extinction ratio above 20 dB and both orientations of the ellipse. With the counting noise it gives <!--v:whole_d2_tone_10000-->9<!--/v--> and <!--v:whole_d2_stretched_10000-->27<!--/v--> percent at 10⁴ atoms per point. In light of 10 dB the factor is <!--v:factor10_d2_tone-->1.25 ± 0.03<!--/v--> and <!--v:factor10_d2_stretched-->1.27 ± 0.04<!--/v-->.

The third is the share of the atoms that the statement covers. Runs without the Raman pulse count the atoms left in F = 2, and a Raman pulse on the carrier of |1,0⟩ → |2,0⟩ counts those left in |1,0⟩. The lines of the three sublevels of F = 1 are separated by 4.5 MHz at 3.23 G. The survival of the cooling belongs to this share, since the hottest atoms leave the trap and lower ⟨n⟩ of the others.
