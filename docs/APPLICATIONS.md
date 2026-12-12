# Applications

[← README](../README.md) · [Index](../INDEX.md)

A hollow-core photonic crystal fiber holds cold atoms in one guided mode over millimeters to centimeters. Every atom couples to the same light, and a photon emitted into the mode is already in a fiber. Such an ensemble is a cavity-free interface between stationary atoms and flying photons. It is also a one-dimensional medium for light. What it can do is set by three things. They are the number of atoms in the mode, their internal states and their motional states.

This study designs the cooling of the motion. Its quantum-trajectory model predicts that EIT cooling brings a thermal cloud at 200/30 µK (radial/axial) to ⟨n⟩ = 1.8 × 10⁻² in 10 ms ([chapter 10](../10_trajectories/README.md)). This is about fourteen times below the 0.25 measured in a fiber after Raman sideband cooling [6]. To our knowledge EIT cooling has not yet been shown inside a hollow-core fiber. This page sets out what the cooling would open and how much each use would gain. It also names what would still limit each one.

## What atoms inside the fiber have done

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

## The prediction against the measured benchmark

| | Measured in a fiber [6] | Predicted here ([chapter 10](../10_trajectories/README.md)) |
|---|---|---|
| Atom and lattice | ⁸⁵Rb in an 821 nm lattice | ⁸⁷Rb in a 1064 nm lattice |
| Cooling | Raman sideband cooling, 120 cycles of pulses | EIT cooling, continuous for 10 ms |
| Axial frequency ω_z/2π | 400 kHz | 301 kHz on the axis |
| ⟨n⟩ before and after | 3.3 and 0.25 | 2.5 and 1.8 × 10⁻² |
| Atoms outside the axial ground level | 20 percent, for a thermal distribution | 1.5 percent |

