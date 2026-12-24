# Appendix 21. The anti-trapped excited state

<!-- begin nav -->
[← 20. Loading and transport](../20_transport/README.md) · [21. The anti-trapped excited state](README.md) · [All chapters](../../README.md#chapters) · [Index](../../docs/INDEX.md) · [22. The trapping wavelength →](../22_trapping_wavelength/README.md)
<!-- end nav -->

## A. The excited potential in the master equation

The model describes the axial motion by the levels |n⟩ of the site of the ground state, for every internal sublevel. An excited sublevel then moves in U S(z) above its light shift at the antinode. Eq. (21.1) asks for −Ĥ_St S(z) in its place. The difference is a term that acts on the internal and on the axial state together,

```math
\hat W \otimes \hat S, \qquad \hat W = -\left(\hat H_\mathrm{St} + U\right), \qquad \hat S_{nn'} = \langle n|\sin^2(k_\mathrm{t}z)|n'\rangle. \qquad (A1)
```

On the D1 line Ĥ_St is the same number for every sublevel. On the D2 line it is the matrix of the scalar and of the tensor light shift ([Appendix A of chapter 11](../11_d2_line/APPENDIX.md#a-the-hamiltonian-of-5p₃₂)), in the eigenstates of the field and the lattice. In a harmonic site the mean of Ŝ in the axial level n is

```math
\hat S_{nn} \simeq \left(n + \frac{1}{2}\right)\left(\frac{E_r}{U}\right)^{1/2}, \qquad E_r = \frac{(\hbar k_\mathrm{t})^2}{2m}. \qquad (A2)
```

An atom in the axial ground level therefore sees the transition <!--v:shift_0-->0.21<!--/v--> MHz below its frequency at the antinode on the D1 line. Each further quantum adds <!--v:shift_step-->0.42<!--/v--> MHz. These shifts are small beside the detuning of <!--v:Delta_d1-->38<!--/v--> MHz. The elements of Ŝ between different levels change n by two or more during an excitation. They cause the difference between the whole potential and its mean in the test of the [chapter](README.md#the-change-of-the-mean-occupation).

## B. The atoms at rest

<!-- begin rest -->
| Cloud | Excited potential | 0 µm | 4 µm | 8 µm | 11 µm | 14 µm | 16.5 µm |
|---|---|---|---|---|---|---|---|
| D2, clock pair, second EOM tone | of the ground state | 0.070 | 0.042 | 0.017 | 0.031 | 0.039 | 2.8 |
| D2, clock pair, second EOM tone | own | 0.067 | 0.040 | 0.017 | 0.033 | 0.030 | 2.8 |
| D1, clock pair, no pump | of the ground state | 0.039 | 0.023 | 0.0081 | 0.036 | 0.39 | 1.6 |
| D1, clock pair, no pump | own | 0.038 | 0.022 | 0.0083 | 0.038 | 0.45 | 1.7 |
| D1, stretched pair | of the ground state | 0.040 | 0.023 | 0.0039 | 0.023 | 0.25 | 1.7 |
| D1, stretched pair | own | 0.039 | 0.023 | 0.0041 | 0.024 | 0.30 | 1.8 |
| D2, stretched pair | of the ground state | 0.019 | 0.013 | 0.0063 | 0.0060 | 0.90 | 3.0 |
| D2, stretched pair | own | 0.019 | 0.012 | 0.0066 | 0.0067 | 0.84 | 3.0 |
<!-- end rest -->

*Table 21.1. ⟨n⟩ after 10 ms of atoms at rest, with the excited sublevels in the potential of the ground state and in their own.*
