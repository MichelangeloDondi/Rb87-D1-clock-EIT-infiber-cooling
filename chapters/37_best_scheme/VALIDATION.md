# Chapter 37 validation

<!-- begin nav -->
[← 36. Raman sideband cooling of the same cloud](../36_raman_cooling/README.md) · [37. Cooling schemes under equal conditions](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [38. Time-dependent cooling light →](../38_changing_light/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. A second program for the pulses](#a-a-second-program-for-the-pulses) · [B. The estimates](#b-the-estimates) · [C. The collisions](#c-the-collisions) · [D. The noise of the lattice](#d-the-noise-of-the-lattice) · [E. Published EIT cooling](#e-published-eit-cooling) · [F. One atom in an optical tweezer](#f-one-atom-in-an-optical-tweezer) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. A second program for the pulses

`core/pulses_again.py` computes the pulses a second time from the constants of the atom, without the other modules of `core/`. It has an angular algebra, orbits and a chain of photons of its own, and leaves out the mixing of the excited sublevels by the lattice. `core/test_pulses_again.py` compares it with the estimate of [chapter 36](../36_raman_cooling/APPENDIX.md#c-the-search) without this mixing. In a steady field both programs give 0.0002 for the pulses on |1,−1⟩, and 0.0025 and 0.0027 for those on |1,0⟩. With errors of the field of −30 and 50 mG they agree within a third.

## B. The estimates

The searches use estimates, and the clouds give the values. Over the conditions of Fig. 37.2 the ratio of the cloud to the estimate has the median <!--v:ratio_mid-->1.1<!--/v-->, and 80 percent of the ratios lie between <!--v:ratio_first-->0.9<!--/v--> and <!--v:ratio_last-->1.3<!--/v-->.

From 400/60 µK the clouds of the pulses hold 24 axial levels and those of EIT cooling 16. With 24 levels the stretched pair reaches <!--v:hot_levels-->(10.0 ± 2.4) × 10⁻³<!--/v--> from there, since one atom in some thousands climbs to them ([chapter 32](../32_free_tones/VALIDATION.md#c-the-numerics-of-the-clouds)). The order of the schemes stays the same.

## C. The collisions

The clouds with several atoms in a site use the collisions of [chapter 23](../23_density/VALIDATION.md) for both methods. A collision gives several quanta, so that these clouds hold 24 axial levels in place of 16. Without partners the pulses on |1,−1⟩ then reach <!--v:levels_24-->(4.42 ± 0.44) × 10⁻⁴<!--/v-->, compared with <!--v:levels_16-->(5.12 ± 0.62) × 10⁻⁴<!--/v--> with 16 levels.

A sum tests the clouds. The rise of ⟨n⟩ per partner is

```math
\frac{d\langle n\rangle}{dN_\mathrm{p}} = \Gamma_1 \sum_n P(n) \int_0^\infty \left[\langle n\rangle_n(t) - \langle n\rangle_\infty\right] dt, \qquad (V37.1)
```

with Γ₁ the rate of the collisions with one partner, P(n) the levels after a collision and ⟨n⟩ₙ(t) the occupation of an atom that starts in the level n. The estimate of each scheme gives the integral, and Γ₁ is <!--v:collisions_s-->7.1<!--/v--> per second. With 24 levels the sum is <!--v:sum_end-->0.0059<!--/v--> for the pulses on |1,−1⟩, <!--v:sum_stretched-->0.0066<!--/v--> for the stretched pair and <!--v:sum_clock-->0.0086<!--/v--> for the clock pair. The clouds rise by <!--v:per_partner_end-->0.0065<!--/v-->, <!--v:per_partner_stretched-->0.0061<!--/v--> and <!--v:per_partner_clock-->0.0085<!--/v-->.

Γ₁ comes from the positions and the velocities of the atoms. It is <!--v:less_often-->0.78<!--/v--> times that of Eq. (23.2), and a count in the cloud gives <!--v:counted_s-->7.6<!--/v--> per second. Replacing one part of the equation after the other gives the reasons. The atoms lie further out than their partners (<!--v:less_places-->9<!--/v--> percent). The depth of the trap limits their velocities (<!--v:less_velocities-->9<!--/v--> percent). The zero-point amplitude grows away from the axis (<!--v:less_amplitude-->6<!--/v--> percent).

Two approximations remain. A site on the axis binds 48 levels, and the clouds hold 24 of them. With 40 levels the sums are <!--v:all_levels_end-->0.0070<!--/v-->, <!--v:all_levels_stretched-->0.0076<!--/v--> and <!--v:all_levels_clock-->0.010<!--/v-->. The partners of the model have the whole thermal distribution of velocities. The depth of the trap cuts it, which lowers the heat of a collision by <!--v:less_heat-->19<!--/v--> percent.

![The mean occupation of the two leading schemes for two numbers of axial levels and two distributions of the velocities of the partners](images/figv1_crossed.png)

*__Fig. V37.1. The two approximations of the collisions.__ ⟨n⟩ of the pulses on |1,−1⟩ and of the stretched pair with <!--v:crossed_partners-->5<!--/v--> partners at fixed settings. The clouds hold 24 or 40 axial levels. The partners have all the velocities of the thermal distribution or those of bound atoms alone.*

Clouds test both at once (Fig. V37.1). With 40 levels and bound partners the pulses reach <!--v:crossed_end-->(1.076 ± 0.079) × 10⁻²<!--/v--> and the stretched pair <!--v:crossed_stretched-->(1.571 ± 0.052) × 10⁻²<!--/v-->. The clouds of this chapter give <!--v:crossed_base_end-->(1.066 ± 0.033) × 10⁻²<!--/v--> and <!--v:crossed_base_stretched-->(1.678 ± 0.031) × 10⁻²<!--/v--> at the same settings. The changes are <!--v:crossed_change_end-->+1 ± 8<!--/v--> and <!--v:crossed_change_stretched-->−6 ± 4<!--/v--> percent.

## D. The noise of the lattice

`checks.py` heats an atom at rest on the axis by the two noises of the lattice alone. ⟨n⟩ follows the closed forms of [Appendix C](APPENDIX.md#c-the-noise-of-the-lattice) within one percent.

## E. Published EIT cooling

![The model of EIT cooling with the light of two published experiments, against the time and over the sites](images/figv2_experiments.png)

*__Fig. V37.2. The model with the light of two experiments.__ (a) ⟨n⟩ against the time in the lattice of three dimensions [1], for several Rabi frequencies of the control, with the measured value (star). (b) The share of the sites whose atoms end below ⟨n⟩, for both experiments at the best Rabi frequency. The band is the measured value of ref. [1]. (c) The momenta along one axis of the plane lattice after its slow release, in the model and in a fit of two Gaussians. The dotted line has the temperature that ref. [2] states for the colder part.*

Two experiments cooled ⁸⁵Rb by EIT in free-space lattices, on the D1 line near F′ = 3 and near zero field. `core/lattice_eit.py` computes an atom that moves along one axis of a site, with every sublevel of both hyperfine levels and every coherence. The light has the directions, polarizations and detunings of the papers. Several Rabi frequencies are tried, since the first paper does not state the transition of its 4.64 MHz.

In the lattice of three dimensions six beams of the control and six of the probe meet, and each pair returns at its own frequency [1]. Their phases are random at each of <!--v:try_sites-->48<!--/v--> sites. After the 2 ms of the experiment the model reaches <!--v:try_six-->0.27 ± 0.04<!--/v-->, against 0.17 ± 0.04 measured. After 5 ms it reaches <!--v:try_six_later-->0.15 ± 0.02<!--/v--> (Fig. V37.2a). The paper derives ⟨n⟩ from the sidebands of a thermal distribution. The atoms of the model above the ground level then give <!--v:tried_six-->0.23<!--/v--> ± <!--v:tried_six_sem-->0.03<!--/v-->. In a field of 10 mG along the motion, the residual field of ref. [2], the two values after 2 ms are <!--v:stray_n-->0.17 ± 0.02<!--/v--> and <!--v:stray_read-->0.15 ± 0.02<!--/v-->.

In the other experiment the control forms a standing wave in the plane of the lattice [2]. With the powers of the paper the model reaches <!--v:try_plane-->0.48 ± 0.04<!--/v--> over all atoms without a field, and <!--v:rel_all-->0.25 ± 0.02<!--/v--> in the residual field of 10 mG that the paper states, here along the motion. The paper gives another quantity. It releases the lattice slowly and fits two Gaussians to the velocities. The colder one has 100 ± 20 nK, which the paper converts to ⟨n⟩ = 0.07 ± 0.04.

The same reading is possible in the model (Fig. V37.2c). In a slow release an atom of the level n ends in the Brillouin zone n + 1, with a uniform momentum inside it. A thermal distribution of the levels then has the temperature

```math
k_B T = \frac{3}{8} E_r \left[1 + 6 \langle n\rangle \left(1 + \langle n\rangle\right)\right], \qquad (V37.2)
```

with E<sub>r</sub> the recoil energy of light at 780 nm. This is Eq. (4) of the paper, in the form that Eq. (A40.2) of [chapter 40](../40_uses/APPENDIX.md) has for the fiber. For the four Rabi frequencies the fit of two Gaussians gives a colder part of <!--v:rel_share-->61 to 94<!--/v--> percent of the atoms. It has <!--v:rel_nK-->130 to 160<!--/v--> nK, and Eq. (V37.2) then gives ⟨n⟩ = <!--v:rel_n-->0.13 to 0.19<!--/v-->. The model therefore lies about a factor of two above the measurement. The paper also lowers the probe at the end. When the Rabi frequency of the probe falls to a twentieth within 0.5 ms, these values are <!--v:rel_lowered-->0.15 to 0.19<!--/v-->. Without a field they are <!--v:rel_calm-->0.15 to 0.19<!--/v--> with the probe held. A blur of the momenta of up to 0.75 ħk, as by the size of the cloud, changes ⟨n⟩ by at most <!--v:rel_blur-->26<!--/v--> percent.

The three-level theory predicts 0.01 [2]. Without a field the returned control is not the reason for the higher values of the model. With the whole control in one beam against the probe every site receives the same light. The model then reaches <!--v:try_oneway-->1.44 ± 0.08<!--/v--> after 3.5 ms and <!--v:try_oneway_later-->0.54 ± 0.04<!--/v--> after 2.5 times this time.

## F. One atom in an optical tweezer

![The mean occupation of one atom in an optical tweezer against the cooling time, in the model for two angles of the probe, in the measurement and in the theory of three levels](images/figv3_tweezer.png)

*__Fig. V37.3. The model with the light of a third experiment.__ ⟨n⟩ of one atom in an optical tweezer [3], for two angles between the probe and a mode across the axis. The square and the dashed line are the measured end and time constant, and the dotted line is the theory of three levels as the paper states it.*

The third experiment cooled one ⁸⁷Rb atom in an optical tweezer at 851 nm on the D2 line [3]. `core/tweezer.py` computes it with every sublevel of F = 2 and of 5P₃/₂, for <!--v:tw_atoms-->480<!--/v--> atoms at each angle. The atom had 1.18 ± 0.05 quanta after the cooling, and the theory of three levels gives 0.002.

With the probe at 45° to both modes across the axis the model reaches <!--v:tw_45-->0.57 ± 0.01<!--/v--> (Fig. V37.3). At 20° to one mode and 70° to the other the mean of the two is <!--v:tw_20-->1.07 ± 0.02<!--/v-->. The paper does not state this angle.

The control drives the dark sublevel |2,−2⟩ to F′ = 3. The dark state therefore sends out <!--v:tw_bright-->47<!--/v--> photons per ms, compared with <!--v:tw_dark-->0.16<!--/v--> with F′ = 2 alone, and <!--v:tw_upper-->94<!--/v--> percent of all photons come from F′ = 3. Without this level ⟨n⟩ of half of the atoms is below <!--v:tw_without-->0.001<!--/v-->, as in the theory of three levels. With it their median is <!--v:tw_median-->0.54<!--/v-->. The dark sublevels of this study belong to F = 1, 6.8 GHz from the light of the control.

## Reproduction

```bash
cd chapters/37_best_scheme
python run.py                       # results/*.json, hours on eight processes, after chapters 32 and 36, below 0.8 GB each
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A cloud with its number repeats to nine digits on macOS and on Linux.

## References

1. M. Xin, W. S. Leong, Z. Chen, Y. Wang, and S.-Y. Lan, Nat. Phys. **21**, 63 (2025).
2. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
3. C. H. Chow, B. L. Ng, V. Prakash, and C. Kurtsiefer, Phys. Rev. Research **6**, 023154 (2024).