The comparison sets a computed number beside a measured one, in another isotope and lattice. It shows that the design aims an order of magnitude below the present benchmark. The model follows the 51.7 percent of the thermal distribution that is bound in the inner core, and 97.9 percent of them stay trapped ([which atoms](LIMITATIONS.md#the-cloud-of-chapters-8-to-10)). This share is a choice of the model and not a loading efficiency. The measurements that would test the prediction are in [From prediction to measurement](MEASUREMENT.md).

## What a tenfold lower ⟨n⟩ buys

A tenfold lower ⟨n⟩ does not improve every quantity tenfold. The table compares thermal distributions at the two occupations. For N atoms prepared independently, the probability that all of them start in the axial ground level is

```math
P_\mathrm{all} = P_0^{N}, \qquad P_0 = \frac{1}{1 + \langle n\rangle}. \qquad (1)
```

| Quantity of a thermal distribution | ⟨n⟩ = 0.25 | ⟨n⟩ = 0.018 | Gain | What it sets |
|---|--:|--:|--:|---|
| Population outside the ground level, ⟨n⟩/(1 + ⟨n⟩), equal to the ratio of the red to the blue sideband | 0.20 | 0.018 | 11 | the error of a protocol that starts in the ground level |
| All of 10 independent atoms in the ground level, Eq. (1) | 0.11 | 0.84 | 8 | protocols on several atoms at once |
| All of 100 independent atoms in the ground level, Eq. (1) | 2 × 10⁻¹⁰ | 0.17 | 8 × 10⁸ | the same, for a larger register |
| Standard deviation of the occupation, [⟨n⟩(1 + ⟨n⟩)]^1/2 | 0.56 | 0.14 | 4.1 | the spread of a shift linear in n, such as the part of a differential light shift set by the axial level |
| Root-mean-square position over its zero-point value, (1 + 2⟨n⟩)^1/2 | 1.22 | 1.02 | 1.2 | how well each atom is localized along the mode |
| Share of a stored spin wave of wave vector 2k that survives the motion, exp[−(2η)²(1 + 2⟨n⟩)] | 0.930 | 0.951 | 1.02 | the motional loss of a memory read out against the write direction |

The gain is large where the motional state itself is used, and grows with the number of atoms that must be prepared together. It is small where only the position of the atom matters. On the axis the lattice holds each atom deep in the Lamb–Dicke regime, with η = 0.11 for one photon of the D1 line. There a stored spin wave loses only a few percent to the motion even at ⟨n⟩ = 0.25. An interface gains from the cooling mainly through the internal state and the narrower spread of shifts.

## What it would open

The directions are ordered from the one the cooling serves most directly. Each row gives what the cooling would add and what would still limit it.

| Direction | What the cooling would add | What would still limit it |
|---|---|---|
| **Motional quantum states.** Cat states and squeezed states of the motion of each atom, on thousands of atoms in one mode [6, 9] | The preparation error from the initial state falls from about 20 to 1.5 percent. Ten independent atoms all start in the ground level with a probability of 84 instead of 11 percent. In free space imperfect ground-state cooling was one cause that kept the squeezing below its ideal value [9] | The radial motion, which changes the axial frequency of each atom. Part V of the [planned chapters](../planned/README.md) changes the profiles that cause it |
| **The atoms as local probes of the fiber.** The atoms read the noise of the guided light at their own sites. The cooling is switched off for a wait, and ⟨n⟩ is read from the sideband ratio | Intensity noise heats at twice the axial frequency and pointing noise at the axial frequency [11]. Changing the lattice depth tunes both frequencies. From ⟨n⟩ = 0.018 a heating of 0.01 quanta raises the red sideband by half of itself, against 3 percent from 0.25 | The precision of the sideband measurement. Parametric heating grows with the energy of the atom and pointing noise does not, so the two are told apart by how the rate depends on ⟨n⟩ |
| **An atom–photon interface in one guided mode.** EIT memories and links between stationary atoms and photons that leave in a fiber mode [5] | 85 percent of the trapped atoms end in \|1,−1⟩, the initial state of an EIT memory on the clock pair whose signal has the polarization of the probe. The spread of the light shifts set by the axial level narrows fourfold | Storage in [5] was limited by differential light shifts and stray fields. Its efficiency of a few percent lost more than half to the radial profiles of the light and of the atoms. Part V targets these profiles |
| **Rydberg physics in the fiber.** Interactions between photons through Rydberg states | A column of atoms with its axial motion frozen and its internal state prepared, from which a Rydberg excitation would start | Rydberg EIT inside a fiber decayed faster than outside and was shifted by 2.2 MHz, which points to the fields of the wall [8]. The distance to the wall is set by the radial motion |
| **A quantum gas in one guided mode.** In free space a quantum gas formed in less than 10 ms, starting with EIT cooling in a lattice [10] | The axial motion would start below the occupation of 0.17 reached in [10]. Inside the fiber the radial motion has been cooled to about 1 µK [7] | This design leaves the radial motion at its initial temperature. Our group studies its cooling with the LP11 and LP21 modes |
| **Inertial sensing.** Atom interferometers guided along the fiber [3, 7] | A start with every atom localized in its site | An atom in the axial ground level is localized but not slow. Whether it is the best start for an interferometer is the question of the [planned chapter on delta-kick cooling](../planned/31_delta_kick.md) |

## The model beyond this fiber

The model is not specific to one fiber. Chapters 0 to 7 describe one ⁸⁷Rb atom in a lattice site. Its hyperfine, Zeeman and lattice Stark shifts on the D1 line are diagonalized together. They carry over to any site of known depth and field, in a free-space lattice or an optical tweezer. Chapters 8 to 10 add a cloud across a beam that varies in intensity and follow it by quantum trajectories. These are also the elements of an EIT interface. They include dark states, light shifts that vary across a mode and the Raman couplings that a tilted field opens. The [planned chapters](../planned/README.md) also treat the D2 line, ⁸⁵Rb and Cs. They compare the results with free space.

## Why the design aims at these uses

The design cools the axial motion only. The radial motion and the transport of the atoms into the core remain open ([Limitations](LIMITATIONS.md)). This work is part of the EU project CRYST³ [13], which aims at cold atoms hermetically sealed inside a microstructured optical fiber for compact quantum sensors. Five choices aim the design at the uses above.

| Choice | What it gives |
|---|---|
| **The clock pair** | The Λ system uses \|F = 1, m_F = −1⟩ and \|F = 2, m_F = +1⟩. At 3.23 G their splitting is insensitive to the field to first order, and their coherence has lasted more than a second on an atom chip [12]. The cooling optimum lies at +55 mG and leaves 86 percent of the trapped atoms in this pair. A ramp of the field to 3.23 G would follow the cooling |
| **Continuous cooling** | One setting cools every occupied level at once, with no pulse sequence adapted to the cloud ([cooling scheme](../DESIGN.md#cooling-scheme)). The same atoms can be cooled again between measurements |
| **One laser** | One laser and two modulators give all four tones, phase coherent by construction ([frequency generation](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). Such light suits a sealed and compact device |
| **The radial profile as the main cost** | In chapter 10 the cloud ends 3.5 times above one atom on the axis. This is the cost of light and a lattice that vary across the core ([chapter 8](../08_cloud/README.md#cooling-across-the-core)). Similar profiles cost the memory of [5] more than half of its efficiency. Parts IV and V of the [planned chapters](../planned/README.md) address them |
| **A testable prediction** | Sideband spectroscopy measures ⟨n⟩ and the axial frequency. The number of surviving atoms tells cooling from the loss of hot atoms ([From prediction to measurement](MEASUREMENT.md)) |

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
