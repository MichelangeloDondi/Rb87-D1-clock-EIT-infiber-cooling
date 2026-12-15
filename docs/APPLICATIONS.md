# Applications

[← README](../README.md) · [Index](../INDEX.md)

In a hollow-core fiber, a guided mode overlaps a cold atomic ensemble over millimeters to centimeters. The guided mode can thus couple the ensemble to traveling photons without a cavity. The atom number and transverse distribution determine the optical depth. Internal-state preparation and motional dephasing affect the storage and retrieval of light.

The quantum-trajectory model predicts that EIT cooling brings a thermal cloud at 200/30 µK (radial/axial) to ⟨n⟩ = <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> in 10 ms ([chapter 10](../10_trajectories/README.md)). Raman sideband cooling inside a hollow-core fiber has reached ⟨n⟩ = 0.25 [6]. The comparison below separates the quantities set by the motional populations from those set by the spatial confinement. Under ideal counting and a residual of 10⁻⁴ in F = 2, the proposed Raman spectroscopy needs about <!--v:th_atoms_pred-->5.7 × 10³<!--/v--> atoms per point of its spectrum. Its reading ⟨n⟩_R of this cloud then has a statistical uncertainty of ±<!--v:th_precision-->20<!--/v--> percent ([sideband thermometry](THERMOMETRY.md)). The distribution of motional populations and detector noise also affect the estimate.

## Experiments with cold atoms inside hollow-core fibers

| Result | Reference |
|---|---|
| Slow light and all-optical switching at low light levels | [1] |
| Lamb–Dicke spectroscopy toward a fiber-based lattice clock | [2] |
| An atom interferometer guided by the fiber | [3] |
| Hyperfine superpositions carried over a centimeter and kept for hundreds of milliseconds | [4] |
| Light stored for more than 50 ms by EIT | [5] |
| About 15000 motional Schrödinger cat states, after Raman sideband cooling to ⟨n⟩ = 0.25 | [6] |
| Gray molasses and delta-kick cooling to about 1 µK, which made the guided interferometer three orders of magnitude more sensitive | [7] |
| Rydberg EIT with cold atoms | [8] |

## Comparison with measured Raman sideband cooling

| | Measured in a fiber [6] | Predicted here ([chapter 10](../10_trajectories/README.md)) |
|---|---|---|
| Atom and lattice | ⁸⁵Rb in an 821 nm lattice | ⁸⁷Rb in a 1064 nm lattice |
| Cooling | Raman sideband cooling, 120 cycles of pulses | EIT cooling, continuous for 10 ms |
| Axial frequency ω_z/2π | 400 kHz | 301 kHz on the axis |
| ⟨n⟩ before and after | 3.3 and 0.25 | 2.5 and 1.8 × 10⁻² |
| Atoms outside the axial ground level | 20 percent, for a thermal distribution | 1.5 percent |

