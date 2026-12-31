# Chapter 41 validation

<!-- begin nav -->
[← 40. Applications of the cooled cloud](../40_uses/README.md) · [41. Experimental sequences](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [42. Noise and its mitigation →](../42_noise/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The table and the model](#a-the-table-and-the-model) · [B. The tuning](#b-the-tuning) · [C. The light of one laser](#c-the-light-of-one-laser) · [D. The pumping light of the Raman cooling](#d-the-pumping-light-of-the-raman-cooling) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The table and the model

The figures of this chapter, the file of the control system and the light of the model come from the same table (`core/sequence.py`). Its checks read the light back from it. The transport covers <!--v:path_mm-->10.5<!--/v--> mm, the integral of half the wavelength times the difference of the two frequencies. It ends with the lattice at rest.

## B. The tuning

The estimate of a laboratory without errors is that of the design, <!--v:design_clock-->0.014<!--/v--> and <!--v:design_stretched-->0.0064<!--/v-->. Moving clouds test the settings that <!--v:found_count-->four<!--/v--> laboratories of each pair find with three runs in each point. For the stretched pair they are the first ones with the second drive less than 2 MHz too low, since the model refuses light below that ([chapter 24](../24_tolerances/README.md#tuning-parameters-of-the-light)). In them the clock pair reaches <!--v:found_clock-->0.015 to 0.018<!--/v--> and the stretched pair <!--v:found_stretched-->0.0078 to 0.0093<!--/v-->, compared with <!--v:eq_clock-->0.016<!--/v--> and <!--v:eq_stretched-->0.0068<!--/v--> in the light of the designs.

## C. The light of one laser

`core/test_one_laser.py` compares `core/one_laser.py` with `core/raman.py`. Two lasers of one frequency each give the same Rabi frequency 34 and 500 GHz below the line. For one modulated laser 500 GHz below it the sum over the pairs of lines agrees with Eq. (A41.2) within 0.01. At 34 GHz the detunings of the pairs differ by a fifth, and the sum is a tenth smaller.

## D. The pumping light of the Raman cooling

The rates of the model add the two circular parts of the pumping light. The program of [chapter 36](../36_raman_cooling/VALIDATION.md#b-one-atom-with-its-whole-density-matrix) follows the density matrix of the atom and uses no such rates. An atom on the axis takes <!--v:whole_cycles-->8<!--/v--> cycles of a pulse and of <!--v:whole_us-->4<!--/v--> µs of resonant pumping light, with Rabi frequencies from 8 to 30 MHz for each circular part. From the axial ground level its ⟨n⟩ rises by <!--v:whole_low-->5<!--/v--> to <!--v:whole_high-->27<!--/v--> percent more than with the rates. The clouds of Fig. 41.5d leave this out.

The light has to be resonant with F = 2 → F′ = 1. Linear light leaves two superpositions of the sublevels of F = 2 dark there, and the field turns them into bright ones. At a detuning of −12 MHz ⟨n⟩ in the density matrix is <!--v:whole_off-->7<!--/v--> times that of the rates, and within 4 MHz the two agree.

The light of [Fig. 41.5](README.md#pulses-from-a-second-laser) is checked against the formula of Appendix D for beams of one line each (`checks.py`).

## Reproduction

```bash
cd chapters/41_sequences
python run.py                       # results/*.json and the tables of the sequences
python plots.py                     # images/ and the generated numbers of the pages
python checks.py
python ../../tools/sequence.py      # the sequences, their phases and lengths
```
