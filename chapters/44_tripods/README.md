# 44. Tripods and double EIT

<!-- begin nav -->
[← 43. Estimators of the axial occupation](../43_claims/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [45. Raman pulses with the light of the lattice →](../45_lattice_light/README.md)
<!-- end nav -->

A second control on the excited sublevel of the clock pair gives the atom a second dark point and a second narrow resonance. In published proposals and experiments with ions this tripod lowers the final occupation, or it cools several motions at once. This chapter computes its effect on the atoms in the fiber.

For an atom at rest it does not lower ⟨n⟩. In the moving cloud on the D1 line it does, since the axial frequency of an atom changes along its orbit. The two resonances cool at two distances from the axis, and ⟨n⟩ falls from <!--v:more_none-->0.014<!--/v--> to <!--v:more_control-->0.0099<!--/v-->. The second control is weak, and the field may deviate by <!--v:holds_control-->40<!--/v--> mG. On the D2 line one resonance already follows the atoms, and the second control stays off.

## Two dark points

![The light of the clock pair of the D1 line with a second control](images/fig1_scheme.png)

*__Fig. 44.1. A tripod on the D1 line.__ The second control has σ⁺ light and joins |2,−1⟩ to |2′,0⟩, the excited sublevel of the clock pair. The circle marks the two-photon resonance of the pair. The settings are those of the vermilion line in Fig. 44.2a.*

The probe takes the atom from |1⟩ to the excited sublevel |e⟩. Two controls join |2⟩ and |3⟩ to the same |e⟩ (Fig. 44.1). They shift their sublevels by δ₂ and δ₃, and the two-photon resonance with |3⟩ lies s above that with |2⟩. A weak probe at the two-photon detuning x then excites the atom in proportion to 1/|D|², with

```math
D(x) = \Delta + x + \frac{i\Gamma}{2} - \Delta \left[ \frac{\delta_2}{x} + \frac{\delta_3}{x - s} \right]. \qquad (44.1)
```

The excitation vanishes at x = 0 and at x = s. It peaks where the bracket equals one, at

```math
x_\pm = \frac{1}{2} \left[ s + \delta_2 + \delta_3 \pm \sqrt{(s + \delta_2 + \delta_3)^2 - 4 s \delta_2} \right]. \qquad (44.2)
```

The [appendix](APPENDIX.md) derives both and gives the widths of the two resonances. Two uses of them are known.

- With s = −ω_z the second dark point lies on the blue sideband. For δ₃ = 2(ω_z − δ₂) one resonance stays on the red sideband (Fig. 44.2a). The leading processes that heat the atom then vanish [1].
- With s between two trap frequencies each resonance lies on the red sideband of its own motion. Ions have been cooled in this way in all three directions at once [2] and in long chains [3].

## Atom at rest

![The excitation by a weak probe with one control and with two, and the mean occupation of an atom at rest against the share of the second control](images/fig2_dark_points.png)

*__Fig. 44.2. A dark point on the blue sideband.__ (a) The excitation of a four-level atom by a weak probe at Δ/2π = 80 MHz, with one control and with a second one that gives a quarter of the light shift. (b) ⟨n⟩ of an atom at rest against this share, for the four-level atom in its stationary state and for ⁸⁷Rb between 7 and 10 ms. For ⁸⁷Rb every other setting is searched at each point.*

In the four-level atom ⟨n⟩ falls with every part of the light shift that moves to the second control (Fig. 44.2b). In ⁸⁷Rb it rises, from <!--v:rest_one-->0.0010<!--/v--> with one control to <!--v:rest_quarter-->0.0042<!--/v--> with a quarter of the shift and <!--v:rest_most-->0.011<!--/v--> with four fifths of it, at Δ/2π = 80 MHz.

Two causes add up. The first is that the blue sideband gives a small part of the heating. Its limit (Γ/4Δ)² is <!--v:limit_80-->0.00032<!--/v--> at this detuning, <!--v:blue_part-->32<!--/v--> percent of ⟨n⟩. The rest comes from the light that empties the other sublevels, and no dark point removes it.

The second cause is the light of the second control itself. It is σ⁺ light on F = 2 and drives |2,+1⟩, a part of the dark state, to |2′,+2⟩. Without this path a second control with 3 percent of the shift reaches <!--v:path_less-->0.0024<!--/v--> at 40 MHz, compared with <!--v:path_whole-->0.0028<!--/v--> with it and <!--v:path_one-->0.0020<!--/v--> with one control.

## Optimization of every setting

![The mean occupation against the detuning of the pair for an atom at rest and for the moving cloud, with each further tone](images/fig3_detuning.png)

*__Fig. 44.3. The detuning of the pair.__ The estimate of ⟨n⟩ for the clock pair on the D1 line, (a) for an atom at rest on the axis and (b) for the moving cloud from 200/30 µK. Every other setting is searched at each point, also from the settings of the neighboring points and of the other schemes.*

At rest the search turns the second control off (Fig. 44.3a). The lowest ⟨n⟩ is <!--v:r_d1_one-->0.0010<!--/v--> at <!--v:r_d1_one_MHz-->80<!--/v--> MHz with it and without it. A second probe does not lower ⟨n⟩ at this detuning either. An atom that never leaves the axis needs one narrow resonance on one sideband.

The moving cloud behaves in the opposite way (Fig. 44.3b). A second control lowers the estimate from <!--v:w_d1_one-->0.011<!--/v--> at <!--v:w_d1_one_MHz-->59<!--/v--> MHz to <!--v:w_d1_upper-->0.0076<!--/v--> at <!--v:w_d1_upper_MHz-->80<!--/v--> MHz, and a second probe lowers it to <!--v:w_d1_probes-->0.0059<!--/v-->. The second control then has <!--v:second_power-->4<!--/v--> percent of the light shift of the first one. On the D2 line the search turns it off and leaves the <!--v:w_d2_one-->0.011<!--/v--> of one control.

## Two distances from the axis

![The rate of cooling at every distance from the axis for any axial frequency, with one control, with a second control and with a second probe, and the rate at the axial frequency of the lattice](images/fig4_across.png)

*__Fig. 44.4. The cooling across the core__ on the D1 line. (a) to (c) The rate of n = 1 → 0 in the light at each distance from the axis, for a site with any axial frequency. The line is the axial frequency of the lattice there, and the dashed lines follow from the [amplitude](APPENDIX.md#e-the-branches-across-the-core) of the pair and of the tripod. (d) The rate along the solid line. The gray area is the radial distribution of the atoms.*

An atom cools where the narrow resonance meets its axial frequency. Away from the axis the light shift of the control falls faster than this frequency, so that one resonance meets it at one distance, <!--v:top_one-->7.8<!--/v--> µm (Fig. 44.4a). Atoms on orbits that stay nearer to the axis or farther out cool slowly.

The second control puts its dark point near this crossing. The resonance splits there into the two branches of Eq. (44.2), which cross the axial frequency at <!--v:top_near-->5.2<!--/v--> and <!--v:top_far-->10.6<!--/v--> µm (Fig. 44.4b). Each branch cools more slowly than the single resonance does at its best place. Together they reach more of the orbits, which lowers ⟨n⟩ of the cloud. A second probe opens a second channel with another pair of sublevels and gives nearly the same picture (Fig. 44.4c, [chapter 34](../34_cooling_channels/README.md#the-rate-across-the-core)).

On the D2 line the resonance of one control stays near the axial frequency from the axis to 14 µm, because the next hyperfine level shifts the pair. In the mean over the atoms the rate is <!--v:reach_d2-->67<!--/v--> percent of the highest one for any axial frequency, compared with <!--v:reach_d1-->17<!--/v--> percent on the D1 line. The search leaves the second control off there.

## Additional tone

![The mean occupation of the clock pair on both lines without a further tone and with each of three further tones, and the estimate of the D1 line against an error of the field](images/fig5_one_more.png)

*__Fig. 44.5. One more tone, used in three ways.__ (a) ⟨n⟩ of the clock pair in the moving clouds on both lines, with every setting searched for each symbol. The open symbols are clouds that start in every axial level. The bars are standard errors. (b) The estimate for the D1 line against a steady error of the field, with the settings held.*

One more tone can serve in three ways (Fig. 44.5a). A second control lowers ⟨n⟩ of the D1 line from <!--v:more_none-->0.014<!--/v--> to <!--v:more_control-->0.0099<!--/v--> and a second probe to <!--v:more_probe-->0.0074<!--/v-->. A tone far from resonance that shifts the two sublevels lowers it to <!--v:more_shift-->0.0049<!--/v--> ([chapter 34](../34_cooling_channels/README.md#light-shift-by-a-further-tone)). With the atoms of every axial level the four values are <!--v:whole_none-->0.015<!--/v-->, <!--v:whole_control-->0.0095<!--/v-->, <!--v:whole_probe-->0.0073<!--/v--> and <!--v:whole_shift-->0.0054<!--/v-->. On the D2 line the second probe takes the place of the first one, which the search turns nearly off. The stretched pair is left and reaches <!--v:more2_probe-->0.0074<!--/v-->, compared with <!--v:more2_none-->0.012<!--/v--> for the clock pair.

Several further tones at once have no further effect on the D1 line. Beside the shifting tone the searches turn a second and a third control off and reach an estimate of <!--v:s_upper_and_shift-->0.0045<!--/v-->, as with that tone alone (<!--v:s_shift-->0.0045<!--/v-->). A second probe beside it reaches <!--v:s_probes_and_shift-->0.0046<!--/v-->. Without the shifting tone two further controls reach <!--v:s_both_controls-->0.0078<!--/v-->, compared with <!--v:w_d1_upper-->0.0076<!--/v--> with one of them.

The field separates them (Fig. 44.5b). Both |2,−1⟩ of the second control and the second pair of the second probe move with the field against the clock pair. The second control gains over the clock pair alone within <!--v:holds_control-->40<!--/v--> mG, and the second probe within <!--v:holds_probe-->10<!--/v--> mG. The shifting tone keeps its value at every error of this range.

The [appendix](APPENDIX.md) derives the resonances, and the [validation](VALIDATION.md) compares them with the density matrix.

## References

1. J. Evers and C. H. Keitel, Europhys. Lett. **68**, 370 (2004).
2. N. Scharnhorst *et al.*, Phys. Rev. A **98**, 023424 (2018).
3. L. Feng *et al.*, Phys. Rev. Lett. **125**, 053001 (2020).
