# 0. EIT cooling theory: the magnetic field and its two optima

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.20 The second Λ system](#020-the-second-λ-system) · [0.21 The optimum near zero field](#021-the-optimum-near-zero-field) · [0.22 The sign of the field](#022-the-sign-of-the-field) · [0.23 The optimum at high field](#023-the-optimum-at-high-field) · [0.24 Two configurations, and a choice of engineering](#024-two-configurations-and-a-choice-of-engineering) · [References](#references)
<!-- end contents -->

## 0.20 The second Λ system

The selection rules of Sect. 0.17 let the probe (σ⁺) and the control (σ⁻) join the ground sublevels |1, m⟩ and |2, m + 2⟩ through |F′, m + 1⟩ for every m that exists in both hyperfine levels: m = −1, the clock pair through |2′,0⟩, and m = 0, the pair |1,0⟩ and |2,+2⟩ through |2′,+1⟩. This second Λ system is the clock one translated by one unit of m_F, with other line strengths: <!--v:dip_probe2-->1/4<!--/v--> on its probe leg against <!--v:dip_probe-->1/12<!--/v-->, and <!--v:dip_control2-->1/6<!--/v--> on its control leg against <!--v:dip_control-->1/4<!--/v--> (Fig. 0.11). It has its own dark state, its own narrow resonance and its own Fano profile. Atoms reach it through the decays of Sect. 0.18: |2′,0⟩ decays into |1,0⟩ with the branching ratio <!--v:br_10-->1/3<!--/v-->.

The two systems never share a coherence. A product of two couplings of σ± light changes m_F by 0 or ±2, while the ground sublevels of the two systems differ in m_F by 1 or 3, so that no coherent process connects them, and an atom is in one system or the other ([chapter 6, Appendix A](../../06_second_dark_state/details/APPENDIX.md#a-two-coherent-blocks)). An atom passes from one to the other only through a spontaneous emission, and the rates of the two systems add, weighted by their populations.

**Discussion.** Whether the second system cools or heats the atoms that fall into it depends on where its narrow resonance lies relative to the red sideband, which the magnetic field decides.

## 0.21 The optimum near zero field

The two-photon detuning of the second system differs from that of the clock pair by the difference of their two Raman frequencies,

```math
\delta_Z = \frac{\left[E(2,+2) - E(1,0)\right] - \left[E(2,+1) - E(1,-1)\right]}{\hbar} \simeq \frac{(g_J - g_I)\mu_B B}{2\hbar}, \qquad (0.36)
```

so that the probe reaches the two-photon resonance of the second system when its two-photon detuning on the clock pair is δ = δ_Z. By Eq. (0.32), δ_Z moves by (g_J − g_I)μ_B/2h = <!--v:dz_slope-->1.40<!--/v--> kHz per mG, while the clock pair moves by <!--v:clock_slope0-->2.8<!--/v--> Hz per mG near zero field (Fig. 0.9d).

Each system has its own narrow resonance, the light shift of Eq. (0.10) above its own dark resonance. The light shift grows with the square of the Rabi frequency of the control on that system, which is weaker on the second system, so that

```math
\delta_+^{(2)} = \frac{\sqrt{\Delta^2 + \Omega_2^2} - \Delta}{2} \simeq \frac{2}{3}\delta_+, \qquad \Omega_2^2 = \frac{2}{3}\Omega_c^2 + 3\Omega_p^2, \qquad (0.37)
```

with the factors 2/3 and 3 the ratios of the line strengths of the two systems. With the probe on the dark resonance of the clock pair, δ = 0, and its narrow resonance on the red sideband, δ₊ = ω_z, the clock pair cools as in Sect. 0.11. An atom in the second system has the two-photon detuning −δ_Z, and its red sideband samples its own spectrum at ω_z − δ_Z, which its narrow resonance reaches when

```math
\delta_Z = \omega_z - \delta_+^{(2)} \simeq \frac{\omega_z}{3}. \qquad (0.38)
```

At the settings of Table 0.1, δ₊⁽²⁾/2π = <!--v:narrow2-->201<!--/v--> kHz, and Eq. (0.38) asks for δ_Z/2π = <!--v:dz_need-->100<!--/v--> kHz, which the field B = <!--v:B_star-->+71 mG<!--/v--> gives: the narrow resonances of both systems then lie on the red sideband, and both systems cool (Fig. 0.10e). The searches of chapters 6 and 7 find <!--v:B6-->+52 mG<!--/v--> and <!--v:B7-->+59 mG<!--/v-->, close to this estimate. At the settings of their optima, the light shifts of Eq. (0.37), with the paths through F′ = 1 of Sect. 0.27 in chapter 7, place the narrow resonance of the clock pair <!--v:need6-->95<!--/v--> and <!--v:need7-->87<!--/v--> kHz farther from its dark resonance than that of the second system, so that the dark resonances of the two systems must lie as far apart. The field supplies δ_Z/2π = <!--v:dz6-->73<!--/v--> and <!--v:dz7-->82<!--/v--> kHz, and the light shifts of the four ground sublevels by the other tones supply the rest.

The second system pays for its cooling: only one system can have its dark resonance at the frequency of the probe. The second one lies δ_Z below its dark resonance, where its spectrum does not vanish, so that its atoms also scatter photons on the carrier, <!--v:S2_carrier-->1.5 × 10⁻⁵<!--/v--> of its own S₀ at the settings of Table 0.1, against none for the clock pair. Each of these photons heats through its recoil, and the optimum balances this heating against the cooling the second system gives ([chapter 6, Fano profile](../../06_second_dark_state/details/FANO.md#the-two-λ-systems)).

**Discussion.** Near zero field the magnetic field is a fine tuning knob: it moves the dark resonance of the second system against that of the clock pair by <!--v:dz_slope-->1.40<!--/v--> kHz per mG, and an offset of about ω_z/3 puts both narrow resonances on the red sideband, so that the atoms that leak into |1,0⟩ are cooled where they land.

## 0.22 The sign of the field

The offset δ_Z must be positive. The narrow resonance of the second system lies closer to its dark resonance than that of the clock pair, by δ₊ − δ₊⁽²⁾ ≃ ω_z/3, and the field must raise the dark resonance of the second system by as much, which only B > 0 does, with δ_Z ∝ B (Fig. 0.10e). With B < 0 the narrow resonance of the second system moves toward the carrier and the blue sideband, where its atoms heat. With the four tones held at their frequencies at the optimum of chapter 7, reversing the field raises ⟨n⟩ after 10 ms from <!--v:n_forward-->5.2 × 10⁻³<!--/v--> to <!--v:n_reversed-->2.9 × 10⁻²<!--/v-->.

The sign is relative to the helicities of the beams. Reversing the field is equivalent to exchanging σ⁺ and σ⁻ between the two beams, because the energy of |F, m_F⟩ in the field −B equals that of |F, −m_F⟩ in the field B. The clock pair is the same for both signs, to the nuclear term of Eq. (0.33), but the second system moves to the other side of it ([DESIGN.md](../../DESIGN.md#sign-of-the-field)).

**Discussion.** An experiment must calibrate the sign of the field together with the helicities of the beams. Scanning the field through zero, with the cooling as the signal, shows the two signs as two different values of ⟨n⟩ (Fig. 7.7a of [chapter 7](../../07_f1_interference/details/FIELD.md)).

## 0.23 The optimum at high field

The searches of chapters 6 and 7 that start at the clock field, 3.23 G, end at <!--v:hf_B-->+30.0 G<!--/v-->, a field five hundred times larger than that of the optimum near zero field, with ⟨n⟩ after 10 ms only <!--v:high_factor-->1.58<!--/v--> times higher. Fig. 0.10a shows that these are two separate minima of the same landscape. With the settings of either optimum held and only the field changed, ⟨n⟩ after 10 ms has a minimum near 60 mG and another near 30 G, and between them it is about <!--v:sw_mid_factor-->30<!--/v--> times higher at 1 G. The two minima are two ways of dealing with the atoms that leave the clock pair (Fig. 0.10b).

**The atoms that leave the clock pair.** Every photon scattered from the clock pair, on the red sideband or on the carrier, leaves the atom in |2′,0⟩, which decays outside the clock pair two times in three: into |1,0⟩ with the branching ratio <!--v:br_10-->1/3<!--/v-->, into |2,−1⟩ with <!--v:br_2m1-->1/4<!--/v--> and into |1,+1⟩ with <!--v:br_1p1-->1/12<!--/v--> (Sect. 0.18). Each quantum removed costs at least one such photon, so that the atoms leave the clock pair repeatedly while they are cooled from ⟨n⟩ = <!--v:nbar7-->1.68<!--/v--> at 200/30 µK in chapter 7. Outside the clock pair it is not cooled, and the photons that bring it back heat it. A configuration of the field cools well if these atoms are either cooled where they land or brought back fast. The control, the strong tone, empties |2,−1⟩ at <!--v:ex21_1G-->1.9 × 10⁵<!--/v--> s⁻¹ at 1 G, within microseconds at any field. The atoms in |1,0⟩ and |1,+1⟩, five twelfths of the decays, are emptied only by the weak probe, at rates that the field sets (Fig. 0.10d).

**Three regimes of the field.** The two optima have nearly the same detuning and Rabi frequencies, so that the rates of Fig. 0.10d, computed at the optimum at high field, hold for both:

* **Below about 0.1 G**, |1,0⟩ is the ground state of the second Λ system near its two-photon resonance, and nearly dark: the probe empties it at only <!--v:ex10_1mG-->1.6 × 10⁻¹<!--/v--> s⁻¹ at 1 mG. The atoms that land there stay, <!--v:p10_1mG-->39<!--/v--> percent of them after 10 ms at 1 mG. Near <!--v:B7-->+59 mG<!--/v-->, where the narrow resonance of the second system lies on the red sideband, they are cooled where they stay (Sect. 0.21). This is the optimum near zero field.
* **From about 0.1 G to a few gauss**, δ_Z exceeds the trap frequency and the width of the narrow resonance, so that the second system no longer cools. The probe, about Δ from the transitions out of |1,0⟩ and |1,+1⟩, empties them at <!--v:ex10_1G-->3.1 × 10³<!--/v--> and <!--v:ex11_1G-->8.7 × 10³<!--/v--> s⁻¹ at 1 G. Each atom that lands in |1,0⟩ waits there <!--v:wait10_1G-->0.3<!--/v--> ms on average, uncooled, and the second system now lies below its dark resonance at both motional sidebands, where its spectrum excites the blue sideband, farther from the dark resonance, more than the red one. After 10 ms at 1 G, <!--v:p10_1G-->8.3<!--/v--> percent of the atoms are in |1,0⟩ and <!--v:p11_1G-->3.4<!--/v--> percent in |1,+1⟩, and ⟨n⟩ is largest near <!--v:n_peak_B-->0.5<!--/v--> G, <!--v:n_peak-->3.3 × 10⁻¹<!--/v--> with the settings of the optimum at high field.
* **Near μ_B B = ħΔ**, the Zeeman shifts bring the probe within about Δ/3 of both transitions while it stays Δ from that of the clock pair, as the next paragraphs derive. At <!--v:hf_B-->+30.0 G<!--/v--> it empties |1,0⟩ and |1,+1⟩ at <!--v:ex10_hf-->3.1 × 10⁴<!--/v--> and <!--v:ex11_hf-->7.8 × 10⁴<!--/v--> s⁻¹, <!--v:ex10_gain-->10<!--/v--> and <!--v:ex11_gain-->9<!--/v--> times faster than at 1 G. The cooling light itself returns the leaked atoms to the clock pair, while the dark state keeps the detuning that sets its narrow resonance: after 10 ms, <!--v:p10_hf-->0.38<!--/v--> percent of the atoms are in |1,0⟩ and <!--v:p11_hf-->0.15<!--/v--> percent in |1,+1⟩.

The optimum near zero field cools the leaked atoms where they land, and the optimum at high field brings them back fast. The fields in between do neither.

**The detunings at high field.** The Zeeman shifts separate the transitions out of different sublevels by tens of megahertz. With the probe and the control held at the detuning Δ from the transitions of the clock pair, their detunings from the transitions out of the other sublevels change, to first order in B, as

```math
D_\mathrm{probe}(|1, m\rangle \to |2', m + 1\rangle) \simeq \Delta - \frac{2}{3}(m + 1)\frac{\mu_B B}{\hbar}, \qquad D_\mathrm{control}(|2, m\rangle \to |2', m - 1\rangle) \simeq \Delta - \frac{1}{3}(1 - m)\frac{\mu_B B}{\hbar}, \qquad (0.39)
```

from g_F = −1/2, +1/2 and +1/6 for F = 1, F = 2 and F′ = 2 (Fig. 0.10f). For B > 0 the probe approaches the transitions out of |1,0⟩ and |1,+1⟩, and the control those out of |2,−1⟩ and |2,0⟩, the sublevels into which |2′,0⟩ decays (Sect. 0.18), while both tones stay Δ from the transitions of the clock pair. At the field

```math
\mu_B B = \hbar\Delta, \qquad (0.40)
```

the probe lies midway between its two transitions, Δ/3 above the one out of |1,0⟩ and Δ/3 below the one out of |1,+1⟩, and the control lies Δ/3 and 2Δ/3 above those out of |2,−1⟩ and |2,0⟩. For equal Rabi frequencies, a tone scatters an atom at the detuning Δ/3 about (Δ/D)² = 9 times faster than at Δ, so that the tones empty the leak sublevels within a few to tens of microseconds, while the dark state keeps the detuning that sets its narrow resonance. The second system lies δ_Z ≃ Δ from its two-photon resonance and no longer cools: its atoms are pumped out of it.

At the optimum at high field of chapter 7, Δ/2π = <!--v:hf_Delta-->42.7<!--/v--> MHz, and Eq. (0.40) gives B = <!--v:hf_estimate-->30.5<!--/v--> G, against the <!--v:hf_B-->+30.0 G<!--/v--> that the searches of chapters 6 and 7 find. There the probe lies <!--v:hf_p0-->+14.6<!--/v--> MHz from |1,0⟩ → |2′,+1⟩ and <!--v:hf_p1-->−13.2<!--/v--> MHz from |1,+1⟩ → |2′,+2⟩, and the control <!--v:hf_c1-->+14.8<!--/v--> MHz from |2,−1⟩ → |2′,−2⟩ and <!--v:hf_c0-->+28.8<!--/v--> MHz from |2,0⟩ → |2′,−1⟩, from the diagonalization at the depth of the lattice. ⟨n⟩ after 10 ms is <!--v:high_n-->8.2 × 10⁻³<!--/v-->, <!--v:high_factor-->1.58<!--/v--> times that of the optimum near zero field.

**Why the minimum lies near μ_B B = ħΔ.** The two exits are fastest at different fields. The probe reaches the transition out of |1,+1⟩ at μ_B B = 3ħΔ/4, Eq. (0.39), and that out of |1,0⟩ only at μ_B B = 3ħΔ/2, so that beyond μ_B B ≈ ħΔ the exit from |1,+1⟩ slows again while that from |1,0⟩ still speeds up (Fig. 0.10d). In the full model the two sublevels together hold the fewest atoms after 10 ms, <!--v:leak_min-->0.53<!--/v--> percent, at <!--v:leak_min_B-->31<!--/v--> G, and ⟨n⟩ after 10 ms is lowest at <!--v:n_min_B-->30<!--/v--> G (Fig. 0.10a, b). At <!--v:B_last-->50<!--/v--> G, |1,+1⟩ holds <!--v:p11_50-->2.1<!--/v--> percent of the atoms and ⟨n⟩ is <!--v:n_50-->3.0 × 10⁻²<!--/v-->, <!--v:f_50-->3.7<!--/v--> times its minimum. Eq. (0.40) is the field at which the probe lies Δ/3 from both transitions, the field that balances the two exits.

**Why it is robust, and what it costs.** At high field no narrow resonance has to be placed by the field. The field sets detunings of tens of megahertz from the leak transitions, so that ⟨n⟩ after 10 ms rises by 10 percent only when the field moves by <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of the field, whereas near zero field about <!--v:field_scale-->19<!--/v--> mG move the narrow resonance of the second system off the red sideband (Sect. 0.24). The price is that the leaked atoms are only brought back, and no longer cooled where they land.

The sign of the field matters here as well. Reversed, B < 0, Eq. (0.39) moves the tones away from the leak transitions, to Δ + 2Δ/3 and beyond, and at <!--v:hf_rev_B-->−30.0 G<!--/v-->, with the settings referred to the shifted transitions, ⟨n⟩ after 10 ms is <!--v:hf_rev_n-->0.90<!--/v-->.

![The two Λ systems and the leak transitions against the field](../images/fig10_field.png)

*__Fig. 0.10. The magnetic field and its two optima.__ (a) ⟨n⟩ after 10 ms of chapter 7 against the field along the fiber, with the settings of its optimum near zero field (solid) and of its optimum at high field (dashed) held, referred to the transitions shifted at each field, and the two optima (stars). (b) Where the atoms are after 10 ms with the settings of the optimum at high field, on a logarithmic scale: the population outside the clock pair, and those of |1,0⟩, of |1,+1⟩ and of the other F = 2 sublevels. (c) The offset δ_Z/2π of the two-photon resonance of the second Λ system, Eq. (0.36), and the change of the two-photon frequency of the clock pair, with the two frequency scales that δ_Z reaches at the two optima, ω_z − δ₊⁽²⁾ at the settings of Table 0.1, Eq. (0.38), and the detuning Δ of the optimum at high field, Eq. (0.40) (dots), and the two optima of chapter 7 (stars). (d) The closed forms of the rates at which the probe empties |1,0⟩ and |1,+1⟩ and the control empties |2,−1⟩, with the settings of the optimum at high field and the detunings of Eq. (0.39): the rate out of |1,0⟩ is the spectrum of the second Λ system at its two-photon detuning −δ_Z, Eq. (0.13), the others the scattering rates of a two-level atom, Eq. (0.3). (e) Near zero field, at the settings of Table 0.1: the dark resonance and the narrow peak of each system against the field, as probe offsets from the dark resonance of the clock pair, with the carrier and the two motional sidebands (gray) and the optima of chapters 6 and 7 (vertical lines). The narrow peak of the second system crosses the red sideband at <!--v:B_star-->+71 mG<!--/v--> (dot). (f) At the detuning of the optimum at high field, the detunings of the probe and the control from the transitions out of the sublevels outside the clock pair, against the field, from the diagonalization at the depth of the lattice. The probe on |1,0⟩ and the control on |2,−1⟩ coincide. The dotted lines mark Eq. (0.40) and the star the optimum.*

**Discussion.** At high field the field is no longer a fine knob: it moves the tones onto the transitions out of the leak sublevels, so that the cooling light itself repumps, and the second system is given up. The condition μ_B B ≈ ħΔ is that of Eq. (0.38) with ω_z/3 replaced by Δ: in both regimes the field matters when its Zeeman shifts reach one of the two frequency scales of the scheme (Fig. 0.10c).

## 0.24 Two configurations, and a choice of engineering

The two optima ask different things of the field.

* **Near zero field**, at <!--v:B7-->+59 mG<!--/v--> in chapter 7, ⟨n⟩ after 10 ms is lowest, <!--v:low_n-->5.2 × 10⁻³<!--/v-->. δ_Z moves by <!--v:dz_slope-->1.40<!--/v--> kHz per mG against the width of the narrow resonance of the second system, γ₊⁽²⁾/2π = <!--v:width2_7-->26<!--/v--> kHz at the optimum of chapter 7, so that about <!--v:field_scale-->19<!--/v--> mG moves it off the red sideband. With the tones held at their frequencies, a quasi-static field noise of <!--v:noise_axial7-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩, and one of <!--v:noise_iso7-->14<!--/v--> mG rms in each direction does too. A field across the fiber tilts the quantization axis by the ratio of the two fields, <!--v:tilt_low-->9.7<!--/v-->° for 10 mG across <!--v:B7-->+59 mG<!--/v-->, and gives each beam a π component.
* **At high field**, at <!--v:high_B-->+30.0 G<!--/v-->, ⟨n⟩ after 10 ms is <!--v:high_n-->8.2 × 10⁻³<!--/v-->, <!--v:high_factor-->1.58<!--/v--> times higher. A field noise of tens of milligauss is a relative change of 10⁻³: it moves the leak transitions by tens of kilohertz against detunings of tens of megahertz, moves the clock pair by <!--v:clock_slope30-->23<!--/v--> Hz per mG, and tilts the quantization axis by <!--v:tilt_high-->0.33<!--/v--> mrad for 10 mG across. With the tones held, ⟨n⟩ rises by 1 percent when the axial field moves by <!--v:hf_axial1-->0.2<!--/v--> G and by 10 percent at <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of the field, and a field of <!--v:hf_trans_B-->1<!--/v--> G across the axis changes it by <!--v:hf_trans-->−9<!--/v--> percent.

With the tones held, the optimum near zero field cools better below about <!--v:cross_axial-->17<!--/v--> mG rms of quasi-static field noise along the fiber, or <!--v:cross_iso-->12<!--/v--> mG rms in each direction, and the optimum at high field above. The choice is therefore one of engineering, set by the field the laboratory can hold: near zero field, coils that cancel the background field with a field sensor in a feedback loop, or a magnetic shield, to keep the field stable to a few milligauss in every direction. At high field, a field of tens of gauss along the fiber from a solenoid or a pair of coils, with a current stable to about a percent, switched on after the lattice is loaded, and with its field at the other parts of the apparatus accounted for ([DESIGN.md](../../DESIGN.md#two-field-configurations)).

**Discussion.** The low field gives the lower ⟨n⟩ and asks for a quiet field. The high field gives up a factor of <!--v:high_factor-->1.58<!--/v--> and is robust. Both are optima of the same apparatus and the same four tones, which the searches reach from different starting fields.

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
