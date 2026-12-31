# Optics of the cooling light on the fiber axis

[← README](../README.md) · [Design choices](DESIGN.md) · [Four-tone generation](MODULATORS.md) · [Index](INDEX.md)

One laser, one fiber electro-optic modulator (EOM) and a back-reflection through an acousto-optic modulator (AOM) give the four tones of the cooling on the D1 line. This page gives the origin of the residual occupation with these optics and its reduction by other optics. It uses the model of [chapter 7](../chapters/07_f1_interference/README.md) for one atom on the fiber axis, where ⟨n⟩ after 10 ms is <!--v:op_n7-->5.2 × 10⁻³<!--/v-->. [Chapter 12](../chapters/12_pump_laser/README.md) and [chapter 13](../chapters/13_second_drive/README.md) carry the pump of this page to the moving cloud.

## Residual heating by ground sublevel

![Mean occupation against time at the four optima and the stationary mean occupation split by ground sublevel](../images/optics_time.png)

*__Fig. 1. Cooling at the optimum of four configurations of the light.__ (a) ⟨n⟩ against time from 200/30 µK for one EOM, with the pump (solid) and without it (dashed). The dotted lines give the stationary values. (b) The same for split beams. (c) The stationary ⟨n⟩ of each optimum split by ground sublevel, as the population of a sublevel times the ⟨n⟩ of its atoms. The vertical bar marks the EIT limit (Γ/4Δ)² at the detuning of each optimum.*

Without a pump most of the residual occupation is outside the clock pair (Fig. 1c). At the optimum with one EOM <!--v:op_pop1m1-->86<!--/v--> percent of the atoms are in |1,−1⟩, with ⟨n⟩ = <!--v:op_n1m1-->1.4 × 10⁻³<!--/v-->. In the limit Δ ≫ Γ the EIT cooling of a three-level atom reaches ⟨n⟩ ≈ (Γ/4Δ)² [1], here <!--v:op_eit-->9.8 × 10⁻⁴<!--/v-->. The ⟨n⟩ of the atoms in |1,−1⟩ is thus <!--v:op_above-->1.41<!--/v--> times the limit. The other sublevels hold <!--v:op_minor_pop-->14<!--/v--> percent of the atoms and carry <!--v:op_minor_share-->74<!--/v--> percent of ⟨n⟩. Those in <!--v:op_hot-->|1,+1⟩<!--/v--> have the highest mean level. They are <!--v:op_hot_pop-->1.1<!--/v--> percent of the atoms and carry <!--v:op_hot_share-->42<!--/v--> percent of ⟨n⟩.

## Dark-state pump on F = 1 → F′ = 1

![The level scheme of the optics with one EOM and the dark-state pump at its optimum, with the populations after 10 ms](../images/optics_scheme.png)

