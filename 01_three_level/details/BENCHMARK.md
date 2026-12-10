# 1. Three-level model: closed forms against the master equation

<!-- begin nav -->
[← 0. EIT cooling theory](../../00_theory/README.md) · [1. Three-level model](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [2. Lattice-site motion →](../../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Closed-form validity](#closed-form-validity)
<!-- end contents -->

## Closed-form validity

The closed forms of chapter 0 hold to second order in η and for a weak excitation of the narrow resonance, [Eq. (0.29)](../../00_theory/details/RATES.md#011-cooling-condition-and-cooling-limit). Fig. 1.2 compares them with the master equation at the lattice Lamb–Dicke parameter, η = <!--v:eta-->0.110<!--/v-->, and at a tenth of it.

![Closed forms against the master equation](../images/fig2_benchmark.png)

*__Fig. 1.2. Closed forms against the master equation.__ The closed forms agree with the master equation only when both η and the probe are small. Closed forms (dashed) and master equation at η = <!--v:eta-->0.110<!--/v--> (circles) and at η/10 (triangles), at the cooling condition, Eq. (0.26), and δ = 0. (a) Stationary ⟨n⟩ and (b) relaxation rate W at η/10, the slowest decay rate of the populations, against r at Δ/2π = <!--v:bench_Delta-->200<!--/v--> MHz. (c) Stationary ⟨n⟩ against Δ at r = <!--v:weak_ratio-->0.003<!--/v-->.*

With η reduced tenfold, the master equation reproduces the closed forms: the stationary ⟨n⟩ agrees within <!--v:bench_nss-->2.1<!--/v--> percent, for Ω_p/Ω_c ≤ 0.017 at Δ/2π = 200 MHz and for Δ/2π from 25 MHz to 1.6 GHz at r = 0.003, and W agrees with Eq. (0.22) within <!--v:bench_W-->0.6<!--/v--> percent up to r = 0.03, with the next decay rates at 2W and 3W, as the rate equation (0.17) predicts. At larger r the rate falls below Eq. (0.22), to <!--v:W_sat-->0.57<!--/v--> of it at r = 0.3, where ⟨n⟩A₋ approaches b₁γ₊ and the probe saturates the narrow resonance, Eq. (0.29).

At η = <!--v:eta-->0.110<!--/v--> the stationary ⟨n⟩ exceeds the closed form by <!--v:excess_real-->21<!--/v--> percent already at Ω_p/Ω_c = <!--v:r_min-->0.003<!--/v-->, a correction of higher order in η, and it grows approximately as r². The relaxation is then no longer a single exponential. Beyond the Lamb–Dicke regime the sideband coupling of a level grows more slowly than n, so the higher levels cool more slowly than Eq. (0.22) predicts, and the slowest decay rate of the master equation falls as levels are added: at r = <!--v:slow_ratio-->0.0169<!--/v-->, it is <!--v:slow_first-->1854<!--/v--> s⁻¹ with N = <!--v:slow_N_first-->12<!--/v--> levels and <!--v:slow_last-->1064<!--/v--> s⁻¹ with N = <!--v:slow_N_last-->26<!--/v-->, against <!--v:slow_closed-->3618<!--/v--> s⁻¹ from Eq. (0.22) ([validation](VALIDATION.md#slowest-relaxation-rate)). At this η the closed forms are therefore compared with the master equation through ⟨n⟩(t) itself ([Fig. 1.4a](OPTIMUM.md#two-photon-detuning-and-tolerances)).
