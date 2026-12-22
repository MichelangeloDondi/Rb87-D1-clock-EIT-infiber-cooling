# Theory: Magnetic-field optimization

<!-- begin nav -->
[← The D1 line of ⁸⁷Rb](d1_line.md) · [Theory](README.md) · [All chapters](../README.md#chapters) · [Index](../docs/INDEX.md) · [Four paths in two Λ systems →](four_paths.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [T.20 The second Λ system](#t20-the-second-λ-system) · [T.21 The optimum near zero field](#t21-the-optimum-near-zero-field) · [T.22 The sign of the field](#t22-the-sign-of-the-field) · [T.23 The optimum at high field](#t23-the-optimum-at-high-field) · [T.24 The two configurations of the field](#t24-the-two-configurations-of-the-field) · [References](#references)
<!-- end contents -->

## T.20 The second Λ system

The selection rules of Sect. T.17 let the probe (σ⁺) and the control (σ⁻) join the ground sublevels |1, m⟩ and |2, m + 2⟩ through |F′, m + 1⟩ for every m that exists in both hyperfine levels. For m = −1 this is the clock pair through |2′,0⟩. For m = 0 it is the pair |1,0⟩ and |2,+2⟩ through |2′,+1⟩. This second Λ system is the clock one translated by one unit of m_F, with other line strengths (Fig. T.11). The line strengths of the probe and the control legs are <!--v:dip_probe-->1/12<!--/v--> and <!--v:dip_control-->1/4<!--/v--> in the clock system, and <!--v:dip_probe2-->1/4<!--/v--> and <!--v:dip_control2-->1/6<!--/v--> in the second one.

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

At the settings of Table T.1 δ₊⁽²⁾/2π = <!--v:narrow2-->201<!--/v--> kHz. Eq. (T.38) then asks for δ_Z/2π = <!--v:dz_need-->100<!--/v--> kHz, which the field B = <!--v:B_star-->+71 mG<!--/v--> gives. The narrow resonances of both systems then lie on the red sideband, and both systems cool (Fig. T.10e). The searches of chapters 6 and 7 find <!--v:B6-->+52 mG<!--/v--> and <!--v:B7-->+59 mG<!--/v-->, close to this estimate. At their optima the light shifts of Eq. (T.37) place the narrow resonance of the clock pair farther from its dark resonance than that of the second system. Chapter 7 includes the paths through F′ = 1 of Sect. T.27. The dark resonances of the two systems must lie as far apart. This distance is <!--v:need6-->95<!--/v--> and <!--v:need7-->87<!--/v--> kHz in chapters 6 and 7. The fields of the two optima supply δ_Z/2π = <!--v:dz6-->73<!--/v--> and <!--v:dz7-->82<!--/v--> kHz. The light shifts of the ground sublevels by the other tones supply the rest.

The second system pays for its cooling. Only one system can have its dark resonance at the frequency of the probe. The second one lies δ_Z below its dark resonance, where its spectrum does not vanish. Its atoms therefore also scatter photons on the carrier. This is <!--v:S2_carrier-->1.5 × 10⁻⁵<!--/v--> of its own S₀ at the settings of Table T.1, against none for the clock pair. Each of these photons heats through its recoil. The optimum balances this heating against the cooling the second system gives ([Fano profile in chapter 6](../chapters/06_second_dark_state/README.md#the-two-λ-systems)).

**Discussion.** Near zero field the magnetic field is a fine tuning knob. It moves the dark resonance of the second system against that of the clock pair by <!--v:dz_slope-->1.40<!--/v--> kHz per mG. An offset of about ω_z/3 puts both narrow resonances on the red sideband. The atoms that leak into |1,0⟩ are then cooled where they land.

## T.22 The sign of the field

The offset δ_Z must be positive. The narrow resonance of the second system lies closer to its dark resonance than that of the clock pair, by

```math
\delta_+ - \delta_+^{(2)} \simeq \frac{\omega_z}{3} > 0.
```

The field must raise the dark resonance of the second system by as much. Only B > 0 does this, with δ_Z ∝ B (Fig. T.10e). With B < 0 the narrow resonance of the second system moves toward the carrier and the blue sideband, where its atoms heat. With the four tones held at their frequencies at the optimum of chapter 7, reversing the field raises ⟨n⟩ after 10 ms from <!--v:n_forward-->5.2 × 10⁻³<!--/v--> to <!--v:n_reversed-->2.9 × 10⁻²<!--/v-->.

The sign is relative to the helicities of the beams, as [Appendix D](APPENDIX.md#d-the-breitrabi-formula-and-the-clock-field) shows. The clock pair is the same for both signs, to the nuclear term of Eq. (T.33). The second system moves to the other side of it ([DESIGN.md](../docs/DESIGN.md#sign-of-the-field)).

**Discussion.** An experiment must calibrate the sign of the field together with the helicities of the beams. Scanning the field through zero shows the two signs as two different values of ⟨n⟩, with the cooling as the signal (Fig. 7.7a of [chapter 7](../chapters/07_f1_interference/README.md#magnetic-field)).

## T.23 The optimum at high field

The searches of chapters 6 and 7 that start at the clock field (3.23 G) end at <!--v:hf_B-->+30.0 G<!--/v-->. This is five hundred times the field of the optimum near zero field, with ⟨n⟩ after 10 ms <!--v:high_factor-->1.58<!--/v--> times higher. With the settings of either optimum held, ⟨n⟩ has a minimum near 60 mG and another near 30 G (Fig. T.10a). At 1 G it is about <!--v:sw_mid_factor-->30<!--/v--> times higher.

The two minima are two ways of dealing with the atoms that leave the clock pair (Fig. T.10b). The state |2′,0⟩ decays outside this pair two times in three (Sect. T.18), so that the atoms leave it repeatedly while they are cooled from ⟨n⟩ = <!--v:nbar7-->1.68<!--/v-->. Outside it an atom is not cooled, and the photons that bring it back heat it. The strong control empties |2,−1⟩ at <!--v:ex21_1G-->1.9 × 10⁵<!--/v--> s⁻¹, within microseconds at any field. The weak probe alone empties |1,0⟩ and |1,+1⟩, at rates that the field sets (Fig. T.10d).

![The two Λ systems and the leak transitions against the field](images/fig10_field.png)

*__Fig. T.10. The magnetic field and its two optima.__ (a) ⟨n⟩ after 10 ms of chapter 7 against the field along the fiber, with the settings of its optimum near zero field (solid) or at high field (dashed) held. The stars mark the two optima. (b) The populations of the sublevels outside the clock pair after 10 ms, at the settings of the optimum at high field. (c) The offset δ_Z/2π of the second Λ system, Eq. (T.36), with the change of the frequency of the clock pair. The dots mark the two frequency scales, Eqs. (T.38) and (T.40). (d) The closed forms of the rates at which the probe empties |1,0⟩ and |1,+1⟩ and the control |2,−1⟩, at the detunings of Eq. (T.39). (e) The dark resonance and the narrow peak of each system near zero field, at the settings of Table T.1. It crosses the red sideband for the second system at <!--v:B_star-->+71 mG<!--/v--> (dot). (f) The detunings of the probe and the control from the transitions out of the leak sublevels, from the diagonalization. The dotted lines mark Eq. (T.40).*

Below about 0.1 G the sublevel |1,0⟩ is nearly dark, as a ground state of the second Λ system near its two-photon resonance. At 1 mG the probe empties it at <!--v:ex10_1mG-->1.6 × 10⁻¹<!--/v--> s⁻¹, and <!--v:p10_1mG-->39<!--/v--> percent of the atoms stay in it. Near <!--v:B7-->+59 mG<!--/v--> the narrow resonance of the second system lies on the red sideband, and these atoms are cooled where they stay.

From about 0.1 G to a few gauss the second system no longer cools. At 1 G the probe empties |1,0⟩ and |1,+1⟩ at <!--v:ex10_1G-->3.1 × 10³<!--/v--> and <!--v:ex11_1G-->8.7 × 10³<!--/v--> s⁻¹, which leaves <!--v:p10_1G-->8.3<!--/v--> and <!--v:p11_1G-->3.4<!--/v--> percent there. An atom in |1,0⟩ waits <!--v:wait10_1G-->0.3<!--/v--> ms on average, uncooled. ⟨n⟩ is largest near <!--v:n_peak_B-->0.5<!--/v--> G, <!--v:n_peak-->3.3 × 10⁻¹<!--/v--> with the settings of the optimum at high field.

Near μ_B B = ħΔ the two rates are <!--v:ex10_hf-->3.1 × 10⁴<!--/v--> and <!--v:ex11_hf-->7.8 × 10⁴<!--/v--> s⁻¹, <!--v:ex10_gain-->10<!--/v--> and <!--v:ex11_gain-->9<!--/v--> times those at 1 G. They leave <!--v:p10_hf-->0.38<!--/v--> and <!--v:p11_hf-->0.15<!--/v--> percent. The cooling light itself returns the atoms to the clock pair.

**The detunings at high field.** The Zeeman shifts separate the transitions out of different sublevels by tens of megahertz. The probe and the control are held at the detuning Δ from the transitions of the clock pair. Their detunings from the transitions out of the other sublevels then change to first order in B as

```math
D_\mathrm{probe}(|1, m\rangle \to |2', m + 1\rangle) \simeq \Delta - \frac{2}{3}(m + 1)\frac{\mu_B B}{\hbar}, \qquad D_\mathrm{control}(|2, m\rangle \to |2', m - 1\rangle) \simeq \Delta - \frac{1}{3}(1 - m)\frac{\mu_B B}{\hbar}, \qquad (T.39)
```

from the g-factors g_F = −1/2 for F = 1, +1/2 for F = 2 and +1/6 for F′ = 2 [1] (Fig. T.10f). For B > 0 the probe approaches the transitions out of |1,0⟩ and |1,+1⟩. The control approaches those out of |2,−1⟩ and |2,0⟩. These are the sublevels into which |2′,0⟩ decays (Sect. T.18). Both tones stay Δ from the transitions of the clock pair. At the field

```math
\mu_B B = \hbar\Delta, \qquad (T.40)
```

the probe lies midway between its two transitions, Δ/3 from each. The control lies Δ/3 and 2Δ/3 above those out of |2,−1⟩ and |2,0⟩. For equal Rabi frequencies a tone scatters an atom at the detuning Δ/3 about (Δ/D)² = 9 times faster than at Δ. The tones therefore empty the leak sublevels within a few to tens of microseconds. The second system lies δ_Z ≃ Δ from its two-photon resonance and no longer cools.

At the optimum at high field of chapter 7 Δ/2π = <!--v:hf_Delta-->42.7<!--/v--> MHz. Eq. (T.40) gives B = <!--v:hf_estimate-->30.5<!--/v--> G. From the diagonalization at the depth of the lattice, the probe lies <!--v:hf_p0-->+14.6<!--/v--> MHz from |1,0⟩ → |2′,+1⟩ and <!--v:hf_p1-->−13.2<!--/v--> MHz from |1,+1⟩ → |2′,+2⟩. The control lies <!--v:hf_c1-->+14.8<!--/v--> MHz from |2,−1⟩ → |2′,−2⟩ and <!--v:hf_c0-->+28.8<!--/v--> MHz from |2,0⟩ → |2′,−1⟩.

**Minimum near μ_B B = ħΔ.** The two exits are fastest at different fields. The probe reaches the transition out of |1,+1⟩ at μ_B B = 3ħΔ/4 and that out of |1,0⟩ only at 3ħΔ/2. In the full model the two sublevels together hold the fewest atoms after 10 ms at <!--v:leak_min_B-->31<!--/v--> G, <!--v:leak_min-->0.53<!--/v--> percent, and ⟨n⟩ is lowest at <!--v:n_min_B-->30<!--/v--> G. At <!--v:B_last-->50<!--/v--> G the sublevel |1,+1⟩ holds <!--v:p11_50-->2.1<!--/v--> percent of the atoms and ⟨n⟩ is <!--v:n_50-->3.0 × 10⁻²<!--/v-->, <!--v:f_50-->3.7<!--/v--> times its minimum.

The sign of the field matters here as well. With B < 0 Eq. (T.39) moves the tones away from the leak transitions. At <!--v:hf_rev_B-->−30.0 G<!--/v--> ⟨n⟩ after 10 ms is <!--v:hf_rev_n-->0.90<!--/v-->, with the settings referred to the shifted transitions.

**Discussion.** Near zero field the field moves the dark resonance of the second system, on the scale ω_z/3 of Eq. (T.38). At high field it moves the tones onto the transitions out of the leak sublevels, on the scale Δ of Eq. (T.40) (Fig. T.10c). The cooling light itself then repumps, and the second system is given up.

## T.24 The two configurations of the field

![The two optima of the field in chapter 7](../chapters/07_f1_interference/images/fig8_two_optima.png)

*__Fig. 7.8 of [chapter 7](../chapters/07_f1_interference/README.md#high-field-optimum). The two optima of the field.__ (a, b) ⟨n⟩ and the population outside the clock pair after 10 ms against the field. (c, d) ⟨n⟩ and the populations of the leak sublevels against time. (e, f) ⟨n⟩ against the powers and the two-photon detuning.*

Near zero field ⟨n⟩ after 10 ms is lowest, <!--v:low_n-->5.2 × 10⁻³<!--/v--> in chapter 7. The offset δ_Z moves by <!--v:dz_slope-->1.40<!--/v--> kHz per mG against a narrow resonance of <!--v:width2_7-->26<!--/v--> kHz. About <!--v:field_scale-->19<!--/v--> mG therefore move it off the red sideband. With the tones held a quasi-static noise of <!--v:noise_axial7-->25<!--/v--> mG rms along the fiber doubles ⟨n⟩, and so does one of <!--v:noise_iso7-->14<!--/v--> mG rms in each direction. A field of 10 mG across the fiber tilts the quantization axis by <!--v:tilt_low-->9.7<!--/v-->° and gives each beam a π component.

At high field ⟨n⟩ is <!--v:high_n-->8.2 × 10⁻³<!--/v-->. A noise of tens of milligauss moves the leak transitions by tens of kilohertz against detunings of tens of megahertz, and the clock pair by <!--v:clock_slope30-->23<!--/v--> Hz per mG. ⟨n⟩ rises by 1 percent when the axial field moves by <!--v:hf_axial1-->0.2<!--/v--> G and by 10 percent at <!--v:hf_axial10-->0.6<!--/v--> G, <!--v:hf_rel10-->2<!--/v--> percent of the field. A field of 10 mG across the fiber tilts the axis by <!--v:tilt_high-->0.33<!--/v--> mrad, and one of <!--v:hf_trans_B-->1<!--/v--> G changes ⟨n⟩ by <!--v:hf_trans-->−9<!--/v--> percent.

With the tones held the optimum near zero field cools better below about <!--v:cross_axial-->17<!--/v--> mG rms of quasi-static field noise along the fiber, or <!--v:cross_iso-->12<!--/v--> mG rms in each direction. The optimum at high field cools better above. The choice is therefore one of engineering. Near zero field the laboratory needs a field stable to some ten milligauss in every direction, with coils in a feedback loop or a magnetic shield. At high field it needs tens of gauss along the fiber, with a current stable to about a percent and switched on after the lattice is loaded ([DESIGN.md](../docs/DESIGN.md#two-field-configurations)).

**Discussion.** The low field gives the lower ⟨n⟩ and asks for a quiet field. The high field gives up a factor of <!--v:high_factor-->1.58<!--/v--> and is robust. Both are optima of the same apparatus and the same four tones, which the searches reach from different starting fields.

## References

1. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
