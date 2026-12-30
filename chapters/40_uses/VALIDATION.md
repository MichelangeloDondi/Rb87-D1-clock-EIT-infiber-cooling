# Chapter 40 validation

<!-- begin nav -->
[← 39. Circularly polarized lattice](../39_circular_lattice/README.md) · [40. Applications of the cooled cloud](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [41. Experimental sequences →](../41_sequences/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The release](#a-the-release) · [Reproduction](#reproduction) · [References](#references)
<!-- end contents -->

## A. The release

The velocity distribution of a thermal cloud after a sudden release has the temperature of a harmonic oscillator, (ħω_z/2k_B) coth(ħω_z/2k_BT). The mean over the sites of the cloud as loaded gives <!--v:T_loaded-->30<!--/v--> µK. The distributions after a slow release agree with Eq. (A40.2) for a thermal cloud.

The atoms of [1] had 100 ± 20 nK after EIT cooling and a slow release from a lattice in free space, with ⟨n⟩ = 0.07 ± 0.04. The cloud of this chapter has a lower ⟨n⟩ and a lattice of a longer wavelength, whose recoil is smaller. Its <!--v:T_low-->75<!--/v--> nK are consistent with this measurement.

## Reproduction

```bash
cd chapters/40_uses
python run.py                       # results/*.json, less than a minute
python plots.py                     # images/ and the generated numbers of the pages
python checks.py
```

## References

1. C. Huang, S. Chai, and S.-Y. Lan, Phys. Rev. A **103**, 013305 (2021).
