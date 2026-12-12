# Applications

[← README](../README.md) · [Index](../INDEX.md)

A hollow-core photonic crystal fiber holds cold atoms in one guided mode over millimeters to centimeters. The mode is a few tens of micrometers across, and every atom couples to the same light. This study predicts that EIT cooling brings a thermal cloud at 200/30 µK in such a fiber to ⟨n⟩ = 1.8 × 10⁻² after 10 ms ([chapter 10](../10_trajectories/README.md)). To our knowledge this is about fourteen times below the lowest axial occupation measured inside a fiber. This page explains what such cooling would open, and what it would not change.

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

## One atom in five, against fewer than one in fifty

Inside a fiber the axial motion has been cooled to ⟨n⟩ = 0.25 by Raman sideband cooling [6]. In a thermal distribution one atom in five is then outside the axial ground level. The cloud of chapter 10 keeps only 1.5 percent of its trapped atoms outside it ([which atoms](LIMITATIONS.md#the-cloud-of-chapters-8-to-10)). In free space the same group prepared two-mode squeezed states from ⟨n⟩ = 0.06 [9]. It also formed a quantum gas from ⟨n⟩ = 0.17, reached by EIT cooling [10]. The predicted cloud lies below both.

A tenfold lower ⟨n⟩ does not make every quantity tenfold smaller. The table compares three quantities of a thermal distribution in a harmonic site.

| Quantity of a thermal distribution | ⟨n⟩ = 0.25 | ⟨n⟩ = 0.018 | What it sets |
|---|--:|--:|---|
| Population outside the ground level, ⟨n⟩/(1 + ⟨n⟩), also the ratio of the red to the blue sideband | 0.20 | 0.018 | the error of a protocol that starts in the ground level, and the signal that measures ⟨n⟩ |
| Variance of the occupation, ⟨n⟩(1 + ⟨n⟩) | 0.31 | 0.018 | the spread of every shift and coupling that depends on n |
| Variance of the position over its zero-point value, 1 + 2⟨n⟩ | 1.5 | 1.04 | how well each atom is localized along the mode |

The first two fall by more than a factor of ten. The third barely moves, because the zero-point motion already dominates at ⟨n⟩ = 0.25. A lower ⟨n⟩ therefore pays most where the motional state itself is used. It pays little where only the position of the atom matters.

## What it would open

Each row names a direction, where it stands and what a cloud at ⟨n⟩ ≈ 0.02 would change.

| Direction | Where it stands | What the cooling would change |
|---|---|---|
| **Motional quantum states.** Cat states and two-mode squeezed states of the motion of each atom | Inside the fiber the cat states start from ⟨n⟩ = 0.25 [6]. In free space imperfect ground-state cooling is one of the causes that kept the squeezing below its ideal value [9] | Thousands of oscillators in one guided mode would start with 98.5 percent in the ground level. This is below the start of the free-space experiments [9, 10] |
| **A quantum gas in the fiber.** In free space a quantum gas formed in less than 10 ms, starting with EIT cooling in a lattice [10] | Inside the fiber the radial motion has been cooled to about 1 µK [7] and the axial motion to ⟨n⟩ = 0.25 [6] | The axial motion would start below the occupation of [10]. This design leaves the radial motion at its initial temperature. Our group studies its cooling with the LP11 and LP21 modes |
| **An atom–photon interface in one mode.** Memories and links between stationary atoms and guided photons | A spread of differential light shifts and stray fields limit the storage time. The radial profiles of the control light and of the atoms reduce the efficiency more than twofold [5] | The axial levels add to the spread of differential light shifts, and the cooling narrows their part. It ends in the clock pair, a qubit for such a memory. Part V of the [planned chapters](../planned/README.md) targets the radial profiles |
| **Rydberg physics in the fiber.** Interactions between single photons through Rydberg states | Rydberg EIT inside the fiber was broadened and shifted, which points to the fields of the wall [8] | Axial cooling leaves the distance to the wall unchanged. A radial cooling that keeps the atoms near the axis would act on it |
| **The fiber, probed from inside.** The noise of the guided light, read by the atoms at their own sites | Intensity noise of the trap light heats trapped atoms at twice the trap frequency, and position noise at the trap frequency [11] | Under continuous cooling ⟨n⟩ settles above its prediction by the heating rate over the cooling rate ([technical heating](LIMITATIONS.md#what-no-chapter-includes)). The lower the prediction, the smaller the heating that a measured excess reveals |
| **Inertial sensing.** Atom interferometers guided along the fiber | Cooling inside the fiber made the guided interferometer three orders of magnitude more sensitive [7] | An atom in the axial ground level is localized but not slow. Whether it is the best start is the question of the [planned chapter on delta-kick cooling](../planned/31_delta_kick.md) |

## Why the design aims at these uses

The design cools the axial motion only. The radial motion and the transport of the atoms into the core remain open ([Limitations](LIMITATIONS.md)). This work is part of the EU project CRYST³ [13], which aims at cold atoms hermetically sealed inside a microstructured optical fiber for compact quantum sensors. Five choices aim the design at the uses above.

| Choice | What it gives |
|---|---|
| **The clock pair** | The Λ system uses \|F = 1, m_F = −1⟩ and \|F = 2, m_F = +1⟩. At 3.23 G their frequency is insensitive to the field to first order. Their coherence has lasted longer than a second near a chip surface [12]. Of the atoms that chapter 10 follows, 86 percent end in this pair. They are thus cooled in the states in which they would be used |
| **Continuous cooling** | One setting cools every occupied level at once, with no pulse sequence adapted to the cloud ([cooling scheme](../DESIGN.md#cooling-scheme)). The same atoms can be cooled again between measurements |
| **One laser** | One laser and two modulators give all four tones, phase coherent by construction ([frequency generation](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). Such light suits a sealed and compact device |
| **The radial profile as the main cost** | In chapter 10 the cloud ends 3.5 times above one atom on the axis. This is the cost of light and a lattice that vary across the core ([chapter 8](../08_cloud/README.md#cooling-across-the-core)). Similar profiles reduced the efficiency of a memory in a fiber more than twofold [5]. Parts IV and V of the [planned chapters](../planned/README.md) address them |
| **A testable prediction** | The ratio of the red to the blue sideband measures ⟨n⟩. The number of surviving atoms tells cooling from the loss of hot atoms ([From prediction to measurement](MEASUREMENT.md)) |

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
