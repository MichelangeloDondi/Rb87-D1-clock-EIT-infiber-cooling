# Chapter 35 validation

<!-- begin nav -->
[← 34. Two and three cooling channels](../34_cooling_channels/README.md) · [35. Raman thermometry by repeated pulses](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [36. Raman sideband cooling of the same cloud →](../36_raman_cooling/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. One cycle on an atom at rest](#a-one-cycle-on-an-atom-at-rest) · [B. The number of radii](#b-the-number-of-radii) · [Reproduction](#reproduction)
<!-- end contents -->

## A. One cycle on an atom at rest

`checks.py` compares one cycle on atoms at rest with the single pulses of `core/raman.py`. An atom in n = 1 stays when every one of the three pulses leaves it, so that the share of the atoms counted is one less the product of the probabilities to stay. Both agree within the noise of the trajectories.

The light between the pulses acts for 60 µs in this test, so that no coherence is left between them. In the train it acts for 2 µs. Near the axis the lattice moves its line, and an atom keeps a part of its coherence. The phase of the beams then has an effect. With a phase that starts again with every pulse, as in the figures, the train counts <!--v:phase_again-->95.0<!--/v--> percent of the atoms in n = 1. With a synthesizer that keeps its phase while the beams are off it counts <!--v:phase_kept-->93.4<!--/v--> percent.

## B. The number of radii

An atom crosses from one radius of the model to the next at once, and the Rabi frequency jumps with it. With 24 radii these jumps excite the carrier, and 0.4 percent of the atoms in n = 0 leave during twelve cycles. With 128 radii, the number of this chapter, one atom of 1,800 leaves.

## Reproduction

```bash
cd chapters/35_repeated_pulses
python run.py                       # results/*.json, one hour on eight processes, below 0.8 GB each
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

Every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
