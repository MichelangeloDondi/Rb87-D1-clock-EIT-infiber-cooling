# Chapter 25 validation

<!-- begin nav -->
[← 24. Tolerances and tuning](../24_tolerances/README.md) · [25. Lattice in the LP₀₂ mode](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [26. An optically thick cloud →](../26_optical_depth/README.md)
<!-- end nav -->

**Contents:**
<!-- begin contents -->
**Contents:** [The radius of the modes](#the-radius-of-the-modes) · [The clouds](#the-clouds) · [What the model leaves out](#what-the-model-leaves-out) · [Reproduction](#reproduction)
<!-- end contents -->

## The radius of the modes

Eq. (25.1) treats the wall as a plane film, for the mean of the two polarizations of the fundamental mode. The exact HE₁₁ mode of a glass tube in vacuum follows from the eight boundary conditions of the fields at the two faces of the glass. Its radius agrees with Eq. (25.1) within 0.03 percent for walls from 0.25 to 0.9 µm. The core of the fiber has cusps and a cladding, which the tube leaves out. They hold the light in the core and change its radius little.

## The clouds

The cloud in LP₀₁ with the cooling light of 19 µm is that of its chapter. The clouds in LP₀₂ take the code of [chapter 19](../19_guided_mode/README.md) with the whole power in one mode.

The atoms start at 200/30 µK in both modes, bound in the lobe. The lobe is narrower than the LP₀₁ lattice, so that the same number of atoms collides more often. The clouds hold one atom in each site.

## What the model leaves out

- The other modes that a real launch excites, which beat with LP₀₂ along the fiber as the share in LP₀₁ does.
- The transport into the core, where a lattice in LP₀₂ widens into two rings of light below the fiber tip.
- The loss of LP₀₂ in this fiber, which has not been measured.

## Reproduction

```bash
cd chapters/25_lp02_lattice
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs for one cloud as `python run.py lobe:D2_tone`.
