# Chapter 44 validation

<!-- begin nav -->
[← 43. Estimators of the axial occupation](../43_claims/README.md) · [44. Tripods and double EIT](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [45. Raman pulses with the light of the lattice →](../45_lattice_light/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The closed forms](#a-the-closed-forms) · [B. The four-level atom in motion](#b-the-four-level-atom-in-motion) · [C. The searches](#c-the-searches) · [D. The two branches](#d-the-two-branches) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The closed forms

Three tripods with a dark point on the blue sideband or between two red sidebands were compared with the maximum of 1/|D|² from Eq. (A44.2). Equation (44.2) gives the resonances within <!--v:peak_gap-->2<!--/v--> kHz and Eq. (A44.4) their widths within <!--v:width_gap-->2<!--/v--> percent.

`core/tripod.py` also solves the master equation of the four sublevels for its stationary state. An atom that decays to |2⟩ or |3⟩ returns to |e⟩ until it falls into |1⟩, so that the population of |e⟩ exceeds the closed form by the inverse of the branching ratio to |1⟩. With this factor the two agree within <!--v:density_gap-->5<!--/v--> percent on every resonance.

## B. The four-level atom in motion

The master equation with seven axial levels gives ⟨n⟩ = <!--v:four_one-->4.1 × 10⁻⁴<!--/v--> for one control at 80 MHz. The limit (Γ/4Δ)² is 3.2 × 10⁻⁴, to which the recoil of the emitted photons adds. The population of the highest level stays below 10⁻⁶.

## C. The searches

Every search of Fig. 44.3 starts from the settings of chapter 34 and from tripods in which the second control is strong. A second round starts from the neighboring points and from the other schemes, until no such start lies lower. The best point of each scheme is then the start of a search over the whole box by covariance matrix adaptation. It lowers no estimate by more than <!--v:wide_gain-->8<!--/v--> percent.

The estimate lies below the moving clouds for every scheme. With the second control the clouds reach <!--v:more_control-->0.0099<!--/v-->, where the estimate gives <!--v:w_d1_upper-->0.0076<!--/v-->. With one control the clouds reach <!--v:again-->(1.519 ± 0.035) × 10⁻²<!--/v--> at the settings of the wide search and <!--v:known-->(1.397 ± 0.041) × 10⁻²<!--/v--> at those of chapter 34, whose estimates agree within 2 percent. The pages quote the lower one.

## D. The two branches

The maxima of the rate in Fig. 44.4 lie within <!--v:apart_one-->6<!--/v--> kHz of Eq. (A44.7) for one control and within <!--v:apart_upper-->14<!--/v--> kHz for two, up to 14 µm from the axis.

The lower ⟨n⟩ requires the coherence of three sublevels. With the second control 300 kHz below or above its best frequency the estimate rises to <!--v:away_low-->0.026<!--/v--> and <!--v:away_high-->0.019<!--/v-->, although its light shifts are nearly the same. Without it the other settings of the tripod give <!--v:away_off-->0.015<!--/v-->.

## Reproduction

```bash
cd chapters/44_tripods
python run.py                       # results/*.json
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```
