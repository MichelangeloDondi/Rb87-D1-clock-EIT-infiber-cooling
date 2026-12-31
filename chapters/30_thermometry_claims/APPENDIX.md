# Appendix 30. Reading and correction

<!-- begin nav -->
[← 29. Magnetic noise and lattice polarization](../29_field_noise/README.md) · [30. Raman thermometry in impure light](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [31. ⁸⁵Rb in the same lattice →](../31_rubidium85/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The sequence](#a-the-sequence) · [B. The collection](#b-the-collection) · [C. The removal of the atoms in F = 2](#c-the-removal-of-the-atoms-in-f--2) · [D. The factor between the reading and ⟨n⟩](#d-the-factor-between-the-reading-and-n)
<!-- end contents -->

## A. The sequence

*__Table 30.1. The outputs of Fig. 30.1.__ The times count from the end of the cooling. The file [`results/sequence.json`](results/sequence.json) holds the same list for the control system.*

<!-- begin sequence -->
| Output | From (µs) | To (µs) | State |
|---|---|---|---|
| lattice beams | −10000 | 407 | on |
| coils, field along the fiber | −10000 | end | on |
| laser AOM: control | −10000 | 220 | on |
| EOM drive 1: probe | −10000 | 0 | on |
|  | 0 | 20 | falls to zero |
| EOM drive 2: pump | −10000 | 220 | on |
| AOM of the returned beam | −10000 | 220 | on |
| light on F = 2 → F′ = 3 | 230 | 330 | on |
|  | 410 | 460 | on |
|  | 476 | 526 | on |
| Raman beams | 350 | 400 | Blackman pulse |
| Raman synthesizer | −10000 | 335 | first frequency |
|  | 335 | end | frequency of the run |
| light on F = 1 → F′ = 2 | 463 | 473 | on |
| gate of the detector | 410 | 460 | on |
|  | 476 | 526 | on |
<!-- end sequence -->

## B. The collection

During the collection the light moves the populations P of the eight ground sublevels at the rates R of Eq. (13.2), summed over the tones that stay on,

```math
\dot P_f = \sum_g \left(R_{fg} P_g - R_{gf} P_f\right). \qquad (A30.1)
```

The solution P(t) = exp(Mt)P(0) gives the share of the atoms of each sublevel that ends in the addressed sublevel after 200 µs, and its integral the photons that each atom scatters. One photon of the D2 line adds 0.0175 quanta on the axis. The dark state has become the addressed sublevel before, since the probe falls to zero in 20 µs. This is long against the inverse light shift, about 0.5 µs, and short against the scattering of the addressed sublevel.

## C. The removal of the atoms in F = 2

An atom in |2,+2⟩ that absorbs σ⁺ light on the line to |3′,+3⟩ falls back into |2,+2⟩. It is followed as a two-level atom with a classical motion along the fiber. In the ground state the lattice pulls it to the antinode, and in |3′,+3⟩ it pushes it away. Each absorbed photon adds the recoil along the light and each emitted one a recoil in a random direction. The atoms start in the axial ground level at the distances from the axis of the cooled cloud.

The light lies above the line of the free atom, so that atoms on the way out of a site come into resonance. An atom counts as free when its energy exceeds the depth of the site. For an atom at the velocity v the light of the count has lost the factor 1/(1 + 4(kv)²/Γ²).

## D. The factor between the reading and ⟨n⟩

The factor of the second statement is the ratio of ⟨n⟩ of all the atoms at the end of the cooling to the exact reading after the collection. It is taken at every extinction ratio above 20 dB and at both orientations of the ellipse. The page quotes the mean of these values and half of their range. The counting noise comes from <!--v:trials-->400<!--/v--> simulated spectra with binomial counts, at the 18 points of chapter 15 and two points of background.
