# Chapter 26 validation

<!-- begin nav -->
[← 25. Lattice in the LP₀₂ mode](../25_lp02_lattice/README.md) · [26. An optically thick cloud](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [27. Dark states and standing waves →](../27_dark_states/README.md)
<!-- end nav -->

**Contents:**
<!-- begin contents -->
**Contents:** [The effective time](#the-effective-time) · [The march](#the-march) · [What the model leaves out](#what-the-model-leaves-out) · [Reproduction](#reproduction)
<!-- end contents -->

## The effective time

The clouds follow <!--v:count-->1,100<!--/v--> atoms with the probe at a quarter, once and twice its power. The photons that they take obey [Eq. (26.1)](README.md#the-light-along-the-cloud) within <!--v:photon_check-->6<!--/v--> percent. ⟨n⟩ follows the effective time less closely. While the atoms are hot it differs by up to a factor of <!--v:scaling-->2.9<!--/v--> between the powers at the same effective time, since the motion across the core mixes the atoms of the slower cloud for longer. Later the weaker probe settles at a higher ⟨n⟩. The march therefore takes ⟨n⟩ from the clouds at the power that each slice sees.

Between the three powers and below the lowest one ⟨n⟩ of the cold atoms is a + b/f + cf. The other light heats for as long as the cooling by the probe lasts, which gives the second term. The third one stands for the wider resonance of a strong probe.

This leaves one approximation. The last atoms see a probe that grows as the cloud becomes transparent, and they are given the ⟨n⟩ of a constant probe. After 20 ms ⟨n⟩ no longer changes, so that its history does not matter.

## The march

With twice the slices and half the step ⟨n⟩ of the last atoms changes by less than <!--v:finer-->1<!--/v--> percent. For an atom that takes photons at a constant rate the march returns Eq. (26.3).

## What the model leaves out

- The collisions between the atoms of a site, which [chapter 23](../23_density/README.md) adds.
- The photons that an atom scatters and another one absorbs. In a cloud of 10 mm rms length with 6 × 10⁵ atoms this happens to at most <!--v:again_d2_tone-->2<!--/v--> percent of the photons of the design to build now and to <!--v:again_d2_stretched-->11<!--/v--> percent of those of the stretched pair.
- The absorption of the repumper on F = 1 and of the pump. At the optical depth 100 they lose about a fifth and a third of their power on the way through the cold cloud.
- Four-wave mixing, which needs beams along the same direction.

## Reproduction

```bash
cd chapters/26_optical_depth
python run.py      # results/budget.json, below 0.8 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs for one cloud as `python run.py budget:D2_tone`.
