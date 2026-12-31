# 31. ⁸⁵Rb in the same lattice

<!-- begin nav -->
[← 30. Raman thermometry in impure light](../30_thermometry_claims/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [32. Light with free tones →](../32_free_tones/README.md)
<!-- end nav -->

⁸⁵Rb is the isotope of the Raman sideband cooling measured inside a hollow-core fiber [1]. This chapter cools it by EIT in the lattice of the study, with the same light tuned to its lines. It takes the pairs of sublevels that the other chapters use for ⁸⁷Rb and follows their moving clouds.

The stretched pair reaches the lowest ⟨n⟩, as in ⁸⁷Rb. It reaches ⟨n⟩ = <!--v:p_d1_stretched-->0.016<!--/v--> on the D1 line and <!--v:p_d2_stretched-->0.022<!--/v--> on the D2 line, with a weak line that empties the other sublevels. The same pair of ⁸⁷Rb reaches <!--v:p87_d1_stretched-->0.011<!--/v--> on both lines, in fields of its own ([chapter 17](../17_stretched_pair/README.md)). The clock pair of ⁸⁵Rb shares the atoms with three further Λ systems and holds <!--v:share_d1_clock-->29<!--/v--> percent of them.

This chapter keeps the light of one laser with an EOM and one atom in a site. The same vapor holds 2.6 times more ⁸⁵Rb, and its atoms heat each other less. [Chapter 33](../33_aom_light/README.md#both-isotopes-from-the-same-vapor) therefore compares the clouds of both isotopes from the same vapor, in the light of an AOM for each tone and after one search for both.

## Levels and pairs

![The excited hyperfine levels of both isotopes on both lines, and the two-photon resonances of their Λ systems against the magnetic field](images/fig1_levels.png)

*__Fig. 31.1. Differences between the isotopes.__ (a) The excited hyperfine levels of both lines, above the lowest one. (b) The two-photon resonance of each Λ system of the σ⁺ probe and the σ⁻ control, relative to that of the clock pair. Each line names the sublevel of the probe. The shaded band has the width of the two red and blue sidebands on the axis.*

The nuclear spin of ⁸⁵Rb is I = 5/2. Its ground levels F = 2 and F = 3 lie <!--v:ground-->3.04<!--/v--> GHz apart, and together they have twelve sublevels, compared with eight in ⁸⁷Rb. The excited levels are less than half as far apart as in ⁸⁷Rb (Fig. 31.1a). On the D2 line only <!--v:d2_top-->121<!--/v--> MHz separate F′ = 3 from F′ = 4, and the control has to stay between them.

The probe and the control of the clock scheme join |F = I − 1/2, m⟩ and |F = I + 1/2, m + 2⟩. In a field B along the fiber the two-photon resonance of this Λ system moves by

```math
\frac{\delta_m}{2\pi} = \frac{2 g_J \mu_\mathrm{B} B}{(2I + 1) h} (m + 1). \qquad (31.1)
```

The clock pair has m = −1. ⁸⁵Rb has four Λ systems where ⁸⁷Rb has two, and they lie closer together, by <!--v:step-->0.93<!--/v--> MHz/G. The frequency of its clock pair |2,−1⟩, |3,+1⟩ does not change with the field at <!--v:clock_85-->0.36<!--/v--> G, against <!--v:clock_87-->3.23<!--/v--> G for ⁸⁷Rb. There the neighbors are <!--v:neighbor-->0.33<!--/v--> MHz away, about as far as the red sideband (Fig. 31.1b).

A pump cannot select this pair either. σ⁻ light on F = 2 → F′ = 2 leaves |2,−2⟩ dark and empties |2,−1⟩. It thus prepares another pair, |2,−2⟩ and |3,0⟩, called the end pair here. In ⁸⁷Rb the same light leaves |1,−1⟩ dark, so that its end pair is the clock pair. The third choice is the stretched pair |2,+2⟩, |3,+2⟩ in a tilted field ([chapter 17](../17_stretched_pair/README.md)). Its probe drives |3′,+3⟩ alone, since no other excited level that it reaches has a sublevel m′ = 3. The closer levels of ⁸⁵Rb therefore open no second path for the probe. On the D2 line the control also drives |3,+2⟩ to |4′,+3⟩. Without this path ⟨n⟩ of an atom at rest changes by at most <!--v:fourth-->6<!--/v--> percent.

## The stretched pair

![The stretched pair of ⁸⁵Rb on the D1 line and on the D2 line, with every sublevel at its computed energy](images/fig2_scheme.png)

*__Fig. 31.2. The stretched pair of ⁸⁵Rb, (a) on the D1 line and (b) on the D2 line.__ The control is blue and the probe green and dashed, at the settings of the clouds. Each part above one percent of the power of its beam is drawn, and the weak line is left out. The shaded arrows form the Λ system, and the circle marks its two-photon resonance. The star marks a part within a linewidth of its transition. The gray lines are the sublevels without the light of the lattice.*

The light of this pair empties the other sublevels of F = 2 slowly. A second drive of the EOM adds a weak line near F = 2 → F′ = 2, as for the same pair of ⁸⁷Rb on the D2 line ([chapter 17](../17_stretched_pair/README.md)). On the D1 line an atom on the axis leaves |2,−2⟩ at <!--v:slow_d1_stretched-->190<!--/v--> s⁻¹ without this line and at <!--v:fast_d1_stretched-->3,000<!--/v--> s⁻¹ with it (Fig. 31.3a). On the D2 line the rates fall away from the axis. At <!--v:slow_um-->10<!--/v--> µm the weak line raises the smallest of them from <!--v:slow_d2_stretched-->600<!--/v--> to <!--v:fast_d2_stretched-->1,300<!--/v--> s⁻¹ (Fig. 31.3b). The dark sublevel |2,+2⟩ keeps its atoms.

![The rates at which the sublevels of F = 2 decay across the core, with and without the weak line](images/fig3_line.png)

*__Fig. 31.3. The weak line.__ The rate at which an atom leaves each sublevel of F = 2 in the axial ground level, against its distance from the axis (a) on the D1 line and (b) on the D2 line. The dotted lines leave the weak line out.*

On the D2 line the cloud without the weak line reaches <!--v:p_d2_stretched_no_line-->0.041<!--/v-->, and with it <!--v:p_d2_stretched-->0.022<!--/v-->.

## The moving clouds

![The mean axial occupation of the moving cloud for four schemes and both isotopes, with the share of the atoms in the sublevel of the probe](images/fig4_clouds.png)

*__Fig. 31.4. Both isotopes in the same schemes.__ (a) ⟨n⟩ of the moving cloud from 200/30 µK, in pure light and in light of 20 dB, with the worse of two phases. (b) The atoms in the sublevel of the probe after 10 ms. The labels name the pairs of ⁸⁵Rb. The end pair of ⁸⁷Rb is its clock pair, with the pump laser of [chapter 12](../12_pump_laser/README.md).*

The clock pair reaches ⟨n⟩ = <!--v:p_d1_clock-->0.033<!--/v-->, <!--v:over_d1_clock-->1.8<!--/v--> times the value of ⁸⁷Rb (Fig. 31.4a). After 10 ms only <!--v:share_d1_clock-->29<!--/v--> percent of its atoms are in |2,−1⟩, and <!--v:share_end_d1_clock-->46<!--/v--> percent in |2,−2⟩ (Fig. 31.4b). A memory that uses the clock pair would lose the other atoms. With a pump the end pair reaches <!--v:p_d1_end-->0.028<!--/v--> and holds <!--v:share_d1_end-->77<!--/v--> percent of the atoms in |2,−2⟩.

The stretched pairs keep <!--v:share_d1_stretched-->95<!--/v--> percent of the atoms in |2,+2⟩ on the D1 line and <!--v:share_d2_stretched-->98<!--/v--> percent on the D2 line. In light of 20 dB they reach <!--v:db20_d1_stretched-->0.050<!--/v--> and <!--v:db20_d2_stretched-->0.029<!--/v-->, and the end pair <!--v:db20_d1_end-->0.034<!--/v-->.

## The experiment

Of natural rubidium 72 percent are ⁸⁵Rb [2]. Fig. 31.4 compares the two isotopes in the same schemes. The lasers at 780 nm reach both isotopes, whose lines lie about a gigahertz apart. The EOM runs at <!--v:ground-->3.04<!--/v--> GHz, compared with <!--v:ground_87-->6.83<!--/v--> GHz. The stretched pair moves by <!--v:pair_85-->1.87<!--/v--> MHz/G, against <!--v:pair_87-->1.40<!--/v--> MHz/G in ⁸⁷Rb, so that the same error of the field shifts it further. An error of the field of 10 mG raises ⟨n⟩ to <!--v:mG10_d1_stretched-->0.018<!--/v--> on the D1 line and to <!--v:mG10_d2_stretched-->0.039<!--/v--> on the D2 line, and an error of 20 mG to <!--v:mG20_d1_stretched-->0.023<!--/v--> and <!--v:mG20_d2_stretched-->0.18<!--/v-->. The end pair stays at <!--v:mG20_d1_end-->0.031<!--/v--> with 20 mG and rises to <!--v:mG50_d1_end-->0.050<!--/v--> with 50 mG.

At <!--v:ground-->3.04<!--/v--> GHz a modulator for each tone makes the light without the EOM. [Chapter 33](../33_aom_light/README.md#both-isotopes-from-the-same-vapor) optimizes this light for both isotopes and follows the collisions in their clouds.

The [appendix](APPENDIX.md) gives the atomic data and the settings, and the [validation](VALIDATION.md) the tests of the model with this isotope.

## References

1. W. S. Leong, M. Xin, Z. Chen, S. Chai, Y. Wang, and S.-Y. Lan, Nat. Commun. **11**, 5295 (2020).
2. D. A. Steck, *Rubidium 85 D Line Data*, revision 2.3.4 (2025), available online at https://steck.us/alkalidata.
