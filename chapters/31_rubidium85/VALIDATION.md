# Chapter 31 validation

<!-- begin nav -->
[← 30. Raman thermometry in impure light](../30_thermometry_claims/README.md) · [31. ⁸⁵Rb in the same lattice](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [32. Light with free tones →](../32_free_tones/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The levels](#a-the-levels) · [B. The scattering rates](#b-the-scattering-rates) · [C. The models of the clouds](#c-the-models-of-the-clouds) · [D. ⁸⁷Rb with the same code](#d-⁸⁷rb-with-the-same-code) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The levels

Without the lattice the energies of the twelve ground sublevels agree with the Breit–Rabi formula within 0.001 Hz at 30 G. The decay rates of every excited sublevel add to the natural linewidth. In the lattice and in a tilted field the energies agree with those of `core/product_states.py` within 0.001 MHz (`core/test_isotope.py`).

## B. The scattering rates

This program writes the atom in the product states of the orbital, the electronic and the nuclear angular momentum, and shares only the constants with the model. For four settings of ⁸⁵Rb on both lines its rates between the ground sublevels agree with those of the model within <!--v:rates_gap-->0.01<!--/v--> percent. The same code gives this agreement for ⁸⁷Rb.

## C. The models of the clouds

The trajectories of the moving clouds hold the numerics of the earlier chapters. With 64 radii in place of 40, 20 axial levels in place of 16 and half the time step the stretched pairs end at <!--v:finer_d1_stretched-->0.016<!--/v--> on the D1 line and <!--v:finer_d2_stretched-->0.024<!--/v--> on the D2 line. The same atoms give <!--v:base_d1_stretched-->0.016<!--/v--> and <!--v:base_d2_stretched-->0.023<!--/v--> with the numerics of the chapter.

The block model keeps the probe and the control coherent on their pair alone. It gives <!--v:block_d1_stretched-->0.015<!--/v--> and <!--v:block_d2_stretched-->0.024<!--/v-->. The searches of these pairs begin in the block model. One round in the whole model follows on the D1 line, and three follow on the D2 line. The clock pair and the end pair, near zero field, are optimized in the whole model alone.

## D. ⁸⁷Rb with the same code

The isotope is one value in `config.py`. With the value for ⁸⁷Rb the program repeats the cloud of [chapter 10](../10_trajectories/README.md) and passes the tests of its levels, rates and trajectories.

## Reproduction

```bash
cd chapters/31_rubidium85
python run.py                       # results/*.json, below 0.8 GB per process
RUN_ISOTOPE=87 python run.py levels # the lines of the other isotope
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```

Every search and every cloud is saved in `units/` when it ends, so that a stopped run resumes there. The folder is not in the repository.
