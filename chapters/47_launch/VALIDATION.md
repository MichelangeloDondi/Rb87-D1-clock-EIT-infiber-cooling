# Chapter 47 validation

<!-- begin nav -->
[← 46. Cesium in the same lattice](../46_cesium/README.md) · [47. Launch of the light into the fiber](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The modes](#a-the-modes) · [B. The number of modes](#b-the-number-of-modes) · [C. Light that depends on the angle](#c-light-that-depends-on-the-angle) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The modes

The program projects the field in the plane of the lens on the modes. An integral over the end of the fiber gives the same amplitudes within 10⁻⁵ of the incident field for a focus 2 µm beside the axis (`core/test_launch.py`). The centered beam excites the modes of [`core/modes.py`](../../core/modes.py), which chapter 19 uses.

## B. The number of modes

![The light outside the first mode against the number of modes that the computation keeps, for a Gaussian beam and for the two beams behind an iris](images/figv1_modes.png)

*__Fig. V47.1. The number of modes.__ The share of the guided light outside LP₀₁ against the number of modes LP₀ₘ that the computation keeps. The clouds hold eight (dotted line).*

The clouds hold eight modes of each angular order. They carry <!--v:iris_8-->0.11<!--/v--> percent of the guided light outside LP₀₁ behind the iris, against <!--v:iris_other-->0.16<!--/v--> percent with <!--v:most_modes-->160<!--/v--> modes. For the Gaussian beam the two values are <!--v:gauss_8-->0.8<!--/v--> and <!--v:gauss_other-->1.1<!--/v--> percent. With 24 modes and no loss along the fiber the estimate behind the iris rises by <!--v:more_low-->5<!--/v--> to <!--v:more_high-->11<!--/v--> percent. The highest modes lose the most light on their way ([Appendix D](APPENDIX.md#d-the-loss-of-the-higher-modes)), so that this rise is an upper limit.

## C. Light that depends on the angle

The sites of the atoms lie on <!--v:rings-->24<!--/v--> distances from the axis up to the edge of the cloud and on <!--v:sectors-->6<!--/v--> angles over half of the core. Every site is built in the light of its place, forward and returned, and has the effective Hamiltonian of a site in light that is equally strong everywhere. In light of LP₀₁ the estimate over such places agrees with that over distances within one percent (both in `core/test_launch.py`). With the beams on the axis the clouds of the two programs give <!--v:same_places-->0.0189 ± 0.0008<!--/v--> and <!--v:same_distances-->0.0199 ± 0.0014<!--/v--> on average over the five lengths. The first holds twice the atoms and is the one that the chapter quotes.

In a cloud of 2,192 atoms one atom can set the error. Behind the irises in the fiber of <!--v:hot_mm-->1506.8<!--/v--> mm one atom starts in the axial level n = 9 and stays near it for the whole 10 ms, while it scatters 23 photons. It adds 0.005 to ⟨n⟩ of this cloud, which ends at <!--v:hot_cloud-->0.024 ± 0.005<!--/v-->. The mean over the five lengths is less sensitive to such an atom.

The search for one of the 32 sets was run a second time. It ends at the same settings, and its two clouds agree with the first ones within their errors.

## Reproduction

```bash
cd chapters/47_launch
python run.py optics                # results/optics.json, some seconds on one core
python run.py centered              # results/centered.json, two hours on eight cores
python run.py displaced             # results/displaced.json, two hours on eight cores
python run.py sets                  # results/sets.json, four hours on eight cores, needs the results of chapter 24
python run.py headline              # results/headline.json, from displaced.json
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```
