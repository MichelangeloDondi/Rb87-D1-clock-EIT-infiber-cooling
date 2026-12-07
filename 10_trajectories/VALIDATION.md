# Chapter 10 validation

The unraveling is exact: the mean over trajectories obeys the master equation, so that the trajectories and the master equation of chapter 9 must agree within the statistical error. The table compares them after 10 ms for each start. [`checks.py`](checks.py) asserts that they agree within three standard errors for every orbit and for the cloud, and that the emission nodes give the exact mean transverse recoil of each polarization (Appendix B).

<!-- begin starts -->
| start | trajectories, ⟨n⟩ after 10 ms | master equation | difference / standard error |
|---|---|---|---|
| default, 200/30 µK | 9.26 × 10⁻² ± 6.9 × 10⁻³ | 8.12 × 10⁻² | 1.6 |
<!-- end starts -->

*Table V10.1. ⟨n⟩ after 10 ms from the trajectories, with its standard error, and from the master equation, for each start at its own optimum of chapter 9.*
