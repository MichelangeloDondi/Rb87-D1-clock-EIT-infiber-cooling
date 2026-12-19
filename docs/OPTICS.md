# Optics of the cooling light on the fiber axis

[← README](../README.md) · [Design choices](../DESIGN.md) · [Four-tone generation](MODULATORS.md) · [Index](../INDEX.md)

One laser, one fiber electro-optic modulator (EOM) and a back-reflection through an acousto-optic modulator (AOM) give the four tones of the cooling ([Design choices](../DESIGN.md#back-reflection-and-the-acousto-optic-frequency-shift)). This page locates the residual heating of these optics and computes how far other optics lower it. It searches four configurations of the light in the model of [chapter 7](../07_f1_interference/README.md), for one atom on the fiber axis. Each search starts from the optimum of chapter 7, where ⟨n⟩ after 10 ms is <!--v:op_n7-->5.2 × 10⁻³<!--/v-->. Two configurations add a dark-state pump. Each of them is compared with the same optics without the pump, searched from the same start. All results hold on the axis. [The last section](#open-questions-for-the-cloud) states what the cloud must answer.

## Residual heating by ground sublevel

At the optimum of the present optics the stationary state holds <!--v:op_pop1m1-->86<!--/v--> percent of the atoms in |1,−1⟩. Their mean occupation is ⟨n⟩ = <!--v:op_n1m1-->1.4 × 10⁻³<!--/v-->. In the limit Δ ≫ Γ the EIT cooling of a three-level atom reaches ⟨n⟩ ≈ (Γ/4Δ)² [1]. Here Γ/2π = <!--v:gamma_d1-->5.75<!--/v--> MHz is the natural width of the D1 line. The detuning Δ/2π of the control from |2,+1⟩ → |2′,0⟩ is <!--v:op_delta-->46.0<!--/v--> MHz at this optimum. It is <!--v:heat_delta-->45.4<!--/v--> MHz at the optimum of chapter 7, whose model omits the further lines of the EOM. The limit is then <!--v:op_eit-->9.8 × 10⁻⁴<!--/v-->, and the atoms in |1,−1⟩ sit <!--v:op_above-->1.41<!--/v--> times above it. The other sublevels hold <!--v:op_minor_pop-->14<!--/v--> percent of the atoms and carry <!--v:op_minor_share-->74<!--/v--> percent of ⟨n⟩.

The table gives the population of each ground sublevel, the ⟨n⟩ of its atoms and its share of the stationary ⟨n⟩. It compares the optima of the present optics without the pump and with it.

<!-- begin optics_heat -->
| Ground sublevel | Population (%) | ⟨n⟩ of its atoms | Share of ⟨n⟩ (%) | Population with the pump (%) | ⟨n⟩ with the pump | Share with the pump (%) |
|---|---|---|---|---|---|---|
| \|1,−1⟩ | 86 | 1.4 × 10⁻³ | 26 | 99 | 1.0 × 10⁻³ | 59 |
| \|1,0⟩ | 12 | 6.8 × 10⁻³ | 18 | 0.36 | 6.2 × 10⁻² | 13 |
| \|1,+1⟩ | 1.1 | 1.8 × 10⁻¹ | 42 | 0.09 | 1.8 × 10⁻¹ | 9.0 |
| \|2,−2⟩ | 0.22 | 1.5 × 10⁻¹ | 7.2 | 0.18 | 1.0 × 10⁻¹ | 10 |
| \|2,+1⟩ | 0.41 | 2.5 × 10⁻² | 2.2 | 0.24 | 2.2 × 10⁻² | 3.2 |
| \|2,+2⟩ | 0.14 | 5.1 × 10⁻² | 1.6 | 0.01 | 1.1 × 10⁻¹ | 0.48 |
| the other 2 | 0.06 | | 2.3 | 0.07 | | 4.6 |
| all | 100 | 4.5 × 10⁻³ | 100 | 100 | 1.7 × 10⁻³ | 100 |
<!-- end optics_heat -->

Without the pump the hottest atoms are those in <!--v:op_hot-->|1,+1⟩<!--/v-->. They are <!--v:op_hot_pop-->1.1<!--/v--> percent of the atoms and carry <!--v:op_hot_share-->42<!--/v--> percent of ⟨n⟩. With the pump <!--v:op_pp_pop1m1-->99.1<!--/v--> percent of the atoms end in |1,−1⟩, at ⟨n⟩ = <!--v:op_pp_n1m1-->1.0 × 10⁻³<!--/v-->. The control is then detuned by Δ/2π = <!--v:op_pp_delta-->66.8<!--/v--> MHz, where the limit is <!--v:op_pp_eit-->4.6 × 10⁻⁴<!--/v-->. The atoms in |1,−1⟩ sit <!--v:op_pp_above-->2.2<!--/v--> times above it. The other sublevels still carry <!--v:op_pp_minor_share-->41<!--/v--> percent of ⟨n⟩.

## Dark-state pump on F = 1 → F′ = 1

A σ⁻ tone on F = 1 → F′ = 1 excites |1,0⟩ and |1,+1⟩. It leaves |1,−1⟩ dark, since F′ = 1 has no sublevel m′ = −2 [2]. The only σ⁻ transition of |1,−1⟩ leads to |2′,−2⟩, which lies <!--v:op_hfs_e-->816.66<!--/v--> MHz higher [3]. Such a pump empties the other two sublevels of F = 1 into |1,−1⟩, the F = 1 state of the clock pair. The forward beam carries σ⁻ light, so that the pump can travel with the control. It is tuned to |1,0⟩ → |1′,−1⟩ with the Zeeman and light shifts of the optimum. At the optimum of the present optics its Rabi frequency on this transition is Ω/2π = <!--v:op_pump_rabi-->0.087<!--/v--> MHz.

The table gives the rate at which each tone excites the sublevels of F = 1 at the optimum of the present optics with the pump. Each rate is ΓΩ²/(Γ² + 2Ω² + 4D²), summed over the excited sublevels that the tone reaches. Here Ω is the Rabi frequency of a coupling and D its detuning. The couplings of the probe and the control within the two Λ systems are left out, since the model keeps them coherent.

<!-- begin optics_rates -->
| Tone | \|1,−1⟩ (s⁻¹) | \|1,0⟩ (s⁻¹) | \|1,+1⟩ (s⁻¹) |
|---|---|---|---|
| dark-state pump | 0.61 | 8200 | 8200 |
| control | 36 | 26 | 14 |
| probe | < 0.01 | < 0.01 | 2400 |
| F = 1 repumper | 19 | 10 | 4.2 |
| F = 2 repumper | 5.1 | 9.7 | 14 |
| dark-state pump, returned | 0.045 | 0.065 | 0.062 |
| the other 17 lines of the EOM | 0.12 | 0.10 | 0.082 |
<!-- end optics_rates -->

The pump excites |1,0⟩ at <!--v:op_pump_10-->8200<!--/v--> s⁻¹ and |1,+1⟩ at <!--v:op_pump_1p1-->8200<!--/v--> s⁻¹. It excites |1,−1⟩ at <!--v:op_pump_1m1-->0.61<!--/v--> s⁻¹, through F′ = 2 alone. The control excites the same sublevel at <!--v:op_ctrl_1m1-->36<!--/v--> s⁻¹ through its couplings far from resonance. The pump thus gives <!--v:op_pump_share-->1.0<!--/v--> percent of the rate at which the tones excite |1,−1⟩. Fig. 18 shows the tones of this optimum on the level scheme.

![The level scheme of the present optics with the dark-state pump at its optimum, with the populations after 10 ms](../images/optics_scheme.png)

*__Fig. 18. The D1 manifold with the dark-state pump at the optimum of the present optics.__ (a) The tones of the optimum, with the settings of the EOM and the AOM above the scheme in whole MHz. The table of the four optima gives them to 1 kHz. The pump (sky blue) is the forward +1 sideband of the second drive of the EOM. It drives |1,0⟩ → |1′,−1⟩ and |1,+1⟩ → |1′,0⟩, each within its natural width of resonance, which the stars mark. Its only coupling from |1,−1⟩ leads to |2′,−2⟩. The open circles mark the two-photon resonances of the probe and the control. The gray figures centered above the sublevels are their populations after 10 ms. An excited sublevel outside the coherent Λ systems holds the population that the adiabatically eliminated couplings drive into it. Each tone also drives the other ground hyperfine level, several GHz from resonance. The model includes these couplings, which the legend names and the scheme does not draw. (b to e) Each hyperfine level enlarged, with the energies relative to the level without field and trap light (dotted) on the scale at the right. The table under the scheme gives the Rabi frequency and the detuning of every drawn coupling.*

## Four configurations of the light

The table lists the four configurations and the hardware that each adds to the present optics.

| Configuration | Tones | Hardware beyond the present optics |
|---|---|---|
| Present optics | the carrier and the +1 sideband of the EOM in the forward beam, and a fraction R ≤ 0.5 of them back through the AOM, shifted by f_A | none |
| Present optics with the pump | the present tones and a second drive of the EOM at f₂, whose forward +1 sideband is the pump | a second synthesizer and a combiner for the EOM |
| Split optics | the laser split in two arms before the fiber. An AOM shifts the control arm by +<!--v:op_shift-->80<!--/v--> MHz. The probe is the order +1 of an EOM in the other arm, which enters the fiber at its far end. A second laser gives the F = 2 repumper | a fiber splitter, an AOM and a second laser. The EOM moves to the probe arm |
| Split optics with the pump | the split tones and the pump as one further σ⁻ tone in the forward beam | the source of the pump |

The EOM of the split optics is driven at β = <!--v:op_b0-->2.405<!--/v-->, the first zero of J₀. Its carrier then vanishes. The shift of the control keeps it <!--v:op_shift-->80<!--/v--> MHz from any residual carrier. The two then form no Raman pair near resonance. The model keeps the orders |n| ≤ <!--v:op_orders-->3<!--/v--> of this EOM. In the present optics it keeps every line of the EOM above <!--v:op_floor-->1 × 10⁻³<!--/v--> of the amplitude of the laser. The model treats every pair of tones incoherently, apart from the probe and the control in the two Λ systems. Each evaluation therefore lists the pairs of tones within <!--v:op_secular-->5<!--/v--> MHz of a two-photon resonance between two ground sublevels. It refuses a pair whose Raman coupling exceeds <!--v:op_raman_max-->1<!--/v--> percent of that of the probe and the control on the clock pair. The test reads each pair alone. At the four optima the couplings of all the pairs near resonance sum to at most <!--v:op_raman_sum-->0.27<!--/v--> percent, so that their coherent sum also stays below the limit.

Each configuration is searched over the seven settings of chapter 7 ([Table 7.3](../07_f1_interference/README.md#optimum-tolerances-and-initial-temperatures)). The two with the pump add its strength as an eighth setting and hold its frequency on |1,0⟩ → |1′,−1⟩. In the present optics this fixes the second drive near

```math
f_2 \approx \frac{\omega_\mathrm{hfs} - \omega'_\mathrm{hfs} - \Delta}{2\pi}. \qquad (1)
```

Here ω_hfs/2π = <!--v:op_hfs_g-->6834.68<!--/v--> MHz and ω′_hfs/2π = <!--v:op_hfs_e-->816.66<!--/v--> MHz are the hyperfine splittings of 5S₁/₂ and 5P₁/₂ [3]. At the optimum Eq. (1) gives <!--v:op_f2_bare-->5951.19<!--/v--> MHz. The Zeeman shifts move the drive by <!--v:op_f2_zeeman-->+55<!--/v--> kHz and the light shifts of the lattice by <!--v:op_f2_trap-->−0.7<!--/v--> kHz, to f₂ = <!--v:op_f2_fine-->5951.24<!--/v--> MHz. The lattice shifts both ground levels nearly alike and both excited levels nearly alike, so that its light shifts almost cancel in Eq. (1). In the split optics f_A and R set the frequency and the power of the second laser against the control, with R up to <!--v:op_rsplit-->10<!--/v-->. The table gives the settings of the four optima, the frequencies of the modulators to 1 kHz. Each search could move the axial field, and all four left it at the value of chapter 7.

<!-- begin optics_settings -->
| Setting | Present optics | Present optics with the pump | Split optics | Split optics with the pump |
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

## Cooling at each optimum

The table gives ⟨n⟩ at the four optima. Its last column switches the pump off at the optimum of each configuration with the pump.

<!-- begin optics_options -->
| Configuration | ⟨n⟩ after 10 ms | Stationary ⟨n⟩ | Stationary population of \|1,−1⟩ (%) | ⟨n⟩ after 10 ms, pump off |
|---|---|---|---|---|
| Present optics | 5.2 × 10⁻³ | 4.5 × 10⁻³ | 86.2 | — |
| Present optics with the pump | 1.7 × 10⁻³ | 1.7 × 10⁻³ | 99.1 | 9.0 × 10⁻³ |
| Split optics | 4.8 × 10⁻³ | 4.1 × 10⁻³ | 88.1 | — |
| Split optics with the pump | 1.4 × 10⁻³ | 1.3 × 10⁻³ | 99.2 | 9.6 × 10⁻³ |
<!-- end optics_options -->

The pump lowers ⟨n⟩ after 10 ms by a factor of <!--v:op_gain_present-->3.0<!--/v--> in the present optics and <!--v:op_gain_split-->3.5<!--/v--> in the split optics (Fig. 19). Without the pump the split optics lower ⟨n⟩ by <!--v:op_split_gain-->6.5<!--/v--> percent against the present ones. Switched off at its optimum, the pump leaves ⟨n⟩ = <!--v:op_zero_present-->9.0 × 10⁻³<!--/v--> and <!--v:op_zero_split-->9.6 × 10⁻³<!--/v-->. Both values lie above the optima of the controls, so that the other settings of these optima rely on the pump.

![⟨n⟩ against time at the four optima and the stationary ⟨n⟩ split by ground sublevel](../images/optics_time.png)

*__Fig. 19. Cooling at the four optima.__ (a) ⟨n⟩ against time from 200/30 µK at the optima of the present optics with the pump (solid) and without it (dashed). The dotted lines give the stationary values. (b) The same for the split optics. (c) The stationary ⟨n⟩ of each optimum split by ground sublevel, as the population of a sublevel times the ⟨n⟩ of its atoms. The colors are those of the sublevels in the chapters. The vertical bar marks the EIT limit (Γ/4Δ)² at the detuning of each optimum.*

A search started again from each optimum ends where it began in <!--v:op_restart_same-->3<!--/v--> of the 4 configurations. The restart of the present optics with the pump moves f_A from <!--v:op_restart_from-->−995.3<!--/v--> to <!--v:op_restart_to-->−998.4<!--/v--> MHz. It lowers ⟨n⟩ after 10 ms by <!--v:op_restart_gain-->0.02<!--/v--> percent, so that ⟨n⟩ is flat along f_A there.

## Tolerances

The table gives the change in percent of ⟨n⟩ after 10 ms when one setting of an optimum changes and the others are held. An error E of the radio-frequency power of an EOM scales its index by √(1 + E). In the present optics the power and the frequency of the pump are those of the second drive of the EOM. In the split optics it brings back the carrier of the EOM, which the zero of J₀ removed. More lines of the EOM means the orders |n| ≤ <!--v:op_orders_more-->5<!--/v--> in the split optics and every line above <!--v:op_floor_more-->1 × 10⁻⁴<!--/v--> in the present optics.

<!-- begin optics_tolerances -->
| Change | Present optics | Present optics with the pump | Split optics | Split optics with the pump |
|---|---|---|---|---|
| RF power of the EOM −10 % | +0.5 | +0.8 | +1.0 | +29.4 |
| RF power of the EOM −3 % | +0.1 | +0.1 | +0.1 | +2.3 |
| RF power of the EOM +3 % | 0.0 | 0.0 | +0.1 | +2.1 |
| RF power of the EOM +10 % | +0.4 | +0.6 | +0.8 | +21.6 |
| Power of the pump −30 % | — | +0.9 | — | +0.9 |
| Power of the pump −10 % | — | +0.1 | — | +0.1 |
| Power of the pump +10 % | — | +0.1 | — | +0.1 |
| Power of the pump +30 % | — | +0.4 | — | +0.5 |
| Frequency of the pump −1.0 MHz | — | +0.3 | — | +0.2 |
| Frequency of the pump −0.3 MHz | — | +0.1 | — | 0.0 |
| Frequency of the pump +0.3 MHz | — | 0.0 | — | 0.0 |
| Frequency of the pump +1.0 MHz | — | 0.0 | — | +0.1 |
| More lines of the EOM | 0.0 | 0.0 | 0.0 | 0.0 |
<!-- end optics_tolerances -->

The radio-frequency power of the EOM limits the split optics. An error of 10 percent raises ⟨n⟩ by up to <!--v:op_rf_spp-->29.4<!--/v--> percent with the pump and <!--v:op_rf_split-->1.0<!--/v--> percent without it. The present optics change by at most <!--v:op_rf_pp-->0.8<!--/v--> percent with the pump and <!--v:op_rf_present-->0.5<!--/v--> percent without it. The power of the pump within ±30 percent moves ⟨n⟩ by at most <!--v:op_tol_pump_power-->0.9<!--/v--> percent. Its frequency within ±1 MHz moves ⟨n⟩ by at most <!--v:op_tol_pump_freq-->0.3<!--/v--> percent. More lines of the EOM change ⟨n⟩ by at most <!--v:op_tol_orders-->less than 0.05<!--/v--> percent.

## Axial field

Fig. 20 gives ⟨n⟩ after 10 ms against the axial field from <!--v:op_B_from-->1<!--/v--> mG to <!--v:op_B_to-->80<!--/v--> G, through the clock field of <!--v:op_clock-->3.23<!--/v--> G. At the clock field the frequency of the clock pair is insensitive to the field to first order [4]. The filled circles hold the frequencies and powers of the tones at each optimum, and the pump follows its transition. The open squares place the tones anew at each field, as the searches do.

![⟨n⟩ after 10 ms against the axial field at the four optima](../images/optics_field.png)

*__Fig. 20. Cooling against the axial field.__ ⟨n⟩ after 10 ms from 200/30 µK at the optima of (a) the present optics and (b) the split optics, with the pump (solid) and without it (dashed). Filled circles: the frequencies and powers of the tones held at the optimum, with the pump following its transition. Open squares: the tones placed anew at each field, the only points beyond the clock field. The solid gray line marks the field of the optima and the dotted one the clock field.*

<!--v:op_field_text-->Without the pump and with the tones held, ⟨n⟩ after 10 ms rises above 0.1 G to 24 to 42 times its value at the optimum. Near the field of the optima the second Λ system cools the atoms that decay into |1,0⟩ ([chapter 6](../06_second_dark_state/README.md)). Its two-photon resonance moves with the field, so that this cooling holds only near the field of the optima. The pump returns the atoms of |1,0⟩ and |1,+1⟩ to |1,−1⟩ at every field, since it follows its transition. With the pump following its transition and the other tones held, ⟨n⟩ stays within 3.2 times its value at the optimum from 1 mG to the clock field. Placing the tones anew changes ⟨n⟩ by at most 3.2 percent up to 0.5 G. At the clock field it lowers ⟨n⟩ with the pump to 3.9 × 10⁻³ in the present optics and 3.4 × 10⁻³ in the split optics. Both lie below the value of 5.2 × 10⁻³ at the optimum of chapter 7. Without the pump the tones placed anew show a second minimum where μ_B B/h reaches the detuning, near 33 G in the present optics and 35 G in the split optics. The optimum of chapter 7 at high field arises there too. On the fields of the scan ⟨n⟩ is there 1.96 and 2.5 times the optimum near zero field. With the pump it stays within 2.7 and 9.1 times its optimum up to 40 G. Above 50 G ⟨n⟩ rises steeply.<!--/v-->

## Polarization purity at 10 dB

Every tone of the searches is purely σ⁺ or σ⁻ about the field. An extinction ratio of <!--v:op_ext_db-->10<!--/v--> dB adds to each tone the opposite circular polarization, <!--v:op_ext_db-->10<!--/v--> dB below it in power. The model adds this light as further incoherent tones. The table gives ⟨n⟩ after 10 ms at each optimum with pure and with impure polarizations. It also names the impurity that excites |1,−1⟩ fastest.

<!-- begin optics_extinction -->
| Configuration | ⟨n⟩ after 10 ms | ⟨n⟩ at 10 dB | Factor | Impurity that excites \|1,−1⟩ fastest | Its rate (s⁻¹) |
|---|---|---|---|---|---|
| Present optics | 5.2 × 10⁻³ | 1.5 × 10⁻² | 3.0 | probe | 700 |
| Present optics with the pump | 1.7 × 10⁻³ | 3.2 × 10⁻² | 18 | dark-state pump | 820 |
| Split optics | 4.8 × 10⁻³ | 1.6 × 10⁻² | 3.3 | probe | 760 |
| Split optics with the pump | 1.4 × 10⁻³ | 4.0 × 10⁻² | 29 | dark-state pump | 880 |
<!-- end optics_extinction -->

The impurities raise ⟨n⟩ by a factor of <!--v:op_ext_present-->3.0<!--/v--> in the present optics and <!--v:op_ext_present_pump-->18<!--/v--> with the pump. The σ⁺ part of the pump excites |1,−1⟩ through |1′,0⟩ on resonance, at <!--v:op_ext_pump_rate-->820<!--/v--> s⁻¹ in the present optics. The pump therefore needs a purer polarization than the other tones. Impure polarizations also raised the cooling limit of a trapped ion by about a factor of 3, through scattering from a fourth level [5]. The impurities form up to <!--v:op_ext_pairs-->16<!--/v--> pairs of tones above the limit of the Raman coupling, which the model still treats incoherently. These factors are therefore estimates, since they omit the coherent coupling of the two polarizations. [The planned chapter on elliptical polarization](../planned/23_elliptical_polarization.md) computes it.

## The pump from a second drive of the EOM

The pump of the split optics is one ideal tone. In the present optics the second drive of the EOM gives more lines than the pump. Each forward line lies at ν_L + n f_EOM + m f₂ with the amplitude J_n(β)J_m(β₂). Here ν_L is the frequency of the laser, and f_EOM and β are the frequency and the index of the first drive. At the optimum f_EOM = <!--v:op_feom-->7830<!--/v--> MHz with β = <!--v:op_beta-->0.225<!--/v-->, and f₂ = <!--v:op_f2-->5951<!--/v--> MHz with β₂ = <!--v:op_beta2-->0.0313<!--/v-->. The forward carrier is the control. It keeps the fraction J₀(β₂)² of its power, a loss of <!--v:op_depletion-->0.05<!--/v--> percent. The back-reflection returns every line σ⁺ and shifted by f_A. The returned pump thus lies <!--v:op_pp_fa-->995.296<!--/v--> MHz below the pump. [The table of the rates](#dark-state-pump-on-f--1--f--1) gives its rate on the sublevels of F = 1. With the pump the model keeps <!--v:op_lines-->22<!--/v--> tones, against <!--v:op_lines_present-->10<!--/v--> without it.

## Open questions for the cloud

All results above hold for one atom on the fiber axis. In the cloud of chapters 8 to 10 the atoms spread across the core, where every Rabi frequency follows the guided mode. The planned chapters of the table carry the optics of this page to the cloud.

| Planned chapter | What it adds to this page |
|---|---|
| [13. Optical pumping by a second tone on the EOM](../planned/13_optical_pumping.md) | the pump of the present optics across the core and in the trajectories, with the recoil of the pumping photons |
| [15. The other sidebands of the EOM](../planned/15_modulator_sidebands.md) | the lines of the EOM with their phases |
| [23. Elliptical polarization](../planned/23_elliptical_polarization.md) | the opposite polarization of each tone, coherently |
| [24. Probe and control separated before the fiber](../planned/24_separated_probe_control.md) | other ways to separate the probe and the control before the fiber, against the split optics |

## Reproduction

The configurations are defined in [`core/optics.py`](../core/optics.py) and tested without any evolution by [`core/test_optics.py`](../core/test_optics.py). The searches, the evaluations and the figures come from [`tools/optics.py`](../tools/optics.py). Each search took <!--v:op_search_lo-->1<!--/v--> to <!--v:op_search_hi-->9<!--/v--> hours on <!--v:op_search_workers-->2<!--/v--> processes. The evaluations write each result to disk as soon as it ends, so that a stopped run resumes.

```bash
.venv/bin/python tools/optics.py --self-test
.venv/bin/python tools/optics.py --search present_pump
.venv/bin/python tools/optics.py --restart present_pump
.venv/bin/python tools/optics.py --evaluate
.venv/bin/python tools/optics.py --collect
```

The restart of the present optics with the pump moves f_A, as the section on cooling at each optimum reports, so that it prints FAIL and exits with status 1.

The last command writes `images/optics.json` and draws Figs. 18 to 20. The tables and numbers of this page come from that file through [`core/pages.py`](../core/pages.py).

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. W. Happer, Rev. Mod. Phys. **44**, 169 (1972).
3. D. A. Steck, *Rubidium 87 D Line Data*, revision 2.3.4 (2025), [steck.us/alkalidata](https://steck.us/alkalidata).
4. P. Treutlein, P. Hommelhoff, T. Steinmetz, T. W. Hänsch, and J. Reichel, Phys. Rev. Lett. **92**, 203005 (2004).
5. F. Schmidt-Kaler, J. Eschner, G. Morigi, C. F. Roos, D. Leibfried, A. Mundt, and R. Blatt, Appl. Phys. B **73**, 807 (2001).
