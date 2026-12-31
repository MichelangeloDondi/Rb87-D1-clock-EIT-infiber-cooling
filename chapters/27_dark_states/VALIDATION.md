# Chapter 27 validation

<!-- begin nav -->
[← 26. Optically thick cloud](../26_optical_depth/README.md) · [27. Dark states and standing waves](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [28. Wavelength and power of the lattice →](../28_lattice_map/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [The states](#the-states) · [The clouds](#the-clouds) · [Reproduction](#reproduction)
<!-- end contents -->

## The states

The rate of the dark state of the pair, Eq. (A2), is that of the photons of a cold atom at rest with the recoil left out. The slowest other state of each cloud determines how long an atom can stay outside the pair. The clouds that start evenly in the eight sublevels reach the same ⟨n⟩ as those that start in the pair ([chapter 17](../17_stretched_pair/README.md#the-moving-cloud)).

## The clouds

The clouds follow <!--v:count-->2,200<!--/v--> atoms, or half as many in impure light, in the model with every coherence. All the points of a figure hold the same atoms with the same random numbers. The first point of Fig. 27.4b has no light running back.

In a standing wave the intensity of the control at the site causes the change. An atom at rest at the two extreme phases stays within <!--v:scaled_most-->20<!--/v--> percent of the ⟨n⟩ that it has without light running back, when the control has the amplitude of that phase.

The test without the coherence keeps the σ⁻ light of the control on |2,+2⟩ and takes it as a rate and a light shift. The model refuses this treatment elsewhere, since the two pairs lie within 0.2 MHz of the same resonance.

## Reproduction

```bash
cd chapters/27_dark_states
python run.py      # results/*.json, below 0.8 GB per process, needs the results of chapters 10, 13 and 17
python plots.py    # images/ and the generated numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs for one cloud as `python run.py standing:D2_tone`.
