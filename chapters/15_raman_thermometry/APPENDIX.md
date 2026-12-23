# Appendix 15. The noise of the lattice and other measurements

<!-- begin nav -->
[← 14. Polarization purity](../14_polarization/README.md) · [15. Raman thermometry](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [16. Returned light and lattice power →](../16_light_powers/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. Lattice noise and parametric heating](#a-lattice-noise-and-parametric-heating) · [B. Other measurements of the axial motion](#b-other-measurements-of-the-axial-motion) · [References](#references)
<!-- end contents -->

## A. Lattice noise and parametric heating

The depth of the lattice sets every trap frequency, and its fluctuations heat the atoms [1]. Let S(f) be the one-sided spectral density of the fractional fluctuation of the depth and S_x(f) that of the position of the sites. A motion of frequency ν gains

```math
\frac{d\langle n\rangle}{dt} = \pi^{2}\nu^{2} S(2\nu)\left(\langle n\rangle + \frac{1}{2}\right) + \frac{m (2\pi\nu)^{3}}{4\hbar} S_x(\nu), \qquad S_x = \frac{S_\varphi}{4k_{\rm L}^{2}}. \qquad (A1)
```

The sites move when the relative phase φ of the two lattice beams changes, with the density S_φ and k_L = 2π/(1064 nm). The cooling relaxes ⟨n⟩ toward its stationary value n_ss at the rate W. On the axis n_ss = <!--v:th_par_nss-->4.5 × 10⁻³<!--/v--> and W = <!--v:th_par_W-->260<!--/v--> s⁻¹ over the last 5 ms of [chapter 7](../07_f1_interference/README.md). Each term of Eq. (A1) divided by W is the rise of the stationary ⟨n⟩.

The chapters leave this noise out. This holds, within <!--v:th_par_rise-->10<!--/v--> percent of the stationary ⟨n⟩, below three levels. Near 2ω_z/2π = <!--v:th_par_2nuz-->602<!--/v--> kHz the depth may carry <!--v:th_par_Sz-->−126<!--/v--> dB/Hz. Near ω_z the relative phase may carry <!--v:th_par_Lphi-->−145<!--/v--> dBc/Hz of single-sideband noise. The frequency noise of the laser must stay below <!--v:th_par_nu1m-->4<!--/v--> Hz/√Hz × (1 m/ΔL) for a difference ΔL of the two paths. At twice the radial frequency, <!--v:th_par_2nur-->6.7<!--/v--> kHz, <!--v:th_par_Sr-->−71<!--/v--> dB/Hz raise the radial energy by <!--v:th_par_rise-->10<!--/v--> percent in 10 ms. The light does not cool this motion. The levels are estimates with one rate and one source of noise at a time.

A calibrated noise of the depth also tests the cooling. On the axis <!--v:th_par_Sprobe-->−116<!--/v--> dB/Hz near 2ω_z doubles the stationary ⟨n⟩, and the change of the sideband ratio then gives the cooling rate.

## B. Other measurements of the axial motion

A modulation of the lattice power near 2ω_z gives a first value of ω_z before the Raman beams are installed. It drives the transition n = 0 → 2, at <!--v:th_nu02-->596<!--/v--> kHz on the axis and <!--v:th_nu02_cut-->184<!--/v--> kHz at the edge of the trapped population, and the atoms leave the trap. The loss spectrum also shows the spread of ω_z across the core.

A microwave pulse on |1,−1⟩ → |2,−1⟩ sees the carrier alone, since its Lamb–Dicke parameter is <!--v:th_eta_mw-->2 × 10⁻⁶<!--/v-->. It calibrates the axial field. In a lattice that depends on the internal state such a pulse has motional sidebands, which read the axial ground level of Cs atoms after EIT cooling [2]. Here this would need a circular component of the lattice light ([Sect. T.19](../../theory/d1_line.md#t19-the-light-shifts-of-the-lattice)).

## References

1. T. A. Savard, K. M. O'Hara, and J. E. Thomas, Phys. Rev. A **56**, R1095 (1997).
2. T. Kampschulte, W. Alt, S. Manz, M. Martinez-Dorantes, R. Reimann, S. Yoon, D. Meschede, M. Bienert, and G. Morigi, Phys. Rev. A **89**, 033404 (2014).