The table sets a computed number beside a measured one, in another isotope and lattice. The design aims an order of magnitude below the present benchmark. The model follows the 51.7 percent of the thermal distribution that is bound in the inner core, and 97.9 percent of them stay trapped ([which atoms](LIMITATIONS.md#cloud-selection-in-chapters-810)). This share is set by the cut of the model and is distinct from a loading efficiency. [From prediction to measurement](MEASUREMENT.md) lists the measurements that would test the prediction.

## Motional populations and spatial confinement

An order of magnitude in ⟨n⟩ changes some quantities by orders of magnitude and others by a few percent. The table compares thermal distributions in a site of this lattice on the axis. It gives them before the cooling, at the benchmark and at the prediction. For N atoms prepared independently, the probability that all of them start in the axial ground level is

```math
P_\mathrm{all} = P_0^{N}, \qquad P_0 = \frac{1}{1 + \langle n\rangle}. \qquad (1)
```

| Quantity of a thermal distribution | ⟨n⟩ = 2.5, as loaded | ⟨n⟩ = 0.25, benchmark | ⟨n⟩ = 0.018, predicted | What it sets |
|---|--:|--:|--:|---|
| Population outside the ground level, ⟨n⟩/(1 + ⟨n⟩), equal to the ratio of the red to the blue sideband for a weak probe and one coupling for all atoms | 0.71 | 0.20 | 0.018 | the error of a protocol that starts in the ground level |
| All of 10 independent atoms in the ground level, Eq. (1) | 4 × 10⁻⁶ | 0.11 | 0.84 | protocols on several atoms at once |
| All of 100 independent atoms in the ground level, Eq. (1) | 4 × 10⁻⁵⁵ | 2 × 10⁻¹⁰ | 0.17 | the same, for a larger register |
| Standard deviation of the occupation, [⟨n⟩(1 + ⟨n⟩)]^1/2 | 3.0 | 0.56 | 0.14 | the spread of a shift linear in n, such as the part of a differential light shift set by the axial level |
| Root-mean-square position over its zero-point value, (1 + 2⟨n⟩)^1/2 | 2.45 | 1.22 | 1.02 | the localization of each atom along the mode |
| Static motional factor of a spin wave of wave vector 2k, exp[−(2η)²(1 + 2⟨n⟩)] | 0.75 | 0.93 | 0.95 | the overlap of a spin wave written by counter-propagating beams with the thermal motion, before any storage dynamics |

The improvement grows with the number of atoms that a protocol needs in the ground level together. For a register of a hundred atoms the probability rises from 2 × 10⁻¹⁰ at the benchmark to 0.17. The table takes each occupation as thermal. Chapter 10's own distribution has P₀ = 0.985, which gives 0.86 and 0.21 for the two registers. Quantities set by the position change less, since the lattice already holds each atom deep in the Lamb–Dicke regime (η = 0.11 for one D1 photon on the axis). The static factor of a counter-propagating spin wave rises from 0.75 to 0.95. What a memory keeps after a storage time also depends on the motion during it. In a harmonic site the spin wave revives at each axial period, and the spread of ω_z across the core damps these revivals. This page does not compute them.

## Applications of axial cooling

The directions are ordered from the one the cooling serves most directly. Each row gives what the cooling would add and what would remain to be solved.

| Direction | What the cooling would add | What would remain |
|---|---|---|
| **Motional quantum states.** Cat states and squeezed states of the motion of each atom, on thousands of atoms in one mode [6, 9] | The preparation error from the initial state falls from 20 to 1.5 percent. Ten independent atoms all start in the ground level with a probability of 84 percent, against 11 percent at the benchmark. In free space imperfect ground-state cooling was one cause that kept the squeezing below its ideal value [9] | The radial motion, which changes the axial frequency of each atom. Part V of the [planned chapters](../planned/README.md) changes the profiles that cause it |
| **The atoms as in-situ probes of the fiber.** The atoms read the noise of the guided light where they sit, averaged over the cloud. The cooling is switched off for a wait, and ⟨n⟩ is read from the sideband ratio | Intensity noise heats at twice the axial frequency and pointing noise at the axial frequency [11]. The atoms also see the relative phase of the two lattice beams, which moves the sites. Changing the lattice depth tunes both frequencies. From ⟨n⟩ = 0.018 a heating of 0.01 quanta raises the red sideband by half of its value, against 3 percent from 0.25 | The precision of the sideband measurement ([sideband thermometry](THERMOMETRY.md#counting-statistics-and-occupation-sensitivity)). Intensity noise heats in proportion to the energy of the atom and pointing noise at a constant rate [11]. The dependence of the rate on ⟨n⟩ separates the two |
| **An atom–photon interface in one guided mode.** EIT memories and links between stationary atoms and photons that leave in a fiber mode [5] | 85 percent of the trapped atoms end in \|1,−1⟩, the initial state of an EIT memory on the clock pair with a signal of the polarization of the probe. The spread of a light shift linear in the axial level narrows fourfold against the benchmark | Storage in [5] was limited by differential light shifts and stray fields. The radial profiles of the light and of the atoms reduced its efficiency, a few percent, by more than a factor of two. Part V targets these profiles |
| **Collective emission along the fiber.** Superradiance, subradiance and the transport of excitations between ensembles coupled by a waveguide [14] | On the axis the rms spread of the axial position is 14 nm, a ninth of the reduced wavelength λ/2π of the D1 line. The lattice as loaded spreads it over 34 nm | The radial spread of the atoms across the mode, which spreads their coupling to it. The lattice period of 532 nm is not a multiple of half the D1 wavelength, so the column has no Bragg order along the fiber |
| **Rydberg physics in the fiber.** Interactions between photons through Rydberg states | Axial cooling narrows the initial distribution of positions within each lattice site. The lifetime of a stored excitation also depends on the motion after excitation | The 1064 nm lattice can expel a Rydberg atom from a site, since the ponderomotive energy of its electron is highest at an intensity maximum. A 1064 nm lattice inverted right after the excitation trapped Rydberg atoms of ⁸⁵Rb [16]. Rydberg EIT inside a fiber decayed faster than outside and was shifted by 2.2 MHz, which points to the fields of the wall [8]. The radial motion sets the distance to the wall. The effect of one excitation on transmission depends on its overlap with the atoms sampled by the guided mode |
| **A quantum gas in one guided mode.** In free space a quantum gas formed in less than 10 ms, starting with EIT cooling in a lattice [10] | The axial motion would start below the occupation of 0.17 reached in [10]. Inside the fiber the radial motion has been cooled to about 1 µK [7] | The radial motion, which this design leaves at its initial temperature. Our group studies its cooling with the LP11 and LP21 modes |
| **Inertial sensing.** Atom interferometers guided along the fiber [3, 7] | Every atom localized in its site at the start | The ground level leaves each atom a momentum spread of several photon momenta. Whether it is the best start for an interferometer is the question of the [planned chapter on delta-kick cooling](../planned/31_delta_kick.md) |

**Conditional transmission and retrieval.** Šumarac et al. observed coherent exchange beyond the blockade radius for a resonant pair of Rydberg states in adjacent ensembles [15]. Exchange can move the stored excitation. A test in the fiber would compare probe transmission with and without a stored excitation as the control power varies. A second comparison would measure retrieval into the original mode with the probe on and off, at equal storage time under the same control light. A dark hold of the same length measures the decay during storage. A change of retrieval can also come from dephasing or from a mismatch of the modes. A prediction for this geometry requires the radial atomic density and the measured probe and control profiles.

## Experimental requirements for a fiber node

The table lists the measurements needed to evaluate a fiber node. The open steps are also listed in [Limitations](LIMITATIONS.md).

| Step | Where it stands | What would decide it |
|---|---|---|
| **Atoms in the lattice** | Trapped above the fiber tip ([Apparatus](APPARATUS.md)) | The transport into the core |
| **Atoms in the core** | Transport by the moving lattice under test | The number and temperature of the atoms after the transport, which set the start of chapter 10 |
| **Axial ground state** | Predicted, ⟨n⟩ = <!--v:c10_n10-->1.8 × 10⁻²<!--/v--> after 10 ms ([chapter 10](../10_trajectories/README.md)) | Raman sideband spectroscopy inside the fiber ([sideband thermometry](THERMOMETRY.md), [from prediction to measurement](MEASUREMENT.md)) |
| **The same cooling across the core** | The cloud ends <!--v:cloud_factor-->3.5<!--/v--> times above one atom on the axis | Two tones on the AOM (Part IV) and flat profiles of the light and the lattice (Part V) of the [planned chapters](../planned/README.md) |
| **Radial motion** | Left at its initial temperature by this design | Radial cooling with the LP11 and LP21 modes, studied in our group |
| **A long-lived qubit** | 85 percent of the trapped atoms in \|1,−1⟩ after the cooling at +55 mG | A ramp of the field to 3.23 G, where the clock pair is insensitive to the field to first order [12] |
| **Storage and retrieval of a photon** | Shown in a fiber with an efficiency of a few percent [5] | The radial profiles, which the two steps above address |

## Transfer to other trapping geometries

The model applies beyond one fiber. Chapters 0 to 7 describe one ⁸⁷Rb atom in a lattice site. Its hyperfine, Zeeman and lattice Stark shifts on the D1 line are diagonalized together. They carry over to any site of known depth and field, in a free-space lattice or an optical tweezer. Chapters 8 to 10 add a cloud across a beam of varying intensity and follow it by quantum trajectories. These are also the elements of an EIT interface. They include dark states, light shifts that vary across a mode and the Raman couplings that a tilted field opens. The [planned chapters](../planned/README.md) also treat the D2 line, ⁸⁵Rb and Cs. They compare the results with free space.

## Design constraints for atom–photon interfaces

This work is part of the EU project CRYST³ [13], which aims at cold atoms hermetically sealed inside a microstructured optical fiber for compact quantum sensors. Five choices aim the design at the uses above.

| Choice | What it gives |
|---|---|
| **The clock pair** | The Λ system uses \|F = 1, m_F = −1⟩ and \|F = 2, m_F = +1⟩. At 3.23 G their splitting is insensitive to the field to first order, and their coherence has lasted more than a second on an atom chip [12]. The cooling at +55 mG leaves 86 percent of the trapped atoms in this pair |
| **Continuous cooling** | All the cooling tones stay on throughout the cooling, with no pulse sequence adapted to the cloud ([cooling scheme](../DESIGN.md#cooling-scheme)). The same atoms can be cooled again between measurements |
| **One laser** | One laser and two modulators give all four tones, phase coherent by construction ([frequency generation](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). Such light suits a sealed and compact device |
| **The radial profile as the main cost** | In chapter 10 the cloud ends <!--v:cloud_factor-->3.5<!--/v--> times above one atom on the axis, from a higher initial temperature. Light and a lattice that vary across the core are expected to cause most of this ([chapter 8](../08_cloud/README.md#cooling-across-the-core)). Similar profiles reduced the efficiency of the memory of [5] by more than a factor of two. Parts IV and V of the [planned chapters](../planned/README.md) address them |
| **A testable prediction** | The proposed Raman sideband spectroscopy compares the spectra of the atoms in \|1,−1⟩ with those the model computes, which give ⟨n⟩ and the axial frequency ([sideband thermometry](THERMOMETRY.md)). With the initial occupations, the number of surviving atoms bounds how much the escape of hot atoms lowers ⟨n⟩ ([from prediction to measurement](MEASUREMENT.md#selective-loss-and-the-axial-occupation)) |

## References

1. M. Bajcsy, S. Hofferberth, V. Balic, T. Peyronel, M. Hafezi, A. S. Zibrov, V. Vuletić, and M. D. Lukin, Phys. Rev. Lett. **102**, 203902 (2009).
2. S. Okaba, T. Takano, F. Benabid, T. Bradley, L. Vincetti, Z. Maizelis, V. Yampol'skii, F. Nori, and H. Katori, Nat. Commun. **5**, 4096 (2014).
3. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Sci. Adv. **4**, e1701723 (2018).
4. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Phys. Rev. Lett. **122**, 163901 (2019).
5. W. S. Leong, M. Xin, C. Huang, Z. Chen, and S.-Y. Lan, Phys. Rev. Research **2**, 033320 (2020).
6. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
7. Y. Wang, S. Chai, T. Billotte, Z. Chen, M. Xin, W. S. Leong, F. Amrani, B. Debord, F. Benabid, and S.-Y. Lan, Phys. Rev. Research **4**, L022058 (2022).
8. M. Langbecker, M. Noaman, N. Kjærgaard, F. Benabid, and P. Windpassinger, Phys. Rev. A **96**, 041402(R) (2017).
9. W. S. Leong, M. Xin, Z. Chen, Y. Wang, and S.-Y. Lan, Phys. Rev. Lett. **131**, 193601 (2023).
10. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
11. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
12. P. Treutlein, P. Hommelhoff, T. Steinmetz, T. W. Hänsch, and J. Reichel, Phys. Rev. Lett. **92**, 203005 (2004).
13. CRYST³, EU project 964531, [cryst3.com](https://www.cryst3.com).
14. M. Fasser, L. Ostermann, H. Ritsch, and C. Hotter, Optica Quantum **2**, 397 (2024).
15. T. Šumarac et al., [Phys. Rev. X, accepted (2026)](https://doi.org/10.1103/bm5h-5jpx).
16. S. E. Anderson, K. C. Younge, and G. Raithel, Phys. Rev. Lett. **107**, 263001 (2011).
