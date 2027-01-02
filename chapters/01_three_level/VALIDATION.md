# Chapter 1 validation

<!-- begin nav -->
[← Theory](../../theory/README.md) · [1. Three-level model](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [2. Lattice-site motion →](../02_lattice_motion/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [Closed forms versus master equation](#closed-forms-versus-master-equation) · [Slowest relaxation rate](#slowest-relaxation-rate) · [Axial-motion truncation](#axial-motion-truncation) · [Numerical routes](#numerical-routes) · [Independent code and published results](#independent-code-and-published-results) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

Each number of the chapter is compared with an independent route or with a refined computation. [`plots.py`](plots.py) draws the figures below from [`results/`](results), and [`checks.py`](checks.py) asserts every comparison. Unless stated otherwise, the values refer to the optimum after 10 ms.

## Closed forms versus master equation

The Lamb–Dicke parameter is reduced tenfold to η/10 = <!--v:eta_weak-->0.0110<!--/v-->. The cooling condition is that of Eq. (T.26), with δ = 0 and Δ/2π = <!--v:bench_Delta-->200<!--/v--> MHz. The master equation and the closed forms of Eq. (T.22) then compare as in Fig. V1.1.

<!-- begin benchmark -->
![Closed forms against the master equation at η/10](images/figV1_benchmark.png)

*__Fig. V1.1. Closed forms against the master equation at η/10.__ (a) The stationary ⟨n⟩ over the limit (Γ/4Δ)² and the relaxation rate W over that of Eq. (T.22) against the probe ratio. (c) The same against the detuning at r = 0.003. (b) The second and third slowest decay rates of the populations over W against the probe ratio. A rate equation gives 2 and 3 (dotted).*
<!-- end benchmark -->

The three slowest decay rates of the master equation equal W, 2W and 3W of the rate equation within <!--v:ladder-->1.2<!--/v--> percent for Ω_p/Ω_c ≤ 0.03 (Fig. V1.1b). The rate W agrees with Eq. (T.22) within <!--v:bench_W-->0.6<!--/v--> percent. At r = <!--v:weak_ratio-->0.003<!--/v--> the detuning is varied (Fig. V1.1c).

Over Fig. V1.1a (Ω_p/Ω_c ≤ 0.017) and Fig. V1.1c, the stationary ⟨n⟩ agrees with (Γ/4Δ)² within <!--v:bench_nss-->2.1<!--/v--> percent.

## Slowest relaxation rate

At the lattice Lamb–Dicke parameter the relaxation of ⟨n⟩ holds several exponentials. The slowest rate depends on the number of axial levels retained, whereas at η/10 it does not. Fig. V1.2 gives the slowest decay rate of the populations at the cooling condition with Δ/2π = <!--v:slow_Delta-->200<!--/v--> MHz, δ = 0 and r = <!--v:slow_ratio-->0.0169<!--/v-->. Eq. (T.22) gives <!--v:slow_closed-->3618<!--/v--> s⁻¹ at η and a hundredth of it at η/10.

<!-- begin slowest -->
![The slowest relaxation rate](images/figV2_slowest.png)

*__Fig. V1.2. The slowest relaxation rate.__ The slowest decay rate of the populations against the number N of axial levels, at the lattice Lamb–Dicke parameter η and at η/10, with W of Eq. (T.22) at each (dashed).*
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

*__Fig. V1.4. Independent numerical routes.__ Four relative changes of the numerical routes. (1) ⟨n⟩ after 10 ms and the stationary ⟨n⟩ with 16 in place of 8 Gauss–Legendre nodes of the emission pattern. (2) ⟨n⟩ after 10 ms with a Krylov space of 36 in place of 24 vectors. (3) The stationary ⟨n⟩ from the Krylov space at the N of the optimum in place of the direct solution at N = 20. (4) The largest relative difference of ⟨n⟩(t) from 0.1 µs to 10 ms against the exact diagonalization of the dense generator at N = 16. The changes are shown at the optimum of each initial temperature, on a logarithmic scale.*
<!-- end routes -->

The largest relative change of a route is below <!--v:routes_largest-->2 × 10⁻⁵<!--/v-->. [`checks.py`](checks.py) also recomputes ⟨n⟩ after 10 ms at the stored settings of the optimum, and requires agreement with the stored value within 10⁻⁶. The chapter quotes ⟨n⟩ for atoms initially in \|g₁⟩, and an equal mixture of \|g₁⟩ and \|g₂⟩ as the initial internal state changes ⟨n⟩ after 10 ms by <!--v:start_change-->+5.4<!--/v--> percent.

The solver itself is tested in [`core/test_lindblad.py`](../../core/test_lindblad.py). The tests compare the stationary state of a driven two-level atom with its closed form. They compare the resolvent with a dense solution and the time evolution with the dense exponential. They also check the population lost by a recoil out of the kept levels.

## Independent code and published results

[`core/published.py`](../../core/published.py) holds a master equation written from scratch. It uses none of the other modules, and keeps every coherence of the atom and its motion in dense operators. It also recomputes [chapter 6](../06_second_dark_state/VALIDATION.md#independent-code). At the optimum of this chapter it gives the stationary ⟨n⟩ within a relative difference of <!--v:independent-->2 × 10⁻⁵<!--/v-->. The program also takes the parameters of two published results (Fig. V1.5).

![The values of the independent master equation over the published ones for a simulation of EIT cooling and for one trapped ion](images/figV5_published.png)

*__Fig. V1.5. The independent program and two published results.__ Each value of the program over the published one. The bars reach from a weak beam of pure π light to one polarized in the plane of the beam and the field, where a third of its power is σ light.*

EIT cooling was proposed with the simulation of a three-level ion [1]. The program returns <!--v:morigi_ground-->98.9<!--/v--> percent of the population in the ground level, against 99 percent, and ⟨n⟩ = <!--v:morigi_n-->0.0111<!--/v--> against <!--v:morigi_rate-->0.0108<!--/v--> of its rate equation.

The first demonstration cooled two modes of one ⁴⁰Ca⁺ ion [2, 3]. For the mode at 1.62 MHz the authors state a cooling time of <!--v:ion_time-->250<!--/v--> µs and ⟨n⟩ = <!--v:ion_n-->0.18<!--/v-->. The program gives <!--v:ion_times-->205 to 306<!--/v--> µs and <!--v:ion_ns-->0.005 to 0.031<!--/v-->. For the mode at 3.32 MHz it gives <!--v:ion_ns_z-->0.005 to 0.018<!--/v--> against <!--v:ion_n_z-->0.10<!--/v-->. The detunings, the ratio of the two intensities, the field and the angles of the beams are those that the authors state. No parameter is adjusted.

![The stationary mean occupation of the ion against the power of its weak beam, for light and heating that could explain the measured value](images/figV6_ion.png)

*__Fig. V1.6. The ion against the power of its weak beam.__ The stationary ⟨n⟩ of the program for the two modes: with σ⁻ light in the strong beam, with a heating by the trap, with the σ⁻ part of the weak beam and in pure light. The first two give about the measured ⟨n⟩ (gray) at the power of the experiment, a hundredth of that of the strong beam.*

The measured cooling time lies between the two computed ones. The measured ⟨n⟩ lie above the computed ones, and two explanations fail. The first one is a heating by the trap, which the program leaves out. It would have to be <!--v:ion_heating-->860<!--/v--> quanta per second, and the group measured 14 per second in such a trap [4]. The second one is σ⁻ light in the strong beam. With <!--v:ion_minus-->2.1<!--/v--> percent of it the program gives <!--v:ion_strong_y-->0.18<!--/v--> and <!--v:ion_strong_z-->0.10<!--/v-->, as measured.

In both cases ⟨n⟩ falls with the power of the weak beam, for the σ⁻ light from <!--v:ion_strong_high-->0.35<!--/v--> to <!--v:ion_strong_low-->0.10<!--/v--> over a factor of four. The authors changed this power by a factor of four without an effect on ⟨n⟩ [2]. The σ⁻ part of the weak beam itself leaves ⟨n⟩ between <!--v:ion_plane_low-->0.030<!--/v--> and <!--v:ion_plane_high-->0.033<!--/v--> over this range. It raises ⟨n⟩ about <!--v:impurity-->6<!--/v--> times here, and the authors state a factor of about three [3]. The cause of the remaining difference is open.

## Reproduction

```bash
cd chapters/01_three_level
python run.py      # results/*.json for each initial temperature, below 0.6 GB per process
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. C. F. Roos, D. Leibfried, A. Mundt, F. Schmidt-Kaler, J. Eschner, and R. Blatt, Phys. Rev. Lett. **85**, 5547 (2000).
3. F. Schmidt-Kaler, J. Eschner, G. Morigi, C. F. Roos, D. Leibfried, A. Mundt, and R. Blatt, Appl. Phys. B **73**, 807 (2001).
4. C. Roos, T. Zeiger, H. Rohde, H. C. Nägerl, J. Eschner, D. Leibfried, F. Schmidt-Kaler, and R. Blatt, Phys. Rev. Lett. **83**, 4713 (1999).
