# 40. Uses of the cooled cloud

<!-- begin nav -->
[← 39. A lattice of circular light](../39_circular_lattice/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [41. The sequences of the experiment →](../41_sequences/README.md)
<!-- end nav -->

Cold atoms in a hollow-core fiber store light and sense forces. This chapter takes the cloud of the design to build now, in light with an extinction ratio of 20 dB, and computes what the axial ground level is worth for each of these uses. It also names the further step that each use needs, and what stands against the gain.

The gain depends on the use (Fig. 40.1). Circular lattice light gives a memory with both beams from one end a factor of <!--v:gain_memory-->220<!--/v-->, with or without the cooling. An interferometer needs the cooling and a slow release together. A sensor of heating gains a factor of <!--v:gain_sensor-->8.1<!--/v--> from the cooling and most with one atom in each site, since the atoms of a shared site heat each other.

![The gain of five uses of the cloud over the cloud as loaded, after the cooling and with a further step, and the trade-off of each use](images/fig1_uses.png)

*__Fig. 40.1. Five uses of the cloud.__ The gain over the cloud as loaded, with the values themselves, after 10 ms of cooling with one laser (circles) and with one further step (filled diamonds). An open diamond has this step without the cooling. The sensor stands for a cloud of 1.1 mm rms length with the best number of atoms, and for 10⁴ atoms with one in each site.*

## Release and interferometers

![The distribution of the axial velocities after the release of the atoms, and the part of the atoms that a pulse moves against its duration](images/fig2_release.png)

*__Fig. 40.2. The atoms after the release.__ (a) The axial velocities when the lattice is switched off or lowered slowly, and those of a thermal cloud at 1.1 µK. (b) The part of the atoms that a π pulse of two photons at 780 nm from opposite ends moves, for atoms on the axis. The thin line marks 20 µs.*

An atom interferometer splits and recombines each atom with pulses of two photons from opposite ends. It has worked in a hollow-core fiber [1]. A pulse moves the atoms whose Doppler shift lies within its spectrum. When the lattice is switched off after the cooling, the zero-point motion remains, with <!--v:v_cooled-->23.8<!--/v--> mm/s rms.

A lattice that is lowered slowly does better. The atoms of the axial level n then spread over the Brillouin zone n + 1, which ends n + 1 recoils of a lattice photon from rest. Nearly all the cooled atoms therefore move by less than one recoil, <!--v:recoil-->4.3<!--/v--> mm/s. Their axial temperature is <!--v:T_low-->75<!--/v--> nK, whereas the cloud as loaded ends at <!--v:T_loaded_low-->2.9<!--/v--> µK in the same way. In free space EIT cooling and a slow release have brought ⁸⁵Rb to 100 nK [3].

A pulse of 20 µs moves <!--v:moved_low-->93<!--/v--> percent of these atoms. Of the cloud as loaded it moves <!--v:moved_loaded_low-->47<!--/v--> percent after the same lowering and <!--v:moved_loaded-->14<!--/v--> percent when the lattice is switched off. Gray molasses and a delta kick have reached 1.1 µK in a fiber [2], where the same pulse would move <!--v:moved_thermal-->54<!--/v--> percent. The lattice has to fall with the atoms while it is lowered. The difference of its two frequencies changes by <!--v:chirp-->18<!--/v--> kHz per ms for this, which the modulators of a conveyor belt can give.

The motion across the core limits the interferometer next. The two beams of the pulse have the profile of the mode, so that no pulse moves more than <!--v:across-->76<!--/v--> percent of the atoms on orbits at 200 µK. The guide also becomes shallower. When one lattice beam goes out, the other one holds a quarter of the depth, and <!--v:stay_quarter-->54<!--/v--> percent of the atoms stay. Four times its power would hold them all.

## A sensor of heating

![The atoms to count for a change of the mean axial occupation against this occupation, and the smallest rate of heating against the number of atoms](images/fig3_sensing.png)

*__Fig. 40.3. The cloud as a sensor.__ (a) The atoms to count for a change of ⟨n⟩ by 0.01 equal to the counting error, in thermal clouds. (b) The smallest rate of heating that one run resolves with a wait of at most 100 ms, against its number of atoms. The lattice shakes along the fiber, or the intensity of its light fluctuates (dash-dotted). The dotted line stands for one atom in each site, the other lines for a cloud with the rms length of the molasses and its collisions.*

After the cooling the atoms can wait in the lattice while its noise heats them. In a cold cloud few atoms are above the ground level, so that a small change stands out (Fig. 40.3a). It takes <!--v:ratio-->460<!--/v--> times more atoms in the cloud as loaded.

The atoms of a shared site heat each other as well. Their collisions turn motion across the core into axial quanta, <!--v:share_heat-->19<!--/v--> per second for each partner ([chapter 23](../23_density/README.md#the-collisions-between-the-atoms-of-a-site)). A collision leaves <!--v:share_stay-->45<!--/v--> percent of the atoms in the ground level. In 10 ms each partner therefore lifts <!--v:share_lift-->5<!--/v--> percent of the atoms above it.

More atoms lower the counting error and raise this background (Fig. 40.3b). The best cloud of 1.1 mm holds about <!--v:share_best-->2500<!--/v--> atoms, and <!--v:share_low-->1000<!--/v--> to <!--v:share_high-->6000<!--/v--> atoms come within a tenth of it. In one run it resolves <!--v:share_rate-->0.11<!--/v--> quanta per second of a lattice that shakes along the fiber, by <!--v:shake_best-->6.8 × 10⁻¹⁵<!--/v--> m/Hz<sup>1/2</sup> at <!--v:axial-->301<!--/v--> kHz. Clouds of other densities measure this background.

Intensity noise at <!--v:twice-->602<!--/v--> kHz, twice the axial frequency, moves an atom by two levels at once [4]. The same number of quanta then lifts half as many atoms. The cloud resolves <!--v:share_noise-->0.20<!--/v--> quanta per second, or −<!--v:noise_best-->123<!--/v--> dB/Hz. With one atom in each site 10⁴ atoms would resolve −<!--v:noise_1-->130<!--/v--> dB/Hz.

No detector outside the fiber measures the noise where the atoms sit. The [thermometry](../35_repeated_pulses/README.md) that counts every atom above the ground level reads this change without a model.

## Rydberg excitation

Photons interact in a gas when one of them excites an atom to a Rydberg level that blocks its neighbors. In a fiber with a core of 60 µm the shift of the level 29S corresponds to an electric field of 2.0 ± 1.3 V/cm [5]. Higher levels move more in the same field, which has to be measured first. The study holds no estimate for this use.

## Figures of merit

![The part of the atoms that a pulse transfers and the smallest rate of heating against the mean axial occupation, and the light that a memory returns against the number of atoms](images/fig4_merit.png)

*__Fig. 40.4. Three figures of merit.__ (a) The part of the atoms on the axis that a π pulse of 20 µs transfers. (b) The smallest rate of heating that 10⁴ atoms resolve with a wait of 100 ms, Eq. (40.1), for one atom in each site of a lattice that shakes. (c) The largest part of a stored pulse of light that comes back, on the probe transition of each pair. In (a) and (b) the axial levels have thermal populations. The gray areas are the clock pair in the light of one laser from 20 to 10 dB, and the dotted lines the lowest value measured in a hollow-core fiber [6].*

One number tells how useful the atoms are for each use, and the occupation changes these numbers in different ways (Fig. 40.4). The interferometer depends on the axial velocities, and its curve flattens below ⟨n⟩ ≈ 0.1. A pulse transfers <!--v:merit_moved_measured-->86<!--/v--> percent of the atoms at the lowest value measured in a fiber, and <!--v:merit_moved_10-->92<!--/v--> to <!--v:merit_moved_20-->93<!--/v--> percent after the cooling with one laser. A still lower occupation adds one percent.

The sensor of heating gains from every further cooling. N atoms with one in each site of a lattice that shakes, whose levels are read without error before and after a wait t, resolve the rate

```math
\delta\dot{n} = \frac{1 + \langle n\rangle}{t} \left(\frac{2 \langle n\rangle}{N}\right)^{1/2}, \qquad (40.1)
```

which is <!--v:merit_rate_20-->0.022<!--/v--> to <!--v:merit_rate_10-->0.034<!--/v--> quanta per second with one laser and <!--v:merit_rate_measured-->0.089<!--/v--> at ⟨n⟩ = 0.25. The error of a motional state, ⟨n⟩ / (1 + ⟨n⟩), falls with the occupation as well. The light that a memory returns depends on the number of atoms, and the time that it holds the light on the polarization of the lattice ([chapter 39](../39_circular_lattice/README.md)).

## Motional states

Schrödinger cat states of the axial motion have been prepared with 15000 atoms in a fiber at once [6]. Every atom outside the ground level is an error there, <!--v:P_loaded-->69<!--/v--> percent of the cloud as loaded and <!--v:P_cooled-->2.0<!--/v--> percent after the cooling. In pure light ten cycles of Raman pulses bring it to 0.20 percent ([chapter 37](../37_best_scheme/README.md)). The atoms that share a site limit it then, since their collisions heat ([chapter 23](../23_density/README.md)).

The [memory](../39_circular_lattice/README.md) has a chapter of its own. [Applications](../../docs/APPLICATIONS.md) sets these numbers beside published experiments, and [implementations](../../docs/IMPLEMENTATIONS.md) says what each way to build the setup takes.

## References

1. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
2. Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
3. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
4. M. E. Gehm, K. M. O'Hara, T. A. Savard, and J. E. Thomas, Phys. Rev. A **58**, 3914 (1998).
5. M. Langbecker, M. Noaman, N. Kjærgaard, F. Benabid, and P. Windpassinger, Phys. Rev. A **96**, 041402(R) (2017).
6. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
