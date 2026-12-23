# Chapter 18 validation

<!-- begin nav -->
[← 17. A stretched pair in a tilted field](../17_stretched_pair/README.md) · [18. Initial temperature and a second drive tone](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [19. Light in two guided modes →](../19_guided_mode/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The clouds](#a-the-clouds) · [B. The beat of the two tones](#b-the-beat-of-the-two-tones) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The clouds

The final clouds follow <!--v:count_d1-->4,400<!--/v--> atoms on the D1 line and <!--v:count_d2-->2,200<!--/v--> on the D2 line, with 20 axial levels at every temperature. They hold the whole tensor light shift of the D2 line. The searches follow <!--v:count_search-->1,100<!--/v--> atoms in the model with the coherence of the pair alone and with the diagonal part of this shift.

The clouds with two drive tones follow the same atoms with the same random numbers as those with one, in the model of the searches. Their difference has therefore a smaller error than each ⟨n⟩.

## B. The beat of the two tones

The light of the returned beam changes within a beat. The propagator of a time step is the product of four parts, each with the light of its middle. A period of the beat holds a whole number of time steps of 2 µs. The [theory](../../theory/two_probe_tones.md) compares the closed form of ⟨n⟩ with these trajectories.

## Reproduction

```bash
cd chapters/18_initial_temperature
python run.py      # results/*.json, below 0.6 GB per process, needs the results of chapters 10, 12, 13 and 17
python plots.py    # images/ and the generated tables and numbers of README.md, APPENDIX.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```

Each part of a stage is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository. A stage runs alone by its name, and for one cloud as `python run.py starts:D2_tone`.
