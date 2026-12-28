# Chapter 45 validation

<!-- begin nav -->
[← 44. Tripods and double EIT](../44_tripods/README.md) · [45. Raman pulses with the light of the lattice](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The strength of the transition](#a-the-strength-of-the-transition) · [B. The atoms of n = 0](#b-the-atoms-of-n--0) · [C. The sweep](#c-the-sweep) · [D. The turned lattice](#d-the-turned-lattice) · [Reproduction](#reproduction)
<!-- end contents -->

## A. The strength of the transition

The program takes κ from the light shift of every sublevel, with the hyperfine structure of both lines and with the terms that rotate against the light. It finds <!--v:kappa_five-->0.02087<!--/v-->. The two D lines with their fine structure alone give <!--v:kappa_closed-->0.02065<!--/v-->.

The whole Hamiltonian of 5S₁/₂ in the light of two turned beams places |1,−1⟩ and |2,−2⟩ 2.69 nm apart at 45°, against 2.65 nm from Eq. (45.4).

The Hamiltonian of the ground level with its hyperfine structure gives the elements of Eq. (A45.7). In a field of 3 G across the fiber it moves |1,−1⟩ → |2,−2⟩ by <!--v:across_whole-->6.2<!--/v--> kHz for C = 0.8, and Eq. (A45.8) by <!--v:across_formula-->6.3<!--/v--> kHz.

## B. The atoms of n = 0

An atom crosses from one radius of the model to the next at once, and the strength of the pulse jumps with it. These jumps excite the carrier. With 64 radii a sweep of 2 ms at 10 mW moves 2.2 × 10⁻⁴ of the atoms in n = 0, with 128 radii 6.5 × 10⁻⁵ and with 256 radii 1.4 × 10⁻⁵. The number falls with the square of the distance between the radii, so that it belongs to the model. The page therefore gives an upper limit.

The atoms in n = 1 do not depend on the radii. Their share is 22.3, 22.4 and 22.3 percent.

## C. The sweep

For an atom at rest the steps of the pulse move the share of Landau and Zener within 0.1 percent.

A second program follows an atom of two levels on classical orbits across the core. It shares only the starting points of the cloud with the first one. For 10 mW in 2 ms it finds <!--v:route_10-->22.9<!--/v--> percent of n = 1, against <!--v:known_10-->22.4<!--/v--> percent. For 20 and 100 mW in 1 ms it finds <!--v:route_20-->23.7<!--/v--> and <!--v:route_100-->49.4<!--/v--> percent, against <!--v:known_20-->23.1<!--/v--> and <!--v:known_100-->51.6<!--/v--> percent.

With the modulator in a lattice beam (Fig. 45.6b) the atoms near the axis are also shifted by the ellipse. The second program finds <!--v:route_red-->23.4<!--/v--> percent of n = 1 on the red side and <!--v:route_blue-->23.8<!--/v--> percent of n = 0 on the blue side. The first one finds <!--v:known_red-->23.5<!--/v--> and <!--v:known_blue-->23.5<!--/v--> percent.

## D. The turned lattice

With parallel polarizations the clouds of Fig. 45.5c repeat the values of [chapter 14](../14_polarization/README.md) within their standard errors.

## Reproduction

```bash
cd chapters/45_lattice_light
python run.py                       # results/*.json
python plots.py                     # images/ and the generated numbers of the pages
python checks.py                    # one line PASS or FAIL per check
```
