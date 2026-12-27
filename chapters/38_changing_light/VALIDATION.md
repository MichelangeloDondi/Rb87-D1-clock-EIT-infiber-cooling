# Chapter 38 validation

<!-- begin nav -->
[← 37. The best scheme for each condition](../37_best_scheme/README.md) · [38. Light that changes during the cooling](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [39. A lattice of circular light →](../39_circular_lattice/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. A program that changes nothing](#a-a-program-that-changes-nothing) · [B. The number of intervals](#b-the-number-of-intervals) · [C. The estimate against the clouds](#c-the-estimate-against-the-clouds) · [Reproduction](#reproduction)
<!-- end contents -->

## A. A program that changes nothing

With **a** = 0 every interval has the same light. The clouds of the stretched pair then end at <!--v:zero_stretched-->0.0066<!--/v--> and those of the clock pair at <!--v:zero_clock-->0.012<!--/v-->. Constant light without intervals gives <!--v:same_c_stretched-->0.0066<!--/v--> and <!--v:same_c_clock-->0.012<!--/v--> with the same atoms.

## B. The number of intervals

A program changes in steps in both models. With sixteen intervals in place of eight the estimate of every program changes by at most <!--v:finer_estimate-->5<!--/v--> percent. The clouds of the two programs of Fig. 38.1 then end at <!--v:fine_stretched-->0.0038<!--/v--> and <!--v:fine_clock-->0.0095<!--/v-->, against <!--v:same_r_stretched-->0.0040<!--/v--> and <!--v:same_r_clock-->0.0094<!--/v--> with the same atoms.

## C. The estimate against the clouds

The searches use the estimate, and every value of ⟨n⟩ in Fig. 38.3 is that of a cloud. A cloud ends at <!--v:ratio_low-->1.0<!--/v--> to <!--v:ratio_high-->1.7<!--/v--> times its estimate, in constant light and with a program alike. The gain of the program in the clouds is <!--v:gain_stretched_default-->40<!--/v--> percent for the stretched pair and <!--v:gain_clock_default-->20<!--/v--> percent for the clock pair. The estimate gives <!--v:gain_estimate_stretched-->8<!--/v--> and <!--v:gain_estimate_clock-->10<!--/v--> percent.

## Reproduction

```bash
cd chapters/38_changing_light
python run.py                       # results/*.json, below 1.8 GB per process
python plots.py                     # images/ and the generated numbers of the pages
python checks.py
```
