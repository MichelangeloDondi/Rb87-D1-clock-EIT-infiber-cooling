# 7. F′ = 1 interference: magnetic field

<!-- begin nav -->
[← 6. Second dark resonance](../../06_second_dark_state/README.md) · [7. F′ = 1 interference](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [8. Frozen three-dimensional cloud →](../../08_cloud/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Magnetic-field robustness](#magnetic-field-robustness)
<!-- end contents -->

## Magnetic-field robustness

<!-- begin field_text -->
![Cooling against the magnetic field](../images/fig7_field.png)

*__Fig. 7.7. Cooling against the magnetic field.__ ⟨n⟩ after 10 ms from the default initial temperature at the settings of the optimum. (a) Along the fiber axis, over ±4 G in steps of 0.25 G (dots), with the scans around the optimum merged. The dotted line marks the clock field of chapter 5, +3.229 G, where the clock transition is stationary in the field (it is not at the opposite sign), and the star the optimum. (b) Along the axis within ±30 mG of the optimum, in steps of 1 mG. (c) Against a transverse field at the axial field of the optimum. The dotted line is ⟨n⟩ without it. (d) Averaged over a quasi-static Gaussian field noise, along the axis (filled) or isotropic with the same rms in each Cartesian component (open), against the rms. The dotted line is ⟨n⟩ without noise.*

Along the axis, the field moves the two-photon resonance of the second Λ system against that of the clock pair by 1.40 MHz/G, while the narrow peak of the excitation spectrum is γ/2π = 38.5 kHz wide at half maximum, so that the cooling changes on a field scale of about 27 mG. The scans around the optimum resolve it in steps of 1 mG within ±30 mG and of 10 mG within ±250 mG. At the settings of the optimum, ⟨n⟩ after 10 ms for 1 G ≤ |B| ≤ 4 G is 18 to 32 times its value at the optimum field (Fig. 7.7a). Around the optimum, B = +0.059 G, it reaches 1.1 times its value at −10 mG and +10 mG, and reaches 2 times its value at −40 mG and +27 mG (b). A transverse field B_t tilts the quantization axis by arctan(B_t/|B|), so that each beam, σ along the fiber, acquires a π component and a component of the opposite σ along the field, which open transitions out of the dark state. In panel (c), a transverse field of 10 mG raises ⟨n⟩ after 10 ms by 4.4 percent, and one of 50 mG by a factor of 7.0.

Field noise slower than the 10 ms of cooling is quasi-static for each atom, and the averages of panel (d) treat all noise in this way. Drifts over seconds to hours, from the temperature and the currents of the laboratory, are of this kind, and a calibration of the field on the atoms, for instance by maximizing the cooling itself, removes them between runs. Noise at the line frequency, 50 or 60 Hz, changes the field within one cooling, so that for it the quasi-static average is an approximation. For scale, an unshielded laboratory typically shows field noise of order 1 to 10 mG at the line frequency, and a magnetic shield with active stabilization brings it to the order of 0.1 mG or below. The rms values of the averages, 0.1, 0.3, 1, 3, 10, 30 mG, span this range. The table gives ⟨n⟩ after 10 ms averaged over the noise, with its ratio to the value at the exact field.

| rms of the noise (mG) | axial | ratio | isotropic | ratio |
|---|---|---|---|---|
| 0.1 | 5.2 × 10⁻³ | 1.00 | 5.2 × 10⁻³ | 1.00 |
| 0.3 | 5.2 × 10⁻³ | 1.00 | 5.2 × 10⁻³ | 1.00 |
| 1 | 5.2 × 10⁻³ | 1.00 | 5.2 × 10⁻³ | 1.00 |
| 3 | 5.2 × 10⁻³ | 1.01 | 5.3 × 10⁻³ | 1.02 |
| 10 | 5.7 × 10⁻³ | 1.11 | 6.4 × 10⁻³ | 1.23 |
| 30 | 1.2 × 10⁻² | 2.26 | 3.6 × 10⁻² | 6.89 |

These scans and averages re-tune the four tones at each field, so that the control and the probe keep their detunings from the shifted clock transitions and the two-photon detuning δ_eff between the light-shifted clock states, as an experiment recalibrated at each field would. Noise faster than any recalibration leaves the tones at their laboratory frequencies instead. With the tones held at their frequencies, powers and polarizations at the optimum (dash-dotted in b to d), ⟨n⟩ after 10 ms differs from its re-tuned value by at most 0.5 percent within ±30 mG and 347 percent against a transverse field of up to 200 mG, and the averages over a noise of up to 10 mG rms by at most 0.9 percent, so that the table holds for both protocols up to there. At larger rms, where ⟨n⟩ has grown several times, they differ by up to 1.2 percent. With the tones held and the field reversed, B = −0.059 G, ⟨n⟩ after 10 ms is 2.92 × 10⁻², 5.6 times its value at the optimum: the two-photon resonance of the second Λ system then lies on the other side of that of the clock pair ([Design choices](../../DESIGN.md#sign-of-the-field)).
<!-- end field_text -->

<!--v:doubling_text-->With the tones held at their frequencies at the optimum, ⟨n⟩ after 10 ms doubles under a quasi-static field noise of 13.6 mG rms in each Cartesian component or 24.9 mG rms along the axis, against 13.4 and 25.2 mG in [chapter 6](../../06_second_dark_state/README.md): the paths through F′ = 1 change the tolerance to field noise by less than 2 percent.<!--/v-->
