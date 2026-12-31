# Chapter 15 validation

<!-- begin nav -->
[← 14. Polarization purity](../14_polarization/README.md) · [15. Raman thermometry](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [16. Returned light and lattice power →](../16_light_powers/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The identities of the reading](#a-the-identities-of-the-reading) · [B. The pulse across the core](#b-the-pulse-across-the-core) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The identities of the reading

The checks compare the matrix elements of the recoil with their sum rule and with their limit for small η_R. A thermal distribution gives the ratio of Eq. (15.2) at η_R = 0.05, 0.22 and 0.6. A resonance that moves during the pulse leaves the area of its line unchanged. The transition |1,−1⟩ → |2,+1⟩ vanishes without the hyperfine splitting of the excited level, as its selection rule requires.

## B. The pulse across the core

The pulse is propagated over both internal states and the lowest axial levels of each site. The atoms are held at their distance from the axis. With their radial motion during the pulse the reading of the eight final clouds changes by at most <!--v:th_moving-->0.5<!--/v--> percent. After 1 ms in the dark it changes by at most <!--v:th_delayed-->6<!--/v--> percent.

The spectra of Fig. 15.2, read at the sampled points, give the readings of Fig. 15.3 within 5 percent. The two come from different routines, one on a grid of detunings and one at the points themselves.

## Reproduction

```bash
cd chapters/15_raman_thermometry
python run.py      # results/*.json, about 5 minutes on ten processes, needs the results of chapters 7 and 10 to 13
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
