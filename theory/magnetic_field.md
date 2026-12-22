# Theory: Magnetic-field optimization

<!-- begin nav -->
[← The D1 line of ⁸⁷Rb](d1_line.md) · [Theory](README.md) · [All chapters](../README.md#chapters) · [Index](../docs/INDEX.md) · [Four paths in two Λ systems →](four_paths.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [T.20 The second Λ system](#t20-the-second-λ-system) · [T.21 The optimum near zero field](#t21-the-optimum-near-zero-field) · [T.22 The sign of the field](#t22-the-sign-of-the-field) · [T.23 The optimum at high field](#t23-the-optimum-at-high-field) · [T.24 The two configurations of the field](#t24-the-two-configurations-of-the-field) · [References](#references)
<!-- end contents -->

## T.20 The second Λ system

The selection rules of Sect. T.17 let the probe (σ⁺) and the control (σ⁻) join the ground sublevels |1, m⟩ and |2, m + 2⟩ through |F′, m + 1⟩ for every m that exists in both hyperfine levels. For m = −1 this is the clock pair through |2′,0⟩. For m = 0 it is the pair |1,0⟩ and |2,+2⟩ through |2′,+1⟩. This second Λ system is the clock one translated by one unit of m_F, with other line strengths (Fig. T.11). The table gives the line strengths of the two systems.

| system | probe leg | control leg |
|---|---|---|
| clock | <!--v:dip_probe-->1/12<!--/v--> | <!--v:dip_control-->1/4<!--/v--> |
| second | <!--v:dip_probe2-->1/4<!--/v--> | <!--v:dip_control2-->1/6<!--/v--> |

The second system has its own dark state, its own narrow resonance and its own Fano profile. Atoms reach it through the decays of Sect. T.18. The excited state |2′,0⟩ decays into |1,0⟩ with the branching ratio <!--v:br_10-->1/3<!--/v-->.

With σ light and the field along the axis the two systems share no coherence. A product of two couplings of σ± light changes m_F by 0 or ±2. The ground sublevels of the two systems differ in m_F by 1 or 3. No coherent process therefore connects them, and an atom is in one system or the other ([Appendix A of chapter 6](../chapters/06_second_dark_state/APPENDIX.md#a-two-coherent-blocks)). An atom passes from one to the other only through a spontaneous emission. The rates of the two systems add, weighted by their populations.

**Discussion.** Whether the second system cools or heats the atoms that fall into it depends on where its narrow resonance lies relative to the red sideband, which the magnetic field decides.

## T.21 The optimum near zero field

The two-photon detuning of the second system differs from that of the clock pair by the difference of their two Raman frequencies,

```math
\delta_Z = \frac{\left[E(2,+2) - E(1,0)\right] - \left[E(2,+1) - E(1,-1)\right]}{\hbar} \simeq \frac{(g_J - g_I)\mu_B B}{2\hbar}, \qquad (T.36)
```

so the probe reaches the two-photon resonance of the second system when its two-photon detuning on the clock pair is δ = δ_Z. By Eq. (T.32) δ_Z moves by (g_J − g_I)μ_B/2h = <!--v:dz_slope-->1.40<!--/v--> kHz per mG. The clock pair moves by <!--v:clock_slope0-->2.8<!--/v--> Hz per mG near zero field (Fig. T.9d).

Each system has its own narrow resonance, the light shift of Eq. (T.10) above its own dark resonance. The light shift grows with the square of the Rabi frequency of the control on that system. This control is weaker on the second system, so that

```math
\delta_+^{(2)} = \frac{\sqrt{\Delta^2 + \Omega_2^2} - \Delta}{2} \simeq \frac{2}{3}\delta_+, \qquad \Omega_2^2 = \frac{2}{3}\Omega_c^2 + 3\Omega_p^2, \qquad (T.37)
```

with the factors 2/3 and 3 the ratios of the line strengths of the two systems. With the probe on the dark resonance of the clock pair (δ = 0) and its narrow resonance on the red sideband (δ₊ = ω_z) the clock pair cools as in Sect. T.11. An atom in the second system has the two-photon detuning −δ_Z. Its red sideband samples its own spectrum at ω_z − δ_Z, which its narrow resonance reaches when

```math
\delta_Z = \omega_z - \delta_+^{(2)} \simeq \frac{\omega_z}{3}. \qquad (T.38)
```

At the settings of Table T.1 δ₊⁽²⁾/2π = <!--v:narrow2-->201<!--/v--> kHz. Eq. (T.38) then asks for δ_Z/2π = <!--v:dz_need-->100<!--/v--> kHz, which the field B = <!--v:B_star-->+71 mG<!--/v--> gives. The narrow resonances of both systems then lie on the red sideband, and both systems cool (Fig. T.10e). The searches of chapters 6 and 7 find <!--v:B6-->+52 mG<!--/v--> and <!--v:B7-->+59 mG<!--/v-->, close to this estimate. At their optima the light shifts of Eq. (T.37) place the narrow resonance of the clock pair farther from its dark resonance than that of the second system. Chapter 7 includes the paths through F′ = 1 of Sect. T.27. The dark resonances of the two systems must lie as far apart. The table gives the distances and the offsets that the field supplies.

| quantity | chapter 6 | chapter 7 |
|---|---|---|
| field of the optimum | <!--v:B6-->+52 mG<!--/v--> | <!--v:B7-->+59 mG<!--/v--> |
| distance of the narrow resonance of the clock pair beyond that of the second system | <!--v:need6-->95<!--/v--> kHz | <!--v:need7-->87<!--/v--> kHz |
| δ_Z/2π supplied by the field | <!--v:dz6-->73<!--/v--> kHz | <!--v:dz7-->82<!--/v--> kHz |

The light shifts of the four ground sublevels by the other tones supply the rest.

The second system pays for its cooling. Only one system can have its dark resonance at the frequency of the probe. The second one lies δ_Z below its dark resonance, where its spectrum does not vanish. Its atoms therefore also scatter photons on the carrier. This is <!--v:S2_carrier-->1.5 × 10⁻⁵<!--/v--> of its own S₀ at the settings of Table T.1, against none for the clock pair. Each of these photons heats through its recoil. The optimum balances this heating against the cooling the second system gives ([Fano profile in chapter 6](../chapters/06_second_dark_state/README.md#the-two-λ-systems)).

**Discussion.** Near zero field the magnetic field is a fine tuning knob. It moves the dark resonance of the second system against that of the clock pair by <!--v:dz_slope-->1.40<!--/v--> kHz per mG. An offset of about ω_z/3 puts both narrow resonances on the red sideband. The atoms that leak into |1,0⟩ are then cooled where they land.

## T.22 The sign of the field

The offset δ_Z must be positive. The narrow resonance of the second system lies closer to its dark resonance than that of the clock pair, by δ₊ − δ₊⁽²⁾ ≃ ω_z/3. The field must raise the dark resonance of the second system by as much. Only B > 0 does this, with δ_Z ∝ B (Fig. T.10e). With B < 0 the narrow resonance of the second system moves toward the carrier and the blue sideband, where its atoms heat. With the four tones held at their frequencies at the optimum of chapter 7 reversing the field raises ⟨n⟩ after 10 ms, as the table shows.

| field | ⟨n⟩ after 10 ms |
|---|---|
| forward | <!--v:n_forward-->5.2 × 10⁻³<!--/v--> |
| reversed | <!--v:n_reversed-->2.9 × 10⁻²<!--/v--> |

The sign is relative to the helicities of the beams, as [Appendix D](APPENDIX.md#d-the-breitrabi-formula-and-the-clock-field) shows. The clock pair is the same for both signs, to the nuclear term of Eq. (T.33). The second system moves to the other side of it ([DESIGN.md](../docs/DESIGN.md#sign-of-the-field)).

**Discussion.** An experiment must calibrate the sign of the field together with the helicities of the beams. Scanning the field through zero shows the two signs as two different values of ⟨n⟩, with the cooling as the signal (Fig. 7.7a of [chapter 7](../chapters/07_f1_interference/README.md#magnetic-field)).

## T.23 The optimum at high field

The searches of chapters 6 and 7 that start at the clock field (3.23 G) end at <!--v:hf_B-->+30.0 G<!--/v-->. This field is five hundred times larger than that of the optimum near zero field, with ⟨n⟩ after 10 ms <!--v:high_factor-->1.58<!--/v--> times higher. Fig. T.10a shows that these are two separate minima of the same function of the settings. With the settings of either optimum held and only the field changed, ⟨n⟩ after 10 ms has a minimum near 60 mG and another near 30 G. Between them it is about <!--v:sw_mid_factor-->30<!--/v--> times higher at 1 G. The two minima are two ways of dealing with the atoms that leave the clock pair (Fig. T.10b).

**The atoms that leave the clock pair.** Nearly every photon scattered from the clock pair on the red sideband or on the carrier is emitted from |2′,0⟩. This state decays outside the clock pair two times in three. Sect. T.18 gives the branching ratios. Each quantum removed costs at least one such photon. The atoms therefore leave the clock pair repeatedly while they are cooled from ⟨n⟩ = <!--v:nbar7-->1.68<!--/v--> at 200/30 µK in chapter 7. Outside the clock pair an atom is not cooled, and the photons that bring it back heat it. A good configuration cools these atoms where they land or brings them back fast. The strong control empties |2,−1⟩ at <!--v:ex21_1G-->1.9 × 10⁵<!--/v--> s⁻¹ at 1 G, within microseconds at any field. The atoms in |1,0⟩ and |1,+1⟩ are five twelfths of the decays. They are emptied only by the weak probe, at rates that the field sets (Fig. T.10d).

**Three regimes of the field.** The two optima have nearly the same detuning and Rabi frequencies, so the rates of Fig. T.10d hold for both. They are computed at the optimum at high field. The table lists the three regimes.

| regime | rate at which the probe empties \|1,0⟩ and \|1,+1⟩ | atoms outside the clock pair after 10 ms |
|---|---|---|
| below about 0.1 G | <!--v:ex10_1mG-->1.6 × 10⁻¹<!--/v--> s⁻¹ out of \|1,0⟩ at 1 mG | <!--v:p10_1mG-->39<!--/v--> percent in \|1,0⟩ at 1 mG |
| from about 0.1 G to a few gauss | <!--v:ex10_1G-->3.1 × 10³<!--/v--> and <!--v:ex11_1G-->8.7 × 10³<!--/v--> s⁻¹ at 1 G | <!--v:p10_1G-->8.3<!--/v--> percent in \|1,0⟩ and <!--v:p11_1G-->3.4<!--/v--> percent in \|1,+1⟩ at 1 G |
| near μ_B B = ħΔ | <!--v:ex10_hf-->3.1 × 10⁴<!--/v--> and <!--v:ex11_hf-->7.8 × 10⁴<!--/v--> s⁻¹ at <!--v:hf_B-->+30.0 G<!--/v-->, <!--v:ex10_gain-->10<!--/v--> and <!--v:ex11_gain-->9<!--/v--> times faster than at 1 G | <!--v:p10_hf-->0.38<!--/v--> percent in \|1,0⟩ and <!--v:p11_hf-->0.15<!--/v--> percent in \|1,+1⟩ |

* **Below about 0.1 G** the sublevel |1,0⟩ is the ground state of the second Λ system near its two-photon resonance, and it is nearly dark. The probe empties it only slowly. The atoms that land there stay. Near <!--v:B7-->+59 mG<!--/v--> the narrow resonance of the second system lies on the red sideband, and the atoms are cooled where they stay (Sect. T.21). This is the optimum near zero field.
* **From about 0.1 G to a few gauss** δ_Z exceeds the trap frequency and the width of the narrow resonance. The second system therefore no longer cools. The probe lies about Δ from the transitions out of |1,0⟩ and |1,+1⟩. Each atom that lands in |1,0⟩ waits there <!--v:wait10_1G-->0.3<!--/v--> ms on average, uncooled. The second system now lies below its dark resonance at both motional sidebands. Its spectrum excites the blue sideband more than the red one, because the blue one is farther from the dark resonance. ⟨n⟩ is largest near <!--v:n_peak_B-->0.5<!--/v--> G, <!--v:n_peak-->3.3 × 10⁻¹<!--/v--> with the settings of the optimum at high field.
* **Near μ_B B = ħΔ** the Zeeman shifts bring the probe within about Δ/3 of both transitions. The probe stays Δ from that of the clock pair, as the next paragraphs derive. The cooling light itself returns the leaked atoms to the clock pair. The dark state keeps the detuning that sets its narrow resonance.

The optimum near zero field cools the leaked atoms where they land, and the optimum at high field brings them back fast. The fields in between do neither.

**The detunings at high field.** The Zeeman shifts separate the transitions out of different sublevels by tens of megahertz. The probe and the control are held at the detuning Δ from the transitions of the clock pair. Their detunings from the transitions out of the other sublevels then change to first order in B as

```math
D_\mathrm{probe}(|1, m\rangle \to |2', m + 1\rangle) \simeq \Delta - \frac{2}{3}(m + 1)\frac{\mu_B B}{\hbar}, \qquad D_\mathrm{control}(|2, m\rangle \to |2', m - 1\rangle) \simeq \Delta - \frac{1}{3}(1 - m)\frac{\mu_B B}{\hbar}, \qquad (T.39)
```

from the g-factors g_F = −1/2 for F = 1, +1/2 for F = 2 and +1/6 for F′ = 2 [1] (Fig. T.10f). For B > 0 the probe approaches the transitions out of |1,0⟩ and |1,+1⟩. The control approaches those out of |2,−1⟩ and |2,0⟩. These are the sublevels into which |2′,0⟩ decays (Sect. T.18). Both tones stay Δ from the transitions of the clock pair. At the field

```math
\mu_B B = \hbar\Delta, \qquad (T.40)
```

the probe lies midway between its two transitions. It is Δ/3 above the one out of |1,0⟩ and Δ/3 below the one out of |1,+1⟩. The control lies Δ/3 and 2Δ/3 above those out of |2,−1⟩ and |2,0⟩. For equal Rabi frequencies a tone scatters an atom at the detuning Δ/3 about (Δ/D)² = 9 times faster than at Δ. The tones therefore empty the leak sublevels within a few to tens of microseconds. The dark state keeps the detuning that sets its narrow resonance. The second system lies δ_Z ≃ Δ from its two-photon resonance and no longer cools. Its atoms are pumped out of it.

At the optimum at high field of chapter 7 Δ/2π = <!--v:hf_Delta-->42.7<!--/v--> MHz. Eq. (T.40) gives B = <!--v:hf_estimate-->30.5<!--/v--> G, against the <!--v:hf_B-->+30.0 G<!--/v--> that the searches of chapters 6 and 7 find. The table gives the detunings of the tones from the diagonalization at the depth of the lattice.

| tone | transition | detuning |
|---|---|---|
| probe | \|1,0⟩ → \|2′,+1⟩ | <!--v:hf_p0-->+14.6<!--/v--> MHz |
| probe | \|1,+1⟩ → \|2′,+2⟩ | <!--v:hf_p1-->−13.2<!--/v--> MHz |
| control | \|2,−1⟩ → \|2′,−2⟩ | <!--v:hf_c1-->+14.8<!--/v--> MHz |
| control | \|2,0⟩ → \|2′,−1⟩ | <!--v:hf_c0-->+28.8<!--/v--> MHz |

⟨n⟩ after 10 ms is <!--v:high_n-->8.2 × 10⁻³<!--/v-->, <!--v:high_factor-->1.58<!--/v--> times that of the optimum near zero field.

**Minimum near μ_B B = ħΔ.** The two exits are fastest at different fields. The probe reaches the transition out of |1,+1⟩ at μ_B B = 3ħΔ/4 by Eq. (T.39) and that out of |1,0⟩ only at μ_B B = 3ħΔ/2. Beyond μ_B B ≈ ħΔ the exit from |1,+1⟩ therefore slows again while that from |1,0⟩ still speeds up (Fig. T.10d). In the full model the two sublevels together hold the fewest atoms after 10 ms at <!--v:leak_min_B-->31<!--/v--> G, <!--v:leak_min-->0.53<!--/v--> percent. ⟨n⟩ after 10 ms is lowest at <!--v:n_min_B-->30<!--/v--> G (Fig. T.10a, b). At <!--v:B_last-->50<!--/v--> G the sublevel |1,+1⟩ holds <!--v:p11_50-->2.1<!--/v--> percent of the atoms and ⟨n⟩ is <!--v:n_50-->3.0 × 10⁻²<!--/v-->, <!--v:f_50-->3.7<!--/v--> times its minimum. Eq. (T.40) is the field at which the probe lies Δ/3 from both transitions. It is the field that balances the two exits.

**Robustness and cost.** At high field no narrow resonance has to be placed by the field. The field sets detunings of tens of megahertz from the leak transitions. ⟨n⟩ after 10 ms therefore rises by 10 percent when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G (<!--v:hf_rel10-->2<!--/v--> percent of the field). Near zero field about <!--v:field_scale-->19<!--/v--> mG move the narrow resonance of the second system off the red sideband (Sect. T.24). The leaked atoms are then brought back without being cooled where they land.

The sign of the field matters here as well. With B < 0 Eq. (T.39) moves the tones away from the leak transitions, to Δ + 2Δ/3 and beyond. At <!--v:hf_rev_B-->−30.0 G<!--/v--> ⟨n⟩ after 10 ms is <!--v:hf_rev_n-->0.90<!--/v-->, with the settings referred to the shifted transitions.

![The two Λ systems and the leak transitions against the field](images/fig10_field.png)

*__Fig. T.10. The magnetic field and its two optima.__ (a) ⟨n⟩ after 10 ms of chapter 7 against the field along the fiber. The settings of its optimum near zero field (solid) and of its optimum at high field (dashed) are held, referred to the transitions shifted at each field. The two optima are stars. (b) Where the atoms are after 10 ms with the settings of the optimum at high field, on a logarithmic scale. The curves are the population outside the clock pair and those of |1,0⟩, of |1,+1⟩ and of the other F = 2 sublevels. (c) The offset δ_Z/2π of the two-photon resonance of the second Λ system, from Eq. (T.36). The change of the two-photon frequency of the clock pair is also drawn. Two frequency scales are marked (dots). They are the values that δ_Z reaches at the two optima. One is ω_z − δ₊⁽²⁾ at the settings of Table T.1, Eq. (T.38). The other is the detuning Δ of the optimum at high field, Eq. (T.40). The two optima of chapter 7 are stars. (d) The closed forms of the rates at which the probe empties |1,0⟩ and |1,+1⟩ and the control empties |2,−1⟩. They use the settings of the optimum at high field and the detunings of Eq. (T.39). The rate out of |1,0⟩ is the spectrum of the second Λ system at its two-photon detuning −δ_Z, Eq. (T.13). The others are the scattering rates of a two-level atom, Eq. (T.3). (e) The dark resonance and the narrow peak of each system against the field, near zero field at the settings of Table T.1. They are probe offsets from the dark resonance of the clock pair. The carrier and the two motional sidebands are gray. The optima of chapters 6 and 7 are vertical lines. The narrow peak of the second system crosses the red sideband at <!--v:B_star-->+71 mG<!--/v--> (dot). (f) The probe and control detunings from the transitions out of the sublevels outside the clock pair, against the field. The detuning is that of the optimum at high field. They are from the diagonalization at the depth of the lattice. The probe on |1,0⟩ and the control on |2,−1⟩ coincide. The dotted lines mark Eq. (T.40) and the star the optimum.*

**Discussion.** The two regimes of the field differ as the table shows.

| | near zero field | at high field |
|---|---|---|
| role of the field | a fine knob that moves the dark resonance of the second system | moves the tones onto the transitions out of the leak sublevels, so that the cooling light itself repumps, and the second system is given up |
| frequency scale that the Zeeman shifts reach | ω_z/3, Eq. (T.38) | Δ, Eq. (T.40) |

In both regimes the field matters when its Zeeman shifts reach one of the two frequency scales of the scheme (Fig. T.10c). The condition μ_B B ≈ ħΔ is that of Eq. (T.38) with ω_z/3 replaced by Δ. Chapters [6](../chapters/06_second_dark_state/README.md#high-field-optimum) and [7](../chapters/07_f1_interference/README.md#high-field-optimum) analyze this optimum as fully as the one near zero field. They give its level scheme, the populations of the leak sublevels against time and its tolerances.

## T.24 The two configurations of the field

The two optima ask different things of the field. The table compares them.

| | near zero field | at high field |
|---|---|---|
| field | <!--v:B7-->+59 mG<!--/v--> in chapter 7 | <!--v:high_B-->+30.0 G<!--/v--> |
| ⟨n⟩ after 10 ms | <!--v:low_n-->5.2 × 10⁻³<!--/v-->, the lowest | <!--v:high_n-->8.2 × 10⁻³<!--/v-->, <!--v:high_factor-->1.58<!--/v--> times higher |
| sensitivity to a field noise | δ_Z moves by <!--v:dz_slope-->1.40<!--/v--> kHz per mG against the width γ₊⁽²⁾/2π = <!--v:width2_7-->26<!--/v--> kHz at the optimum of chapter 7, so about <!--v:field_scale-->19<!--/v--> mG moves it off the red sideband | a noise of tens of milligauss is a relative change of 10⁻³ and moves the leak transitions by tens of kilohertz against detunings of tens of megahertz, and the clock pair by <!--v:clock_slope30-->23<!--/v--> Hz per mG |
| quasi-static noise with the tones held | <!--v:noise_axial7-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩, and so does <!--v:noise_iso7-->14<!--/v--> mG rms in each direction | ⟨n⟩ rises by 1 percent when the axial field moves by <!--v:hf_axial1-->0.2<!--/v--> G and by 10 percent at <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of the field |
| field across the fiber | tilts the quantization axis by the ratio of the two fields, <!--v:tilt_low-->9.7<!--/v-->° for 10 mG across <!--v:B7-->+59 mG<!--/v-->, and gives each beam a π component | tilts the quantization axis by <!--v:tilt_high-->0.33<!--/v--> mrad for 10 mG across, and a field of <!--v:hf_trans_B-->1<!--/v--> G across the axis changes ⟨n⟩ by <!--v:hf_trans-->−9<!--/v--> percent |




With the tones held the optimum near zero field cools better below about <!--v:cross_axial-->17<!--/v--> mG rms of quasi-static field noise along the fiber, or <!--v:cross_iso-->12<!--/v--> mG rms in each direction. The optimum at high field cools better above. The choice is therefore one of engineering, set by the field the laboratory can hold. Near zero field the laboratory needs coils that cancel the background field with a field sensor in a feedback loop, or a magnetic shield. The field must be stable to some ten milligauss in every direction. At high field the laboratory needs a field of tens of gauss along the fiber from a solenoid or a pair of coils. The current must be stable to about a percent and switched on after the lattice is loaded. The field at the other parts of the apparatus must be accounted for ([DESIGN.md](../docs/DESIGN.md#two-field-configurations)).

**Discussion.** The low field gives the lower ⟨n⟩ and asks for a quiet field. The high field gives up a factor of <!--v:high_factor-->1.58<!--/v--> and is robust. Both are optima of the same apparatus and the same four tones, which the searches reach from different starting fields.

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
