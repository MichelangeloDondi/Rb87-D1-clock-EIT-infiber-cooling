# Chapter 0 validation

<!-- begin nav -->
[0. EIT cooling theory](README.md) · [All chapters](../README.md#the-refinements-chapter-by-chapter) · [Index](../INDEX.md) · [1. Three-level model →](../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [The two-level atom](#the-two-level-atom) · [The dressed states](#the-dressed-states) · [The excitation spectrum](#the-excitation-spectrum) · [The cooling and heating rates](#the-cooling-and-heating-rates) · [The sublevels in the field](#the-sublevels-in-the-field) · [The two paths](#the-two-paths) · [Reproduction](#reproduction)
<!-- end contents -->

Each closed form of the chapter is compared with a computation that avoids its approximations. The computation is one of four kinds.

* The stationary state of the master equation.
* The eigenvalues of the non-Hermitian Hamiltonian H − iΓ|e⟩⟨e|/2, obtained by numerical diagonalization. Their decay rates are the rates at which the atom leaves each eigenstate.
* The diagonalization of the sublevels in [`core/structure.py`](../core/structure.py) that every chapter uses.
* The excitation spectrum of [`core/spectrum.py`](../core/spectrum.py).

[`plots.py`](plots.py) draws the figures below from [`results/`](results). [`checks.py`](checks.py) asserts every comparison.

## The two-level atom

![Validation of the two-level atom](images/figV1_two_level.png)

*__Fig. V0.1. The two-level atom.__ (a) The scattering rate of Eq. (0.3) and that of the stationary state of the master equation of Appendix A, against the detuning at two Rabi frequencies. (c) Their relative difference. (b) The light shift of Eq. (0.2) and the real part of the eigenvalue of the non-Hermitian Hamiltonian that continues |g⟩. (d) Their relative difference.*

The scattering rate of Eq. (0.3) agrees with the master equation within <!--v:tl_rate_dev-->4 × 10⁻¹⁰<!--/v--> at every detuning and Rabi frequency. This is the precision of the null vector. The light shift of Eq. (0.2) is that of the Hermitian Hamiltonian. It agrees with the eigenvalue of the non-Hermitian one within <!--v:tl_shift_dev-->9 × 10⁻⁴<!--/v--> for |D| ≥ <!--v:tl_far-->10<!--/v-->Γ. Closer to resonance the decay shifts the eigenvalue, as Eq. (A3) shows.

## The dressed states

![Validation of the dressed states](images/figV2_dressed.png)

*__Fig. V0.2. The dressed states.__ At Δ/2π = <!--v:Delta-->250<!--/v--> MHz, all panels are against the Rabi frequency. (a) The light shift of the narrow state, Eq. (0.10). (b) The widths of the two dressed states, Eq. (0.11). Both are compared with the eigenvalues of the 2 × 2 non-Hermitian Hamiltonian of |B⟩ and |e⟩. (c, d) Their relative differences. The parameter (Γ/(Δ² + Ω²)^{1/2})² of the approximation behind Eq. (0.11) is dotted.*

The light shift agrees within <!--v:shift_dev-->2 × 10⁻⁴<!--/v--> and the widths within <!--v:width_dev-->2 × 10⁻⁴<!--/v--> in relative terms. Both differences follow the dotted line: they are of second order in Γ/√(Δ² + Ω²), the parameter of the approximation behind Eq. (0.11).

## The excitation spectrum

![Validation of the excitation spectrum](images/figV3_spectrum.png)

*__Fig. V0.3. The excitation spectrum of a weak probe.__ At the settings of Table 0.1. (a, b) Eq. (0.13) against the decay rate of the eigenstate of the 3 × 3 non-Hermitian Hamiltonian that continues |g₁⟩. Panel (a) covers the whole spectrum and (b) the region near the motional sidebands, with Eq. (0.16) in (b). (c, d) The relative differences. Panel (d) also shows that of Eq. (0.16) from Eq. (0.13). The decay rate is computed at the probe ratios <!--v:weak_ratio-->0.001<!--/v--> and twice that. It is extrapolated to a vanishing probe, which removes the power broadening of the narrow resonance to fourth order in the probe.*

Where Eq. (0.13) is nonzero the two agree within <!--v:fano_dev-->6 × 10⁻⁴<!--/v-->. On the dark resonance Eq. (0.13) vanishes. The decay rate is <!--v:dark-->3 × 10⁻¹¹<!--/v--> in the same units, which is its rounding. Between the two sidebands the form of Fano given by Eq. (0.16) departs from Eq. (0.13) by at most <!--v:form_dev_rel-->7 × 10⁻³<!--/v--> in relative terms. This is of order |δ|/Δ and Γ/Δ, as Appendix B states.

## The cooling and heating rates

![Validation of the cooling and heating rates](images/figV4_rates.png)

*__Fig. V0.4. The cooling and heating rates.__ (a) The rates of Eq. (0.22) against the decay rates of the two slowest eigenstates of the non-Hermitian Hamiltonian of Eq. (0.17). The Hamiltonian includes the motion with N = <!--v:N_check-->8<!--/v--> axial levels. The rates are against Ω²/[4ω_z(Δ + ω_z)] at Δ/2π = <!--v:Delta-->250<!--/v--> MHz. (c) Their relative difference. (b) The rates of Eq. (0.22) over (2η)² times the spectrum of Eq. (0.13) at δ = ±ω_z, which is Eq. (0.23). They are at the cooling condition and against the probe ratio. (d) Their difference from 1.*

The two slowest eigenstates continue |D, 0⟩ and |D, 1⟩ and decay at A₊ and A₋ + 2A₊ to second order in η. The comparison uses η = <!--v:eta_check-->0.0110<!--/v-->, a tenth of the Lamb–Dicke parameter of the lattice. Higher orders are therefore negligible, and the two agree within <!--v:rates_dev-->1 × 10⁻³<!--/v--> in relative terms. The identity of Eq. (0.23) is exact for a vanishing probe and holds within <!--v:weak_tol-->10⁻³<!--/v--> for Ω_p/Ω_c ≤ <!--v:weak_rmax-->0.02<!--/v-->. The probe contributes to the dressing through Ω² = Ω_c² + Ω_p². At the cooling condition Eqs. (0.13) and (0.22) therefore give A₋/(2η)²S(+ω_z) = [1 + (2Ω_p²(Δ + ω_z)/ΓΩ²)²]Ω_c²/Ω². The identity requires Ω_p²/Ω_c² ≪ Γ/2Δ. This is the condition that the share of the probe in the light shift stay small compared with the width of the narrow resonance.

## The sublevels in the field

![Validation of the sublevels in the field](images/figV5_zeeman.png)

*__Fig. V0.5. The sublevels in the field.__ (a) The largest difference between the formula of Breit and Rabi and the diagonalization of [`core/structure.py`](../core/structure.py) over the sublevels of 5S₁/₂ and 5P₁/₂, against the field. The formula is Eq. (0.31). (b) The difference between the expansion of Eq. (0.33) and the diagonalization for the frequency of the clock pair. (c) The difference between the detunings of Eq. (0.39) and those of the diagonalization for the transitions of Fig. 0.10f. The detunings of Eq. (0.39) are to first order in the field.*

The formula of Breit and Rabi and the diagonalization agree within <!--v:br_dev-->2 × 10⁻⁶<!--/v--> Hz up to <!--v:B_max-->40<!--/v--> G. This is the precision of the eigenvalues. The expansion of Eq. (0.33) departs from the diagonalization by terms of fourth order in the field. Eq. (0.34) gives the clock field within <!--v:clock_field_dev-->5 × 10⁻⁶<!--/v--> G of the diagonalization without the lattice light. The first-order detunings of Eq. (0.39) depart from the diagonalization by at most <!--v:leak_dev-->0.2<!--/v--> MHz at <!--v:hf_B_short-->30<!--/v--> G. These are the second-order Zeeman shifts, small against the detunings of tens of megahertz they describe.

## The two paths

![Validation of the closed forms of two paths](images/figV6_paths.png)

*__Fig. V0.6. The two paths of each Λ system.__ The closed forms of Sect. 0.27 against the amplitude and the spectrum of [`core/spectrum.py`](../core/spectrum.py), for both systems. All panels are against the detuning. The probe ratio is that of Table 0.1, and the control is at the cooling condition of Eq. (0.26). (a) The position of the minimum of |A| from Eq. (0.44) and of the narrow peak from Eq. (0.43). (c) Their relative differences. (b) The height of the narrow peak from Eq. (0.45) and the depth of the minimum from Eq. (0.46). (d) Their relative differences.*

The minimum of |A| agrees with Eq. (0.44) within <!--v:pmin_dev-->5 × 10⁻⁴<!--/v--> for Δ/2π from <!--v:scan_lo-->10<!--/v--> MHz to <!--v:scan_hi-->2000<!--/v--> MHz. Its depth agrees with Eq. (0.46) within <!--v:pdepth_dev-->3 × 10⁻³<!--/v--> over the same range. The position of the narrow peak departs from Re χ_c by up to <!--v:pnarrow_dev-->2<!--/v--> percent at the smallest detunings. There the adiabatic elimination of Appendix E neglects δ against Δ. The height agrees with Eq. (0.45) within <!--v:pheight_dev-->1 × 10⁻³<!--/v-->.

## Reproduction

```bash
cd 00_theory
python run.py      # results/theory.json, about twenty seconds on one core
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
