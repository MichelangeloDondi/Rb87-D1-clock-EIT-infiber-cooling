# Appendix 27. Dark states and standing waves

<!-- begin nav -->
[← 26. Optically thick cloud](../26_optical_depth/README.md) · [27. Dark states and standing waves](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [28. Wavelength and power of the lattice →](../28_lattice_map/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The states of an atom at rest](#a-the-states-of-an-atom-at-rest) · [B. The splitting of the two pairs](#b-the-splitting-of-the-two-pairs) · [C. A standing wave of the control](#c-a-standing-wave-of-the-control)
<!-- end contents -->

## A. The states of an atom at rest

Between two photons the internal state follows the effective Hamiltonian

```math
H_\mathrm{eff} = H - \frac{i\hbar}{2} K, \qquad (A1)
```

with H the sublevels, their light shifts and the two coherent tones in the frame that rotates with them, and K the rates of decay and of excitation. The recoil of the photons is left out here, so that each eigenstate has one axial level. An eigenvalue E gives the rate at which the light excites its state,

```math
W = -\frac{2}{\hbar} \mathrm{Im}~E. \qquad (A2)
```

Eight of the eigenstates decay slowly. They hold the ground sublevels with a small part of the excited ones. For the dark state of the pair W is the rate of the photons that heat a cold atom.

## B. The splitting of the two pairs

The energies of the sublevels of 5S₁/₂ follow from the Breit–Rabi formula. With ν_hfs the hyperfine splitting and x = 2μ_B B/(hν_hfs), up to the small moment of the nucleus,

```math
\nu(2,m) - \nu(1,m') \simeq \nu_\mathrm{hfs}\left[1 + \frac{m + m'}{4}x + \frac{x^2}{2} - \frac{m^2 + m'^2}{16}x^2\right]. \qquad (A3)
```

Both pairs have m + m′ = 2, so that their splittings are the same to first order. They differ in m² + m′², which is 2 for |1,+1⟩ and |2,+1⟩ and 4 for |1,0⟩ and |2,+2⟩. The splittings then differ by ν_hfs x²/8, <!--v:quadratic-->0.12<!--/v--> MHz at 29 G. With the moment of the nucleus and the light shifts it is <!--v:second_MHz-->0.14<!--/v--> MHz on the axis.

## C. A standing wave of the control

The control runs along +z with the amplitude 1 and back with the amplitude ρ^1/2 e^{iφ}. An atom absorbs one of its photons with the operator

```math
e^{ikz} + \rho^{1/2} e^{i\varphi} e^{-ikz}, \qquad (A4)
```

which takes the place of e^{ikz} in the coherent tone. The phase φ at the center of a site advances by 2k times the period of the lattice from one site to the next, 1.36 turns at 780 nm. The atoms are therefore distributed evenly over six phases.
