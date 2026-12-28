# 40. Uses of the cooled cloud

<!-- begin nav -->
[← 39. A lattice of circular light](../39_circular_lattice/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [41. The sequences of the experiment →](../41_sequences/README.md)
<!-- end nav -->

Cold atoms in a hollow-core fiber store light, sense forces and make photons interact. This chapter takes the cloud of the design to build now and computes what the axial ground level is worth for each of these uses. It also names the further step that each use needs, and the property that limits it then.

The gain depends on the use (Fig. 40.1). Circular lattice light gives a memory with both beams from one end a factor of 160, with or without the cooling. A sensor of heating gains a factor of 19 from the cooling alone. The motion across the core, which this cooling leaves as it is, is the next limit of an interferometer.

![The gain of six uses of the cloud over the cloud as loaded, after the cooling and with a further step, and what limits each use then](images/fig1_uses.png)

*__Fig. 40.1. Six uses of the cloud.__ The gain over the cloud as loaded, with the values themselves, after 10 ms of cooling with one laser (circles) and with one further step (filled diamonds). An open diamond has this step without the cooling.*

## Release and interferometers

![The distribution of the axial velocities after the release of the atoms, and the part of the atoms that a pulse moves against its duration](images/fig2_release.png)

*__Fig. 40.2. The atoms after the release.__ (a) The axial velocities when the lattice is switched off or lowered slowly, and those of a thermal cloud at 1.1 µK. (b) The part of the atoms that a π pulse of two photons at 780 nm from opposite ends moves, for atoms on the axis. The thin line marks 20 µs.*

An atom interferometer splits and recombines each atom with pulses of two photons from opposite ends. It has worked in a hollow-core fiber [1]. A pulse moves the atoms whose Doppler shift lies within its spectrum. When the lattice is switched off after the cooling, the zero-point motion remains, with <!--v:v_cooled-->23.9<!--/v--> mm/s rms.

A lattice that is lowered slowly does better. The atoms of the axial level n then spread over the Brillouin zone n + 1, which ends n + 1 recoils of a lattice photon from rest. Nearly all the cooled atoms therefore move by less than one recoil, <!--v:recoil-->4.3<!--/v--> mm/s. Their axial temperature is <!--v:T_low-->77<!--/v--> nK, whereas the cloud as loaded ends at <!--v:T_loaded_low-->2.9<!--/v--> µK in the same way. In free space EIT cooling and a slow release have brought ⁸⁵Rb to 100 nK [3].

A pulse of 20 µs moves <!--v:moved_low-->93<!--/v--> percent of these atoms. Of the cloud as loaded it moves <!--v:moved_loaded_low-->47<!--/v--> percent after the same lowering and <!--v:moved_loaded-->14<!--/v--> percent when the lattice is switched off. Gray molasses and a delta kick have reached 1.1 µK in a fiber [2], where the same pulse would move <!--v:moved_thermal-->54<!--/v--> percent. The lattice has to fall with the atoms while it is lowered. The difference of its two frequencies changes by <!--v:chirp-->18<!--/v--> kHz per ms for this, which the modulators of a conveyor belt can give.

The motion across the core limits the interferometer next. The two beams of the pulse have the profile of the mode, so that no pulse moves more than <!--v:across-->76<!--/v--> percent of the atoms on orbits at 200 µK. The guide also becomes shallower. When one lattice beam goes out, the other one holds a quarter of the depth, and <!--v:stay_quarter-->54<!--/v--> percent of the atoms stay. Four times its power would hold them all.

## A sensor of heating

![The atoms to count for a change of the mean axial occupation against this occupation, and the smallest rate of heating against the number of runs](images/fig3_sensing.png)

*__Fig. 40.3. The cloud as a sensor.__ (a) The atoms to count for a change of ⟨n⟩ by 0.01 equal to the counting error. (b) The smallest rate of heating with 10⁴ atoms in each run, and the intensity noise of the lattice that it stands for.*

After the cooling the atoms can wait in the lattice while its noise heats them. The heating shows as atoms above the ground level. In a cold cloud these are few, so that a small change stands out (Fig. 40.3a). The same change takes <!--v:ratio-->380<!--/v--> times more atoms in the cloud as loaded.

With 10⁴ atoms and a wait of 100 ms, one run resolves an intensity noise of −<!--v:noise_1-->133<!--/v--> dB/Hz at <!--v:twice-->602<!--/v--> kHz, twice the axial frequency [4]. A hundred runs reach −<!--v:noise_100-->143<!--/v--> dB/Hz. For a lattice that shakes along the fiber, one run stands for <!--v:shake-->3<!--/v--> × 10⁻¹⁵ m/Hz<sup>1/2</sup> at <!--v:axial-->301<!--/v--> kHz. The atoms thus measure the noise of the guided light where they sit, which no detector outside the fiber does. The [thermometry](../35_repeated_pulses/README.md) that counts every atom above the ground level reads this change without a model.

## Rydberg excitation

![The coherence of a Rydberg excitation against the time for three clouds, and the blockade radius against the Rydberg level](images/fig4_rydberg.png)

*__Fig. 40.4. Rydberg levels in the fiber.__ (a) The coherence of an excitation with photons of 780 and 480 nm from opposite ends, with the lattice off. (b) The blockade radius of two atoms in the level nS for a linewidth of 1 MHz, from the quantum defects of rubidium [5].*

Photons interact strongly in a gas when one of them excites an atom to a Rydberg level and blocks the excitation of its neighbors. Cold Rydberg atoms have been observed in a hollow-core fiber [6]. The lattice is off during the excitation, since its light repels these levels. The axial velocities then blur the phase that the two photons leave in the atoms.

The coherence lasts <!--v:ryd_loaded-->3.7<!--/v--> µs in the cloud as loaded and <!--v:ryd_cooled-->8.4<!--/v--> µs after the cooling, with the lattice switched off. A slow lowering takes these times to <!--v:ryd_loaded_low-->13<!--/v--> and <!--v:ryd_low-->73<!--/v--> µs. At n = 100 the blockade radius is <!--v:radius_100-->20<!--/v--> µm, as large as the mode. The blocked spheres then form a single chain along the fiber.

Stray electric fields from the walls limit the level. The polarizability of 100S is <!--v:alpha_100-->6.2<!--/v--> GHz/(V/cm)², so that a field of 10 mV/cm moves it by <!--v:stark_100-->0.3<!--/v--> MHz. In a fiber with a core of 60 µm the shift of the level 29S corresponds to a field of 2.0 ± 1.3 V/cm [6]. The same field would move 100S by more than the distance to its neighbors. This field therefore has to be measured first, with a low level.

The optical depth within one sphere is still missing. A cloud of the optical depth 100 on a length of 1 cm has <!--v:depth_reach-->0.3<!--/v--> within the diameter of a sphere at n = 90, and an interaction between single photons takes more than 1. A smaller mode alone gives no more, since its lattice captures fewer atoms ([implementations](../../docs/IMPLEMENTATIONS.md#the-fiber)).

## Motional states

Schrödinger cat states of the axial motion have been prepared with 15000 atoms in a fiber at once [7]. Every atom outside the ground level is an error there, <!--v:P_loaded-->69<!--/v--> percent of the cloud as loaded and 2.4 percent after the cooling. Ten cycles of Raman pulses bring it to 0.20 percent ([chapter 37](../37_best_scheme/README.md)). The atoms that share a site limit it then, since their collisions heat ([chapter 23](../23_density/README.md)).

The [memory](../39_circular_lattice/README.md) has a chapter of its own. [Applications](../../docs/APPLICATIONS.md) sets these numbers beside published experiments, and [implementations](../../docs/IMPLEMENTATIONS.md) says what each way to build the setup takes.

## References

1. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
2. Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
3. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
4. M. E. Gehm, K. M. O'Hara, T. A. Savard, and J. E. Thomas, Phys. Rev. A **58**, 3914 (1998).
5. W. Li, I. Mourachko, M. W. Noel, and T. F. Gallagher, Phys. Rev. A **67**, 052502 (2003).
6. M. Langbecker, M. Noaman, N. Kjærgaard, F. Benabid, and P. Windpassinger, Phys. Rev. A **96**, 041402(R) (2017).
7. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
