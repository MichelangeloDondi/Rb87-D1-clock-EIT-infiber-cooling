# Chapter 1 validation

<!-- begin nav -->
[← 0. EIT cooling theory](../../00_theory/README.md) · [1. Three-level model](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [2. Lattice-site motion →](../../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Closed forms versus master equation](#closed-forms-versus-master-equation) · [Slowest relaxation rate](#slowest-relaxation-rate) · [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with an independent route or with a refined computation. [`plots.py`](../plots.py) generates the tables below from [`results/`](../results/), and [`checks.py`](../checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum after 10 ms.

## Closed forms versus master equation

With the Lamb–Dicke parameter reduced tenfold, η/10 = <!--v:eta_weak-->0.0110<!--/v-->, at the cooling condition, Eq. (0.19), δ = 0 and Δ/2π = <!--v:bench_Delta-->200<!--/v--> MHz, the master equation and the closed forms of chapter 0, Eq. (0.15), give:

<!-- begin benchmark_ratio -->
| Ω_p/Ω_c | stationary ⟨n⟩ / (Γ/4Δ)² | W / W(Eq. 0.15) | second rate / W | third rate / W |
|---|---|---|---|---|
| 0.0030 | 1.0019 | 0.9988 | 1.998 | 2.993 |
| 0.0053 | 1.0025 | 0.9987 | 1.997 | 2.992 |
| 0.0095 | 1.0045 | 0.9984 | 1.997 | 2.990 |
| 0.0169 | 1.0109 | 0.9975 | 1.995 | 2.985 |
| 0.0300 | 1.0310 | 0.9946 | 1.989 | 2.966 |
| 0.0533 | 1.0939 | 0.9850 | 1.967 | 2.896 |
| 0.0949 | 1.2860 | 0.9523 | 1.876 | 2.604 |
| 0.1687 | 1.8320 | 0.8367 | 1.552 | 1.783 |
| 0.3000 | 3.0856 | 0.5736 | 1.106 | 1.125 |
<!-- end benchmark_ratio -->

*Table V1.1. The stationary ⟨n⟩ and the three slowest decay rates of the populations against the probe ratio.*

The three slowest decay rates of the master equation equal those of the rate equation, W, 2W and 3W, within <!--v:ladder-->1.2<!--/v--> percent for Ω_p/Ω_c ≤ 0.03, and W agrees with Eq. (0.15) within <!--v:bench_W-->0.6<!--/v--> percent. At r = <!--v:weak_ratio-->0.003<!--/v--> the detuning is varied:

<!-- begin benchmark_detuning -->
| Δ/2π (MHz) | stationary ⟨n⟩ / (Γ/4Δ)² | W / W(Eq. 0.15) |
|---|---|---|
| 25 | 1.0016 | 0.9988 |
| 50 | 1.0016 | 0.9988 |
| 100 | 1.0017 | 0.9988 |
| 200 | 1.0019 | 0.9988 |
| 400 | 1.0027 | 0.9987 |
| 800 | 1.0063 | 0.9982 |
| 1600 | 1.0204 | 0.9961 |
<!-- end benchmark_detuning -->

*Table V1.2. The stationary ⟨n⟩ and the relaxation rate against the detuning, at η/10.*

Over Tables V1.1 (Ω_p/Ω_c ≤ 0.017) and V1.2, the stationary ⟨n⟩ agrees with (Γ/4Δ)² within <!--v:bench_nss-->2.1<!--/v--> percent.

## Slowest relaxation rate

At the lattice Lamb–Dicke parameter the relaxation of ⟨n⟩ is not a single exponential, and its slowest rate depends on the number of axial levels retained, whereas at η/10 it does not. The table gives the slowest decay rate of the populations at Δ/2π = <!--v:slow_Delta-->200<!--/v--> MHz, the cooling condition, δ = 0 and r = <!--v:slow_ratio-->0.0169<!--/v-->, where Eq. (0.15) gives <!--v:slow_closed-->3618<!--/v--> s⁻¹ at η and a hundredth of it at η/10.

<!-- begin slowest -->
| N | slowest rate at η (s⁻¹) | slowest rate at η/10 (s⁻¹) |
|---|---|---|
| 12 | 1853.7 | 36.0902 |
| 20 | 1320.7 | 36.0902 |
| 26 | 1064.3 | 36.0902 |
<!-- end slowest -->

*Table V1.3. The slowest relaxation rate against the number N of axial levels.*

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->37<!--/v--> harmonic levels below the lattice depth, and a recoil into higher levels counts as loss. The stationary state is computed with 20 levels.

<!-- begin truncation -->
| N | ⟨n⟩ after 10 ms | stationary ⟨n⟩ |
|---|---|---|
| 20 | 8.9788 × 10⁻⁵ | 8.41668 × 10⁻⁵ |
| 25 | 9.6102 × 10⁻⁵ | 8.41665 × 10⁻⁵ |
| 29 | 1.0031 × 10⁻⁴ | 8.41665 × 10⁻⁵ |
| 33 | 1.0295 × 10⁻⁴ | 8.41666 × 10⁻⁵ |
| 37 | 1.0430 × 10⁻⁴ | 8.41658 × 10⁻⁵ |
| 41 | 1.0489 × 10⁻⁴ | 8.41666 × 10⁻⁵ |
<!-- end truncation -->

*Table V1.4. ⟨n⟩ after 10 ms and in the stationary state against the number of axial levels.*

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->1.3<!--/v--> percent, and adding four changes it by <!--v:change_above-->0.6<!--/v--> percent. The stationary ⟨n⟩ varies by less than <!--v:ss_spread-->1 × 10⁻⁵<!--/v--> of its value over the table. The fraction of atoms lost in 10 ms is <!--v:lost-->1.2 × 10⁻⁷<!--/v-->.

## Numerical routes

<!-- begin routes -->
| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 7.2 × 10⁻⁸ of ⟨n⟩ after 10 ms and 6.8 × 10⁻¹⁵ of the stationary ⟨n⟩ |
| initial internal state an equal mixture of \|g₁⟩ and \|g₂⟩ instead of \|g₁⟩ | ⟨n⟩ after 10 ms changes by +5.4 percent |
| Krylov space of 36 instead of 24 vectors | relative change 4.5 × 10⁻⁸ of ⟨n⟩ after 10 ms |
| stationary state from the Krylov space at N = 37 instead of the direct solution at N = 20 | relative change 1.2 × 10⁻⁵ |
| ⟨n⟩(t) from 0.1 µs to 10 ms against the exact diagonalization of the dense generator, both at N = 16 | largest relative difference 6.6 × 10⁻⁶ |
| recomputation of the optimum from the stored settings | agreement within 10⁻⁶ |
<!-- end routes -->

*Table V1.5. Independent numerical routes at the optimum. The chapter quotes ⟨n⟩ for atoms initially in \|g₁⟩.*

The solver itself is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py): the stationary state of a driven two-level atom against its closed form, the resolvent against a dense solution, the time evolution against the dense exponential, and the population lost by a recoil out of the kept levels.

## Reproduction

```bash
cd 01_three_level
python run.py      # results/*.json for the three initial temperatures, below 0.6 GB per process
python plots.py    # images/ and the generated tables and numbers of README.md and of the pages in details/
python checks.py   # one line PASS or FAIL per check
```
