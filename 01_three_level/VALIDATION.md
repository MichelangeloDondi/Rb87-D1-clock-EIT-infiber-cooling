# Chapter 1 validation

<!-- begin nav -->
[← 0. EIT cooling theory](../00_theory/README.md) · [1. Three-level model](README.md) · [All chapters](../README.md#cooling-models-and-numerical-results) · [Index](../INDEX.md) · [2. Lattice-site motion →](../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Closed forms versus master equation](#closed-forms-versus-master-equation) · [Slowest relaxation rate](#slowest-relaxation-rate) · [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Reproduction](#reproduction)
<!-- end contents -->

Each number of the chapter is compared with an independent route or with a refined computation. [`plots.py`](plots.py) draws the figures below from [`results/`](results), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum after 10 ms.

## Closed forms versus master equation

The Lamb–Dicke parameter is reduced tenfold to η/10 = <!--v:eta_weak-->0.0110<!--/v-->. The cooling condition is that of Eq. (0.26), with δ = 0 and Δ/2π = <!--v:bench_Delta-->200<!--/v--> MHz. The master equation and the closed forms of Eq. (0.22) of chapter 0 then compare as in Fig. V1.1.

<!-- begin benchmark -->
![Closed forms against the master equation at η/10](images/figV1_benchmark.png)

*__Fig. V1.1. Closed forms against the master equation at η/10.__ (a) The stationary ⟨n⟩ over the limit (Γ/4Δ)² and the relaxation rate W over that of Eq. (0.22) against the probe ratio. (c) The same against the detuning at r = 0.003. (b) The second and third slowest decay rates of the populations over W against the probe ratio. A rate equation gives 2 and 3 (dotted).*
<!-- end benchmark -->

The three slowest decay rates of the master equation equal W, 2W and 3W of the rate equation within <!--v:ladder-->1.2<!--/v--> percent for Ω_p/Ω_c ≤ 0.03 (Fig. V1.1b). The rate W agrees with Eq. (0.22) within <!--v:bench_W-->0.6<!--/v--> percent. At r = <!--v:weak_ratio-->0.003<!--/v--> the detuning is varied (Fig. V1.1c).

Over Fig. V1.1a (Ω_p/Ω_c ≤ 0.017) and Fig. V1.1c, the stationary ⟨n⟩ agrees with (Γ/4Δ)² within <!--v:bench_nss-->2.1<!--/v--> percent.

## Slowest relaxation rate

At the lattice Lamb–Dicke parameter the relaxation of ⟨n⟩ is not a single exponential. The slowest rate depends on the number of axial levels retained, whereas at η/10 it does not. Fig. V1.2 gives the slowest decay rate of the populations at the cooling condition with Δ/2π = <!--v:slow_Delta-->200<!--/v--> MHz, δ = 0 and r = <!--v:slow_ratio-->0.0169<!--/v-->. Eq. (0.22) gives <!--v:slow_closed-->3618<!--/v--> s⁻¹ at η and a hundredth of it at η/10.

<!-- begin slowest -->
![The slowest relaxation rate](images/figV2_slowest.png)

*__Fig. V1.2. The slowest relaxation rate.__ The slowest decay rate of the populations against the number N of axial levels, at the lattice Lamb–Dicke parameter η and at η/10, with W of Eq. (0.22) at each (dashed).*
<!-- end slowest -->

## Axial-motion truncation

The quoted ⟨n⟩ after 10 ms retains the N = <!--v:N_kept-->37<!--/v--> harmonic levels below the lattice depth, and a recoil into higher levels counts as loss. The stationary state is computed with 20 levels.

<!-- begin truncation -->
![Convergence in the axial levels](images/figV3_truncation.png)

*__Fig. V1.3. Convergence in the axial levels.__ (a) ⟨n⟩ after 10 ms at the optimum of each initial temperature with 20, 25, 29, 33, 37 and 41 axial levels. (b) Its relative change from its value with N = 37, with that of the stationary ⟨n⟩ (open markers).*
<!-- end truncation -->

Removing four levels changes ⟨n⟩ after 10 ms by <!--v:change_below-->1.3<!--/v--> percent, and adding four changes it by <!--v:change_above-->0.6<!--/v--> percent (Fig. V1.3b). The stationary ⟨n⟩ varies by less than <!--v:ss_spread-->1 × 10⁻⁵<!--/v--> of its value over these levels. The fraction of atoms lost in 10 ms is <!--v:lost-->1.2 × 10⁻⁷<!--/v-->.

## Numerical routes

<!-- begin routes -->
![Independent numerical routes](images/figV4_routes.png)

*__Fig. V1.4. Independent numerical routes.__ Four relative changes of the numerical routes. (1) ⟨n⟩ after 10 ms and the stationary ⟨n⟩ with 16 instead of 8 Gauss–Legendre nodes of the emission pattern. (2) ⟨n⟩ after 10 ms with a Krylov space of 36 instead of 24 vectors. (3) The stationary ⟨n⟩ from the Krylov space at the N of the optimum instead of the direct solution at N = 20. (4) The largest relative difference of ⟨n⟩(t) from 0.1 µs to 10 ms against the exact diagonalization of the dense generator at N = 16. The changes are shown at the optimum of each initial temperature, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->2 × 10⁻⁵<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum, and requires agreement with the stored value within 10⁻⁶. The chapter quotes ⟨n⟩ for atoms initially in \|g₁⟩, and an equal mixture of \|g₁⟩ and \|g₂⟩ as the initial internal state changes ⟨n⟩ after 10 ms by <!--v:start_change-->+5.4<!--/v--> percent.

The solver itself is tested in [`core/test_lindblad.py`](../core/test_lindblad.py). The tests compare the stationary state of a driven two-level atom with its closed form. They compare the resolvent with a dense solution and the time evolution with the dense exponential. They also check the population lost by a recoil out of the kept levels.

## Reproduction

```bash
cd 01_three_level
python run.py      # results/*.json for each initial temperature, below 0.6 GB per process
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
