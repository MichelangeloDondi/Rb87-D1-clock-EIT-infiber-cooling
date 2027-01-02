# 47. Launch of the light into the fiber

<!-- begin nav -->
[← 46. Cesium in the same lattice](../46_cesium/README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md)
<!-- end nav -->

The light at the atoms depends on how it enters the fiber. A Gaussian beam fills several modes of the core, and [chapter 19](../19_guided_mode/README.md#the-launch-of-the-two-cooling-beams) shows that these modes determine ⟨n⟩ of the clock pair. This chapter follows the light from the launch lens to the atoms, for beams on the axis of the core and beside it.

A round iris in front of each launch lens lowers the light outside the mode LP₀₁ from <!--v:gauss_other-->1.1<!--/v--> to <!--v:iris_other-->0.16<!--/v--> percent of the guided power. It brings <!--v:iris_power-->53<!--/v--> percent of the incident light into this mode, compared with <!--v:gauss_power-->97<!--/v--> without it. The clock pair then reaches ⟨n⟩ = <!--v:iris_mean-->0.0189 ± 0.0008<!--/v--> on average over five sets of phases of the modes. With Gaussian beams it reaches between <!--v:gauss_low-->0.027<!--/v--> and <!--v:gauss_high-->0.048<!--/v-->. A focus that lies 1 µm beside the axis gives <!--v:one_low-->0.019<!--/v--> to <!--v:one_high-->0.024<!--/v-->, and one at 2 µm <!--v:two_low-->0.024<!--/v--> to <!--v:two_high-->0.039<!--/v-->. Over 32 assumed sets of conditions the irises lower the median of ⟨n⟩ from <!--v:sets_before-->0.062<!--/v--> to <!--v:sets_iris-->0.051<!--/v-->. Two scans of the launch center the beam within <!--v:half_error-->0.2<!--/v--> µm and <!--v:width_error-->0.3<!--/v--> mrad.

## Iris in front of the launch lens

![A beam that passes an iris and a lens into the core, the field of three beams at the end of the fiber, and the light outside the first mode against the radius of the iris](images/fig1_iris.png)

*__Fig. 47.1. The launch through an iris.__ (a) The beam, the iris, the lens and the end of the fiber. (b) The field at the end of the fiber of LP₀₁, of a beam behind the iris and of a Gaussian beam of <!--v:gauss_um-->18.4<!--/v--> µm. (c) The share of the guided power outside LP₀₁ against the radius of the iris, with the beam held.*

A Gaussian focus runs smoothly past the wall of the core, where the field of LP₀₁ ends. The difference between the two fields fills the higher modes. An iris in front of the lens changes the shape of the focus. With its rim at the angle θ seen from the fiber, the focus has the field

```math
E(r) \propto \int_0^{\sin\theta} e^{-(s/s_0)^2} J_0(k s r) s ds, \qquad (47.1)
```

with s₀ set by the radius of the beam at the lens. This field passes through zero close to the wall (Fig. 47.1b). An evenly lit iris of the radius $`0.61\lambda f/a`$ puts the first dark ring of its diffraction pattern there, with f the focal length. For a beam 1.5 times as wide as the iris the best radius is the same within one percent. Here $`a`$ is <!--v:core_um-->26.1<!--/v--> µm, the radius of the round core whose mode LP₀₁ has the 1/e² radius of <!--v:mode_um-->19<!--/v--> µm of this study.

With a lens of <!--v:focal-->150<!--/v--> mm this iris has a radius of <!--v:iris_mm-->2.74<!--/v--> mm, and the beam one of <!--v:beam_mm-->4.1<!--/v--> mm. The best radius follows the mode of the fiber. For a mode 3 percent wider or narrower than assumed the light outside LP₀₁ rises to at most <!--v:mode3_other-->0.31<!--/v--> percent, and for 6 percent to <!--v:mode6_other-->0.72<!--/v-->. The inscribed circle of the core, 24.5 µm in radius, would require an iris of <!--v:iris_inscribed-->2.9<!--/v--> mm. The angles of the light behind the fiber scale as $`1/a`$ and measure this radius.

Each iris is in the path of its own color, before the dichroic mirror that joins them. The iris passes the middle of the beam alone, and <!--v:iris_power-->53<!--/v--> percent of the incident power reach LP₀₁, compared with <!--v:gauss_power-->97<!--/v--> percent. The cooling takes less than a microwatt, so that this loss is negligible.

The lattice needs its power. An iris of <!--v:lattice_iris_mm-->4.3<!--/v--> mm around a beam of <!--v:lattice_beam_mm-->3.4<!--/v--> mm brings <!--v:lattice_power-->94<!--/v--> percent of it into LP₀₁ and leaves <!--v:lattice_other-->0.33<!--/v--> percent of the guided light in other modes.

## Beams on the axis

![The mean axial occupation for five lengths of the fiber with Gaussian beams and with an iris for every beam, and its estimate against the error of the radius of the iris](images/fig2_centered.png)

*__Fig. 47.2. Beams on the axis.__ (a) ⟨n⟩ of the clock pair on the D2 line with one EOM, for five lengths of the fiber that stand for five sets of phases of the modes. (b) The estimate against the radius of the iris in front of the lens of the cooling light, for the same lengths. The band spans the values of (a) with Gaussian beams.*

The clouds are those of chapter 19 in the light for one mode. The returned light is the image of the fiber end near the atoms, as the double pass through the AOM makes it. The modes run apart along the fiber, so that every length gives another set of phases.

With an iris for every beam ⟨n⟩ stays close to the <!--v:alone-->0.016<!--/v--> of LP₀₁ alone (Fig. 47.2a). Its mean over the five lengths is <!--v:iris_mean-->0.0189 ± 0.0008<!--/v-->, compared with <!--v:gauss_mean-->0.038 ± 0.002<!--/v--> with Gaussian beams. In five fibers near 100 mm, which have other sets of phases, Gaussian beams gave <!--v:near_low-->0.024<!--/v--> to <!--v:near_high-->0.062<!--/v--> ([chapter 19](../19_guided_mode/README.md#the-launch-of-the-two-cooling-beams)). For every length about <!--v:iris_above-->1.7<!--/v--> percent of the trapped atoms are above the axial ground level after the cooling, and with Gaussian beams <!--v:gauss_above_low-->2.4<!--/v--> to <!--v:gauss_above_high-->3.5<!--/v--> percent. The clouds hold eight modes of the core. With 24 modes the estimate rises by <!--v:more_low-->5<!--/v--> to <!--v:more_high-->11<!--/v--> percent ([validation](VALIDATION.md#b-the-number-of-modes)).

An iris that is too large raises ⟨n⟩ more than one that is too small (Fig. 47.2b). At 3 percent below the best radius the estimate gives at most <!--v:size3_small-->0.022<!--/v-->, and at 3 percent above it <!--v:size3_large-->0.029<!--/v-->. The large iris fills LP₀₂, which then holds <!--v:large_02-->0.21<!--/v--> percent of the guided light. With LP₀₂ taken out of the cooling beams the estimate there is at most <!--v:without_large-->0.014<!--/v-->. Behind the small iris this mode holds less than 0.01 percent.

## Transverse offset of a beam

![The light in the mode LP11 and the power lost from LP01 against the displacement of the focus, the tilt of the beam and the displacement of the iris](images/fig3_beside.png)

*__Fig. 47.3. Errors of the alignment.__ The share of the guided light in LP₁₁, and the power lost from LP₀₁ and from all modes. (a) A focus beside the axis. (b) A beam that enters at an angle. (c) An iris beside the middle of the beam.*

A focus beside the axis excites the mode LP₁₁, whose field changes its sign across the core. A focus 1 µm from the axis puts <!--v:focus1_11-->0.31<!--/v--> percent of the guided light there, <!--v:over_02-->9<!--/v--> times as much as the iris leaves in LP₀₂ (Fig. 47.3a). A tilt of <!--v:tilt_same-->0.8<!--/v--> mrad or an iris <!--v:offset_same-->0.17<!--/v--> mm beside the middle of the beam does the same.

The power depends little on these errors. At 1 µm LP₀₁ loses <!--v:focus1_lost-->0.4<!--/v--> percent of its power. Most of it travels on in LP₁₁. The transmitted power falls by 1 percent at <!--v:all_um-->5.6<!--/v--> µm when the fiber carries every mode, and at <!--v:blind_um-->1.6<!--/v--> µm when it carries LP₀₁ alone. An alignment for the largest transmission can therefore end several micrometers from the axis.

## Cooling in light of higher modes

![The center of the forward beam and of the returned beam along the fiber near the atoms, and the mean axial occupation against the displacement of the focus](images/fig4_cooling.png)

*__Fig. 47.4. A focus beside the axis.__ (a) The center of the cooling light along the fiber for a focus 1 µm from the axis, with the returned light behind a cat's eye and behind a flat mirror. The ripples come from the modes above LP₁₁. (b) ⟨n⟩ against the displacement of the focus of the cooling light. The lines are means of the estimate over five lengths of the fiber, the bands their span, and the circles quantum trajectories. The lattice stays on the axis.*

LP₀₁ and LP₁₁ together make a spot that swings about the axis along the fiber. A focus at the distance d swings by about ±d, with a period of <!--v:beat_11-->7.7<!--/v--> mm (Fig. 47.4a). The forward and the returned beam swing with different phases, so that the two spots at an atom have different centers.

The displacement of the light from the lattice has no effect by itself. When both cooling beams have the same displaced profile, the estimate for 2 µm is at most <!--v:equal_high-->0.016<!--/v--> for every length, as for beams on the axis. Quantum trajectories in the fiber of <!--v:alike_mm-->1506.8<!--/v--> mm reach <!--v:alike_cloud-->0.0186 ± 0.0008<!--/v--> in such light and <!--v:alike_own-->0.039<!--/v--> with the two centers. With equal profiles the light shifts of the control and of the returned repumper still have the same profile. With their own centers they differ from one side of the core to the other, and the resonance leaves the red sideband.

At 1 µm the clouds reach between <!--v:one_low-->0.019<!--/v--> and <!--v:one_high-->0.024<!--/v--> for the five lengths, and at 2 µm between <!--v:two_low-->0.024<!--/v--> and <!--v:two_high-->0.039<!--/v--> (Fig. 47.4b). At 3 µm the estimate rises to as much as <!--v:est3_same_high-->0.069<!--/v-->. The phases of the modes determine the place of a fiber in this span. A flat mirror in the place of the cat's eye turns the returned image and gives nearly the same span, with other lengths at its ends.

The depth of the cloud in the fiber could make the two centers agree. Behind a cat's eye they coincide at multiples of <!--v:half_11-->3.9<!--/v--> mm. With the cloud at <!--v:deeper_mm-->7.7<!--/v--> mm the mean of the estimate for 2 µm is lower than at 6 mm by only <!--v:deeper_gain-->10<!--/v--> percent, since the atoms spread over a third of a beat length.

## Alignment of the launch

![The light at the end of the fiber for four phases between LP11 and LP01, and the centers of the near and of the far field against this phase](images/fig5_images.png)

*__Fig. 47.5. Two images of the light behind the fiber.__ (a) The light at the end of the fiber with <!--v:shown-->1<!--/v--> percent in LP₁₁, for four phases between LP₁₁ and LP₀₁. The line marks the axis of the core. (b) The centers of the image of the fiber end (near) and of the collimated beam behind it (far) against this phase.*

An error of the launch acts alike on both sides of the axis, so that two scans find it. The focus first moves across the whole core. The transmitted power falls to half at <!--v:half_um-->25<!--/v--> µm on either side. For powers read within 1 percent the middle of the two positions lies within <!--v:half_error-->0.2<!--/v--> µm of the axis.

A tilt leaves this power nearly unchanged and widens the far field, the collimated beam behind the other end. At <!--v:width_tilt-->15<!--/v--> mrad its rms angle rises from <!--v:width_0-->12<!--/v--> to <!--v:width_1-->19<!--/v--> mrad ([Appendix C](APPENDIX.md#c-the-center-and-the-width-of-the-light)). The middle between two tilts of the same width lies within <!--v:width_error-->0.3<!--/v--> mrad of the axis of the fiber when the width is measured within 1 percent.

In both directions together the two scans leave at most <!--v:left_11-->0.1<!--/v--> percent of the light in LP₁₁. Two images behind the fiber then show every later drift. LP₁₁ moves the center of the light there. The phase between the two modes determines whether the image of the fiber end moves or the collimated beam (Fig. 47.5). Both together give the share in LP₁₁ for every phase:

```math
s \simeq \frac{x^2}{4X^2} + \frac{\vartheta^2}{4\Theta^2}, \qquad (47.2)
```

with x and ϑ the distances of the centers of the near and of the far field from their places after the scans. Here X = <!--v:X-->8.6<!--/v--> µm and Θ = <!--v:Theta-->7.0<!--/v--> mrad. Light with <!--v:focus1_11-->0.31<!--/v--> percent in LP₁₁ moves the near field by up to <!--v:near1-->1.0<!--/v--> µm or the far field by up to <!--v:far1-->0.8<!--/v--> mrad.

The launch of each cooling beam is then set in this order.

1. The iris is centered on the beam in front of the lens within 0.1 mm, by the image of the light behind it.
2. The radius of the beam is measured there. With the mode of the fiber it fixes the best radius of the iris.
3. The two mirrors between the iris and the lens set the focus and the tilt by the two scans, in both directions.
4. The centers of the near and of the far field are noted. A later change of them shows a drift of the launch.
5. The returned light is set in the same way, with the power and the far field at the other end of the fiber.

## Statistics over the likely conditions

![The distribution of the mean axial occupation over 32 sets of conditions with light in the second mode, behind irises and with the first mode alone, and its rise against the light outside the first mode](images/fig6_sets.png)

*__Fig. 47.6. Irises in the 32 assumed sets of conditions.__ (a) The share of the sets of [chapter 24](../24_tolerances/README.md#unmeasured-properties-of-the-apparatus) whose ⟨n⟩ lies below a value, for the clock pair with the light searched for each set. The dashed line is the average over all launches. (b) ⟨n⟩ over that of the same set with all the light in LP₀₁, against the light outside this mode.*

The sets of chapter 24 hold impure light, less returned light, atoms that share a site and up to 3 percent of the light in LP₀₂. Here an iris in front of every launch lens takes the place of the light in LP₀₂. The irises have the best size for a mode of 19 µm. The mode of each set has its own radius between 18.2 and 19.8 µm, and each set its own length of the fiber.

Behind the irises the median of ⟨n⟩ is <!--v:sets_iris-->0.051<!--/v--> ± <!--v:sets_iris_err-->0.004<!--/v-->, compared with <!--v:sets_before-->0.062<!--/v--> ± <!--v:sets_before_err-->0.006<!--/v--> with the light in LP₀₂ (Fig. 47.6a). In 68 percent of the sets ⟨n⟩ lies between <!--v:sets_iris_from-->0.038<!--/v--> and <!--v:sets_iris_to-->0.067<!--/v-->, and <!--v:sets_lower-->27<!--/v--> of the <!--v:sets_count-->32<!--/v--> sets have a lower ⟨n⟩ than before. The irises leave <!--v:sets_out_low-->0.14<!--/v--> to <!--v:sets_out_high-->0.41<!--/v--> percent of the guided light outside LP₀₁. This raises ⟨n⟩ by <!--v:sets_over-->11<!--/v--> percent in the median over that of LP₀₁ alone, whose median is <!--v:sets_alone-->0.048<!--/v--> ± <!--v:sets_alone_err-->0.003<!--/v-->. The other conditions make the rest.

In these values of chapter 24 both cooling beams have the same profile, as in the best launch. Averaged over all launches its median is <!--v:sets_all-->0.11<!--/v-->, and the irises lower it by a factor of <!--v:sets_all_gain-->2.1<!--/v-->.

## Omitted effects

The modes are those of a round wall at which the field vanishes. A fiber whose first mode differs from J₀ keeps the light that this difference excites, and two radii of the iris show it. The modes keep their power along the fiber in the model. In a real core a mode loses power about as the square of its zero u ([Appendix D](APPENDIX.md#d-the-loss-of-the-higher-modes)), so that the highest ones reach the atoms weakened. Bends of the fiber mix the modes and are left out. A lattice beam beside the axis would also move the trap, which stays centered here.

The lenses and the AOM of the returned light have to pass 2.5 times the 1/e² radius of the beam. They then put less than 0.01 percent of it into LP₀₂, and <!--v:narrow_02-->0.18<!--/v--> percent at 1.5 times this radius. The [validation](VALIDATION.md) gives the tests.

## References

1. E. A. J. Marcatili and R. A. Schmeltzer, Bell Syst. Tech. J. **43**, 1783 (1964).
