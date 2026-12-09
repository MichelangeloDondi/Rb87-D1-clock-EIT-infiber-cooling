# Chapter 0 validation

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Dressed states](#dressed-states) · [Excitation spectrum](#excitation-spectrum) · [Cooling and heating rates](#cooling-and-heating-rates) · [Weak-probe rates](#weak-probe-rates) · [Reproduction](#reproduction)
<!-- end contents -->

Each closed form of the chapter is compared with a computation that avoids the dressed-state approximations: the eigenvalues of the non-Hermitian Hamiltonian H − iΓ|e⟩⟨e|/2, obtained by numerical diagonalization. The decay rate of an eigenstate of this Hamiltonian is the rate at which the atom leaves it through excitation and spontaneous emission. [`plots.py`](../plots.py) generates the tables below from [`results/`](../results/), and [`checks.py`](../checks.py) asserts every comparison.

## Dressed states

The light shift and the width of the narrow state, Eqs. (0.7) and (0.8), against the eigenvalues of the 2 × 2 non-Hermitian Hamiltonian of |B⟩ and |e⟩, at Δ/2π = <!--v:Delta-->250<!--/v--> MHz:

<!-- begin dressed -->
| Ω/2π (MHz) | δ₊/2π, Eq. (0.7) (MHz) | δ₊/2π, diagonalization (MHz) | γ₊/2π, Eq. (0.8) (MHz) | γ₊/2π, diagonalization (MHz) |
|---|---|---|---|---|
| 1.00 | 1.0000 × 10⁻³ | 9.9986 × 10⁻⁴ | 2.3000 × 10⁻⁵ | 2.2997 × 10⁻⁵ |
| 1.78 | 3.1622 × 10⁻³ | 3.1618 × 10⁻³ | 7.2730 × 10⁻⁵ | 7.2720 × 10⁻⁵ |
| 3.16 | 9.9996 × 10⁻³ | 9.9983 × 10⁻³ | 2.2997 × 10⁻⁴ | 2.2994 × 10⁻⁴ |
| 5.62 | 3.1619 × 10⁻² | 3.1615 × 10⁻² | 7.2705 × 10⁻⁴ | 7.2695 × 10⁻⁴ |
| 10.00 | 9.9960 × 10⁻² | 9.9947 × 10⁻² | 2.2972 × 10⁻³ | 2.2969 × 10⁻³ |
| 17.78 | 3.1583 × 10⁻¹ | 3.1579 × 10⁻¹ | 7.2458 × 10⁻³ | 7.2448 × 10⁻³ |
| 31.62 | 9.9603 × 10⁻¹ | 9.9590 × 10⁻¹ | 2.2728 × 10⁻² | 2.2725 × 10⁻² |
| 56.23 | 3.1233 | 3.1229 | 7.0084 × 10⁻² | 7.0075 × 10⁻² |
| 100.00 | 9.6291 | 9.6281 | 2.0563 × 10⁻¹ | 2.0561 × 10⁻¹ |
<!-- end dressed -->

*Table V0.1. The narrow dressed state against the Rabi frequency.*

The light shift agrees within <!--v:shift_dev-->2 × 10⁻⁴<!--/v--> and the width within <!--v:width_dev-->2 × 10⁻⁴<!--/v--> in relative terms. Both differences are of second order in Γ/√(Δ² + Ω²), the parameter of the secular approximation behind Eq. (0.8).

## Excitation spectrum

The excitation rate of Eq. (0.10) is compared with the decay rate of the eigenstate of the 3 × 3 non-Hermitian Hamiltonian that continues |g₁⟩, with Ω_c at the cooling condition, both in units of Ω_p²/Γ. The decay rate is computed at the probe ratios r = <!--v:weak_ratio-->0.001<!--/v--> and 2r and extrapolated to a vanishing probe, which removes the power broadening of the narrow resonance to fourth order in r:

<!-- begin fano -->
| δ/2π (MHz) | S/S₀, Eq. (0.10) | S/S₀, diagonalization |
|---|---|---|
| −300.000 | 3.3286 × 10⁻³ | 3.3286 × 10⁻³ |
| −270.000 | 2.0811 × 10⁻² | 2.0811 × 10⁻² |
| −240.000 | 7.2097 × 10⁻² | 7.2097 × 10⁻² |
| −210.000 | 5.0489 × 10⁻³ | 5.0489 × 10⁻³ |
| −180.000 | 1.6641 × 10⁻³ | 1.6641 × 10⁻³ |
| −150.000 | 8.1765 × 10⁻⁴ | 8.1765 × 10⁻⁴ |
| −120.000 | 4.8416 × 10⁻⁴ | 4.8416 × 10⁻⁴ |
| −90.000 | 3.1942 × 10⁻⁴ | 3.1942 × 10⁻⁴ |
| −60.000 | 2.2592 × 10⁻⁴ | 2.2592 × 10⁻⁴ |
| −30.000 | 1.6691 × 10⁻⁴ | 1.6691 × 10⁻⁴ |
| −0.800 | 7.0076 × 10⁻⁵ | 7.0076 × 10⁻⁵ |
| −0.700 | 6.4853 × 10⁻⁵ | 6.4853 × 10⁻⁵ |
| −0.600 | 5.8762 × 10⁻⁵ | 5.8762 × 10⁻⁵ |
| −0.500 | 5.1588 × 10⁻⁵ | 5.1588 × 10⁻⁵ |
| −0.400 | 4.3072 × 10⁻⁵ | 4.3071 × 10⁻⁵ |
| −0.301 | 3.3069 × 10⁻⁵ | 3.3069 × 10⁻⁵ |
| −0.300 | 3.2932 × 10⁻⁵ | 3.2932 × 10⁻⁵ |
| −0.200 | 2.1044 × 10⁻⁵ | 2.1044 × 10⁻⁵ |
| −0.100 | 8.2041 × 10⁻⁶ | 8.2041 × 10⁻⁶ |
| +0.000 | 0 | 2.6618 × 10⁻¹¹ |
| +0.100 | 3.2572 × 10⁻⁵ | 3.2572 × 10⁻⁵ |
| +0.200 | 5.1447 × 10⁻⁴ | 5.1447 × 10⁻⁴ |
| +0.300 | 8.9594 × 10⁻¹ | 8.9599 × 10⁻¹ |
| +0.301 | 9.9962 × 10⁻¹ | 9.9911 × 10⁻¹ |
| +0.400 | 2.1498 × 10⁻³ | 2.1498 × 10⁻³ |
| +0.500 | 8.3032 × 10⁻⁴ | 8.3032 × 10⁻⁴ |
| +0.600 | 5.2906 × 10⁻⁴ | 5.2906 × 10⁻⁴ |
| +0.700 | 4.0399 × 10⁻⁴ | 4.0399 × 10⁻⁴ |
| +0.800 | 3.3706 × 10⁻⁴ | 3.3706 × 10⁻⁴ |
| +30.000 | 1.0734 × 10⁻⁴ | 1.0734 × 10⁻⁴ |
<!-- end fano -->

*Table V0.2. The excitation spectrum of a weak probe.*

Where the closed form is nonzero the two agree within <!--v:fano_dev-->6 × 10⁻⁴<!--/v-->. On the dark resonance the closed form vanishes, and the numerical decay rate, <!--v:dark-->3 × 10⁻¹¹<!--/v--> in the same units, reflects rounding.

## Cooling and heating rates

The rates of Eq. (0.15) are compared with the decay rates of the two slowest eigenstates of the non-Hermitian Hamiltonian of Eq. (0.1), with the motion included and N = <!--v:N_check-->8<!--/v--> motional levels. These eigenstates continue |D, 0⟩ and |D, 1⟩ and decay at A₊ and at A₋ + 2A₊ to second order in η. The comparison uses η = <!--v:eta_check-->0.0110<!--/v-->, a tenth of the lattice Lamb–Dicke parameter, so that higher orders are negligible:

<!-- begin rates -->
| Ω²/[4ω_z(Δ + ω_z)] | A₋, Eq. (0.15) (s⁻¹) | A₋, diagonalization (s⁻¹) | A₊, Eq. (0.15) (s⁻¹) | A₊, diagonalization (s⁻¹) |
|---|---|---|---|---|
| 0.900 | 4.1897 × 10⁻¹ | 4.1876 × 10⁻¹ | 1.1788 × 10⁻³ | 1.1788 × 10⁻³ |
| 0.925 | 7.5785 × 10⁻¹ | 7.5745 × 10⁻¹ | 1.1803 × 10⁻³ | 1.1802 × 10⁻³ |
| 0.950 | 1.7025 | 1.7015 | 1.1813 × 10⁻³ | 1.1812 × 10⁻³ |
| 0.975 | 6.0755 | 6.0706 | 1.1818 × 10⁻³ | 1.1818 × 10⁻³ |
| 1.000 | 3.5751 × 10¹ | 3.5763 × 10¹ | 1.1820 × 10⁻³ | 1.1819 × 10⁻³ |
| 1.025 | 6.3870 | 6.3818 | 1.1817 × 10⁻³ | 1.1817 × 10⁻³ |
| 1.050 | 1.8817 | 1.8805 | 1.1812 × 10⁻³ | 1.1812 × 10⁻³ |
| 1.075 | 8.8074 × 10⁻¹ | 8.8026 × 10⁻¹ | 1.1803 × 10⁻³ | 1.1803 × 10⁻³ |
| 1.100 | 5.1207 × 10⁻¹ | 5.1181 × 10⁻¹ | 1.1792 × 10⁻³ | 1.1791 × 10⁻³ |
<!-- end rates -->

*Table V0.3. The cooling and heating rates against Ω²/[4ω_z(Δ + ω_z)], which is 1 at the cooling condition, Eq. (0.19), at Δ/2π = <!--v:Delta-->250<!--/v--> MHz.*

The two agree within <!--v:rates_dev-->9 × 10⁻⁴<!--/v--> in relative terms at every point of the table.

## Weak-probe rates

Eq. (0.16) identifies the rates with the excitation spectrum sampled at the motional sidebands. The ratios below compare the two at the cooling condition as a function of the probe ratio:

<!-- begin weak_probe -->
| Ω_p/Ω_c | A₋ / (2η)² S(+ω_z) | A₊ / (2η)² S(−ω_z) |
|---|---|---|
| 0.0010 | 1.00000 | 1.00000 |
| 0.0016 | 1.00000 | 0.99999 |
| 0.0026 | 0.99999 | 0.99999 |
| 0.0042 | 0.99998 | 0.99997 |
| 0.0067 | 0.99997 | 0.99991 |
| 0.0108 | 0.99999 | 0.99977 |
| 0.0173 | 1.00038 | 0.99940 |
| 0.0279 | 1.00378 | 0.99845 |
| 0.0448 | 1.02838 | 0.99599 |
| 0.0721 | 1.19632 | 0.98969 |
| 0.1159 | 2.30293 | 0.97367 |
| 0.1865 | 9.24348 | 0.93413 |
| 0.3000 | 48.32589 | 0.84316 |
<!-- end weak_probe -->

*Table V0.4. The rates of Eq. (0.15) over (2η)² times the excitation spectrum of Eq. (0.10) at δ = ±ω_z.*

The identity is exact for a vanishing probe. The probe contributes to the dressing, Ω² = Ω_c² + Ω_p², so that at the cooling condition, Eq. (0.19), Eqs. (0.10) and (0.15) give A₋/(2η)²S(+ω_z) = [1 + (2r²(Δ + ω_z)/Γ(1 + r²))²]/(1 + r²): the identity requires r² ≪ Γ/2Δ, the condition that the probe's share of the light shift stay small compared with the width of the narrow resonance.

## Reproduction

```bash
cd 00_theory
python run.py      # results/theory.json, a few seconds on one core
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