*__Fig. 2. The D1 manifold with the dark-state pump at the optimum with one EOM.__ (a) The pump (sky blue) is the forward +1 sideband of a second drive of the EOM. It drives |1,0⟩ → |1′,−1⟩ and |1,+1⟩ → |1′,0⟩ on resonance, which the stars mark. Its only coupling from |1,−1⟩ leads to |2′,−2⟩. The open circles mark the two-photon resonances of the probe and the control. The gray figures above the sublevels are their populations after 10 ms. (b to e) Each hyperfine level enlarged, drawn as in [Fig. 1.1](../chapters/01_three_level/README.md#level-scheme). The table gives the Rabi frequency and the detuning of every drawn coupling.*

A σ⁻ tone on F = 1 → F′ = 1 excites |1,0⟩ and |1,+1⟩ and leaves |1,−1⟩ dark, since F′ = 1 has no sublevel m′ = −2 [2]. The only σ⁻ transition of |1,−1⟩ leads to |2′,−2⟩, <!--v:op_hfs_e-->816.66<!--/v--> MHz higher [3]. Such a pump empties the other two sublevels of F = 1 into the F = 1 state of the clock pair. The forward beam carries σ⁻ light, so that the pump can travel with the control. A Rabi frequency of <!--v:op_pump_rabi-->0.087<!--/v--> MHz suffices.

<img src="../images/optics_rates.png" alt="The rate at which each tone excites the three sublevels of F = 1" width="430">

*__Fig. 3. The excitation of the three sublevels of F = 1 by each tone,__ at the optimum of Fig. 2, through the couplings outside the two coherent Λ systems. Each rate is ΓΩ²/(Γ² + 2Ω² + 4D²), summed over the excited sublevels that the tone reaches, with the Rabi frequency Ω and the detuning D of each coupling.*

The pump excites |1,0⟩ and |1,+1⟩ at <!--v:op_pump_10-->8200<!--/v--> s⁻¹ each and |1,−1⟩ at <!--v:op_pump_1m1-->0.61<!--/v--> s⁻¹. This is <!--v:op_pump_share-->1.0<!--/v--> percent of the rate at which all the tones excite |1,−1⟩. The control alone excites it at <!--v:op_ctrl_1m1-->36<!--/v--> s⁻¹, through its couplings far from resonance (Fig. 3).

With the pump <!--v:op_pp_pop1m1-->99.1<!--/v--> percent of the atoms end in |1,−1⟩, at ⟨n⟩ = <!--v:op_pp_n1m1-->1.0 × 10⁻³<!--/v-->. The search then detunes the control further, to Δ/2π = <!--v:op_pp_delta-->66.8<!--/v--> MHz, where the limit is <!--v:op_pp_eit-->4.6 × 10⁻⁴<!--/v-->. The other sublevels still carry <!--v:op_pp_minor_share-->41<!--/v--> percent of ⟨n⟩.

## Four configurations of the light

The first configuration is that of the study, one EOM and the light returned through the AOM ([optical path](MODULATORS.md#the-path-of-the-cooling-light)). The second adds the pump as a second drive of the same EOM at the frequency f₂. It needs a second synthesizer and a combiner. The third splits the laser in two arms before the fiber. An AOM shifts the control arm by +<!--v:op_shift-->80<!--/v--> MHz. The probe is the first order of an EOM in the other arm, which enters the fiber at its far end. A second laser gives the F = 2 repumper. The fourth adds the pump to the forward beam of the third.

The pump follows |1,0⟩ → |1′,−1⟩, which fixes the second drive near

```math
f_2 \approx \frac{\omega_\mathrm{hfs} - \omega'_\mathrm{hfs} - \Delta}{2\pi}, \qquad (1)
```

with the hyperfine splittings ω_hfs/2π = <!--v:op_hfs_g-->6834.68<!--/v--> MHz of 5S₁/₂ and ω′_hfs/2π = <!--v:op_hfs_e-->816.66<!--/v--> MHz of 5P₁/₂ [3]. The Zeeman shifts move it by <!--v:op_f2_zeeman-->+55<!--/v--> kHz and the light shifts of the lattice by <!--v:op_f2_trap-->−0.7<!--/v--> kHz, to f₂ = <!--v:op_f2_fine-->5951.24<!--/v--> MHz. The index of this drive is <!--v:op_beta2-->0.0313<!--/v-->, and the control loses <!--v:op_depletion-->0.05<!--/v--> percent of its power to it.

Every configuration is searched over the seven settings of chapter 7, and those with the pump also over its strength. The EOM of the split beams runs at the index <!--v:op_b0-->2.405<!--/v-->, the first zero of J₀, where its carrier vanishes. The model keeps every line of the EOM above <!--v:op_floor-->1 × 10⁻³<!--/v--> of the amplitude of the laser, <!--v:op_lines-->22<!--/v--> tones with the pump and one EOM. It treats every pair of tones incoherently, apart from the probe and the control in the two Λ systems. A setting is refused when the Raman coupling of another pair within <!--v:op_secular-->5<!--/v--> MHz of a two-photon resonance exceeds <!--v:op_raman_max-->1<!--/v--> percent of that of the clock pair.

<details>
<summary><b>The settings of the four optima (Table 1)</b></summary>

<!-- begin optics_settings -->
| Setting | One EOM | One EOM with the pump | Split beams | Split beams with the pump |
|---|---|---|---|---|
| Detuning Δ/2π of the control (MHz) | 46.0 | 66.8 | 48.4 | 76.7 |
| Rabi frequency Ω_c/2π of the control (MHz) | 7.61 | 9.57 | 7.78 | 10.13 |
| Rabi frequency Ω_p/2π of the probe (MHz) | 0.524 | 0.443 | 0.574 | 0.499 |
| F = 2 repumper: frequency f_A from the control (MHz) | −974.984 | −995.296 | −928.109 | −932.796 |
| F = 2 repumper: power R against the control | 0.500 | 0.500 | 0.156 | 0.054 |
| Axial field B (mG) | 59 | 59 | 59 | 59 |
| Frequency of the EOM (MHz) | 7809.695 | 7830.046 | 6914.712 | 6914.751 |
| Two-photon detuning δ_eff/2π between the light-shifted clock states (kHz) | +29.8 | +68.8 | +27.8 | +62.8 |
| Modulation index of the EOM | 0.333 | 0.225 | 2.405 | 2.405 |
| Second drive of the EOM f₂ (MHz) and its index β₂ | — | 5951.242 and 0.0313 | — | — |
| Rabi frequency of the pump on \|1,0⟩ → \|1′,−1⟩ (MHz) | — | 0.087 | — | 0.090 |
<!-- end optics_settings -->

*Table 1. The settings of the optimum of each configuration, for one atom on the axis from 200/30 µK.*

</details>

## Cooling at each optimum

The pump lowers ⟨n⟩ after 10 ms by a factor of <!--v:op_gain_present-->3.0<!--/v--> with one EOM and of <!--v:op_gain_split-->3.5<!--/v--> with split beams (Fig. 1a, b). Without the pump ⟨n⟩ of the split beams is only <!--v:op_split_gain-->6.5<!--/v--> percent lower than that of one EOM. The pump therefore has a much larger effect than the separation of the beams.

The other settings rely on the pump. Switched off at its optimum, it leaves ⟨n⟩ = <!--v:op_zero_present-->9.0 × 10⁻³<!--/v--> with one EOM, above the optimum without the pump. A search started again from each optimum ends where it began in <!--v:op_restart_same-->3<!--/v--> of the 4 configurations. In the fourth it moves f_A by 3 MHz and lowers ⟨n⟩ by <!--v:op_restart_gain-->0.02<!--/v--> percent.

## Tolerances

![The change of the mean occupation with the radio-frequency power, the power of the pump and its frequency](../images/optics_tolerances.png)

*__Fig. 4. Tolerances of the four optima.__ The change of ⟨n⟩ after 10 ms when one setting changes and the others are held: (a) the radio-frequency power of the EOM, (b) the power of the pump and (c) its frequency.*

With one EOM ⟨n⟩ depends little on the settings (Fig. 4). An error of 10 percent of the radio-frequency power raises ⟨n⟩ by at most <!--v:op_rf_pp-->0.8<!--/v--> percent with the pump. The power of the pump within ±30 percent changes it by at most <!--v:op_tol_pump_power-->0.9<!--/v--> percent and its frequency within ±1 MHz by <!--v:op_tol_pump_freq-->0.3<!--/v--> percent. With the split beams and the pump ⟨n⟩ rises by <!--v:op_rf_spp-->29.4<!--/v--> percent at the same error of the radio-frequency power, since the carrier of their EOM then returns. Keeping more lines of the EOM changes ⟨n⟩ by <!--v:op_tol_orders-->less than 0.05<!--/v--> percent.

## Axial field

![The mean occupation after 10 ms against the axial field at the four optima](../images/optics_field.png)

*__Fig. 5. Cooling against the axial field.__ ⟨n⟩ after 10 ms from 200/30 µK for (a) one EOM and (b) split beams, with the pump (solid) and without it (dashed). Filled circles: the frequencies and powers of the tones held at the optimum, with the pump following its transition. Open squares: the tones placed anew at each field. The solid gray line marks the field of the optima and the dotted one the clock field of <!--v:op_clock-->3.23<!--/v--> G, where the frequency of the clock pair is insensitive to the field to first order [4].*

Without the pump and <!--v:op_field_text-->with the tones held, ⟨n⟩ after 10 ms rises above 0.1 G to 24 to 42 times its value at the optimum. Near the field of the optima the second Λ system cools the atoms that decay into |1,0⟩ ([chapter 6](../chapters/06_second_dark_state/README.md)). Its two-photon resonance moves with the field, so that this cooling holds only near the field of the optima. The pump returns the atoms of |1,0⟩ and |1,+1⟩ to |1,−1⟩ at every field, since it follows its transition. With the pump following its transition and the other tones held, ⟨n⟩ stays within 3.2 times its value at the optimum from 1 mG to the clock field. Placing the tones anew changes ⟨n⟩ by at most 3.2 percent up to 0.5 G. At the clock field it lowers ⟨n⟩ with the pump to 3.9 × 10⁻³ with one EOM and 3.4 × 10⁻³ with split beams. Both lie below the value of 5.2 × 10⁻³ at the optimum of chapter 7. Without the pump the tones placed anew show a second minimum where μ_B B/h reaches the detuning, near 33 G with one EOM and 35 G with split beams. The optimum of chapter 7 at high field arises there too. On the fields of the scan ⟨n⟩ is there 1.96 and 2.5 times the optimum near zero field. With the pump it stays within 2.7 and 9.1 times its optimum up to 40 G. Above 50 G ⟨n⟩ rises steeply.<!--/v-->

## Polarization purity at 10 dB

<img src="../images/optics_purity.png" alt="The mean occupation after 10 ms with pure polarizations and with an extinction ratio of 10 dB" width="430">

*__Fig. 6. The effect of impure polarizations.__ ⟨n⟩ after 10 ms at each optimum with pure tones and with the opposite circular polarization <!--v:op_ext_db-->10<!--/v--> dB below each tone in power, added as further incoherent tones.*

Impure polarizations raise ⟨n⟩ by a factor of <!--v:op_ext_present-->3.0<!--/v--> without the pump and of <!--v:op_ext_present_pump-->18<!--/v--> with it (Fig. 6). The σ⁺ part of the pump excites |1,−1⟩ through |1′,0⟩ on resonance, at <!--v:op_ext_pump_rate-->820<!--/v--> s⁻¹. The pump therefore needs a purer polarization than the other tones. Impure polarizations also raised the cooling limit of a trapped ion by about a factor of 3, through scattering from a fourth level [5]. The factors are estimates, since they omit the coherent coupling of the two polarizations of each tone. [Chapter 14](../chapters/14_polarization/README.md) computes both in the moving cloud, with the coherence of the two.

## Extension to the cloud

The moving clouds from [chapter 13](../chapters/13_second_drive/README.md) on keep the further lines of the EOM as tones. [Chapter 32](../chapters/32_free_tones/README.md) separates the probe and the control before the fiber and compares other ways to do so.

## Reproduction

The configurations are defined in [`core/optics.py`](../core/optics.py) and tested by [`core/test_optics.py`](../core/test_optics.py). The searches, the evaluations and the figures come from [`tools/optics.py`](../tools/optics.py). Each search took <!--v:op_search_lo-->1<!--/v--> to <!--v:op_search_hi-->9<!--/v--> hours on <!--v:op_search_workers-->2<!--/v--> processes. A stopped run resumes from the results on disk.

```bash
.venv/bin/python tools/optics.py --self-test
.venv/bin/python tools/optics.py --search present_pump
.venv/bin/python tools/optics.py --restart present_pump
.venv/bin/python tools/optics.py --evaluate
.venv/bin/python tools/optics.py --collect
```

The restart of one EOM with the pump moves f_A, so that it prints FAIL and exits with status 1. The last command writes `images/optics.json` and draws the figures.

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. W. Happer, Rev. Mod. Phys. **44**, 169 (1972).
3. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
4. P. Treutlein, P. Hommelhoff, T. Steinmetz, T. W. Hänsch, and J. Reichel, Phys. Rev. Lett. **92**, 203005 (2004).
5. F. Schmidt-Kaler, J. Eschner, G. Morigi, C. F. Roos, D. Leibfried, A. Mundt, and R. Blatt, Appl. Phys. B **73**, 807 (2001).
