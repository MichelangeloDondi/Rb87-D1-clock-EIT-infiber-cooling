# Chapter 39 validation

<!-- begin nav -->
[← 38. Time-dependent cooling light](../38_changing_light/README.md) · [39. Circularly polarized lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [40. Applications of the cooled cloud →](../40_uses/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Four published measurements](#a-four-published-measurements) · [B. The light shifts](#b-the-light-shifts) · [C. The stretched pair in two other programs](#c-the-stretched-pair-in-two-other-programs) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. Four published measurements

![The model against the contrast of an interferometer and the decay of a memory in a hollow-core fiber, against the light shift of the clock pair at other wavelengths, and against four fields without a light shift](images/figv1_published.png)

*__Fig. V39.1. The model against experiments.__ (a) The contrast of a microwave interferometer with ⁸⁵Rb at 875 nm inside a fiber [1]. (b) The light returned by a memory at 821 nm [2]. The dashed lines are the curves that the papers fit to their data. (c) The light shift of the clock pair at 3.23 G in σ⁺ light over that of the sublevels m = 0 [3]. (d) The fields at which circular light leaves a transition without a shift [3, 4].*

The first experiment held ⁸⁵Rb in the two sublevels m = 0, in a lattice 537 µK deep and at 90 µK across the core. Its contrast fell with the time constant 3.0 ± 0.1 ms. The model gives <!--v:pub_contrast-->2.5<!--/v--> ms, and <!--v:pub_contrast_77-->3.1<!--/v--> ms at 77 µK.

The second one stored light at 821 nm, with 0.823 ± 0.010 ms. The paper states neither the depth nor the temperature. With those of the first experiment the model gives <!--v:pub_memory-->0.63<!--/v--> ms, and at 70 µK <!--v:pub_memory_70-->0.83<!--/v--> ms.

The third one measured the light shift of the clock pair of ⁸⁷Rb in circular light. At 806 nm 95 ± 2 percent of the shift was gone. The model leaves <!--v:pub_left-->3<!--/v--> percent there. It puts the field without a shift at <!--v:pub_zero-->3.39<!--/v--> G, against 3.43 ± 0.03 G measured.

The fourth one found the fields at which circular light of 1063.8 nm leaves three transitions of ⁸⁷Rb without a shift, in a lattice of up to 64 µK [4]. The measured fields are <!--v:measured_m0-->4.20 ± 0.01<!--/v-->, <!--v:measured_clock-->5.37 ± 0.01<!--/v--> and <!--v:measured_otherclock-->5.93 ± 0.02<!--/v--> G (Fig. V39.1d). The model gives <!--v:free_m0-->4.19<!--/v-->, <!--v:free_clock-->5.32<!--/v--> and <!--v:free_otherclock-->5.94<!--/v--> G. The deeper lattice of this study lowers the field of the clock pair to <!--v:zero-->5.25<!--/v--> G.

## B. The light shifts

In σ⁺ light the sums over states for each sublevel agree with their scalar, vector and tensor parts within 0.3 percent. The vector part of 5S₁/₂ follows the ratio of the matrix elements of the two D lines closely. The model takes it from these lines, as a field of <!--v:vector_lines-->0.169<!--/v--> G on the axis. The sums over states give <!--v:vector_sums-->0.162<!--/v--> G and <!--v:still_sums-->5.49<!--/v--> G for the field without a shift. With the elements measured since [5] they give <!--v:vector_measured-->0.170<!--/v--> and <!--v:still_measured-->5.23<!--/v--> G, close to the <!--v:zero-->5.25<!--/v--> G of the model.

Circular light separates the two sublevels of the stretched pair by <!--v:circle_kHz-->230<!--/v--> kHz in the model. The two D lines give <!--v:circle_hand-->231<!--/v--> kHz by hand.

## C. The stretched pair in two other programs

![The occupation of an atom held at a distance from the axis in the model and in a second program, and that of moving clouds as wave functions and on classical orbits](images/figv2_programs.png)

*__Fig. V39.2. The stretched pair of the D₁ line.__ (a) ⟨n⟩ after 10 ms of an atom held at a distance from the axis, with independent tones. (b) ⟨n⟩ of the moving atoms with one laser in circular lattice light. The whole motion of the same atoms is a wave function or a classical orbit across the core with quantum states along the fiber.*

The program of product states ([chapter 11](../11_d2_line/VALIDATION.md)) takes the vector shift from the two D lines alone and shares only the measured constants with the model. On the axis it gives ⟨n⟩ = <!--v:second_axis_plus-->0.0040<!--/v--> in circular light, compared with <!--v:model_axis_plus-->0.0037<!--/v--> in the model. In linear light the two are <!--v:second_axis_lin-->0.011<!--/v--> and <!--v:model_axis_lin-->0.011<!--/v--> (Fig. V39.2a).

The program of [chapter 14](../14_polarization/VALIDATION.md) follows the whole motion of an atom as a wave function. From 7 to 10 ms <!--v:wave_atoms-->300<!--/v--> atoms reach <!--v:wave_circle-->0.0016 ± 0.0005<!--/v--> in it and <!--v:orbit_circle-->0.0021 ± 0.0004<!--/v--> on their orbits (Fig. V39.2b). In the axial ground level are then <!--v:wave_ground-->99.9<!--/v--> and <!--v:orbit_ground-->99.8<!--/v--> percent of them. The clouds of the chapter hold 4,400 atoms and reach <!--v:circle_one_plus-->0.0034<!--/v-->. Ten of the 300 atoms hold more than half of their ⟨n⟩, which therefore depends on the choice of the atoms.

## Reproduction

```bash
cd chapters/39_circular_lattice
python run.py                       # results/*.json
python plots.py                     # images/ and the generated numbers of the pages
python checks.py
```

## References

1. M. Xin, W. S. Leong, Z. Chen, and S.-Y. Lan, Phys. Rev. Lett. **122**, 163901 (2019).
2. W. S. Leong, M. Xin, C. Huang, Z. Chen, and S.-Y. Lan, Phys. Rev. Research **2**, 033320 (2020).
3. R. Chicireanu, K. D. Nelson, S. Olmschenk, N. Lundblad, A. Derevianko, and J. V. Porto, Phys. Rev. Lett. **106**, 063002 (2011).
4. Y. O. Dudin, R. Zhao, T. A. B. Kennedy, and A. Kuzmich, Phys. Rev. A **81**, 041805(R) (2010).
5. A. J. Fallon, E. R. Moan, E. A. Larson, and C. A. Sackett, Phys. Rev. A **105**, L030802 (2022).
