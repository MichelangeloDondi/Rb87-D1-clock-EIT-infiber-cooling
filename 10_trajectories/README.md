# 10. Quantum trajectories

Chapters 1 to 9 follow the density matrix of the atoms, which is the average over many atoms. This chapter follows single atoms. The master equation of chapter 9 is unraveled into quantum trajectories, in which each spontaneous photon is a discrete event, a quantum jump that carries its recoil ([`core/trajectories.py`](../core/trajectories.py)). The mean over the trajectories reproduces the master equation, which tests both. The trajectories also give what the master equation averages away: the number of photons each atom scatters, and the radial heating by the transverse recoil of these photons.

**Result.** At the default optimum of chapter 9, <!--v:count-->1600<!--/v--> trajectories, <!--v:per_orbit-->400<!--/v--> for each of the <!--v:orbits-->4<!--/v--> radial orbits of the cloud, give ⟨n⟩ = <!--v:n10-->9.26 × 10⁻²<!--/v--> ± <!--v:sem-->6.9 × 10⁻³<!--/v--> after 10 ms, against <!--v:master-->8.12 × 10⁻²<!--/v--> from the master equation. The settings are those of chapter 9 and are not optimized again, because the unraveling reproduces the master equation; Sect. 10.3 estimates how much the radial heating, which it adds, would move the result.

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 2.245 |
| detuning of the control Δ/2π | 38.5 MHz |
| two-photon detuning of the tones δ/2π, and between the light-shifted clock states δ_eff/2π | +1.9 kHz, +15.8 kHz |
| control: Ω_c/2π | 9.23 MHz |
| probe: Ω_p/2π | 2.312 MHz |
| probe ratio r = Ω_p/Ω_c, placement p | 0.2505, 1.9384 |
| acousto-optic shift f_A, back-reflection R | −975.0 MHz, 0.5000 |
| electro-optic modulator: f_EOM, index β | 7809.7 MHz, 1.0498 |
| forward power at the atoms | 0.322 µW |
| repumpers: detunings from \|1,+1⟩ → \|1′,0⟩ and \|2,−1⟩ → \|1′,0⟩ | +1830.2 MHz, −119.8 MHz |
| ⟨n⟩ after 10 ms | 8.12 × 10⁻² |
| population of the axial ground level after 10 ms | 0.9368 |
| stationary ⟨n⟩ | 7.40 × 10⁻² |
<!-- end optimum -->

*Table 10.1. The optimum of chapter 9, at which the trajectories are computed.*

## 10.1 Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| trap wavelength | 1064 nm | the lattice depth, the axial frequency and the Lamb–Dicke parameter |
| trap beams | two counter-propagating beams of 500 mW each, with the same linear polarization | a standing wave with an antinode intensity of four times the peak intensity of one beam |
| trap beams, stronger | two counter-propagating beams of 1 W each, with the same linear polarization | enters in chapter 14 |
| trap mode | LP01, 1/e² intensity radius 19 µm | the intensity on the fiber axis |
| lattice depth U/h on the axis | 11.19 MHz (536.9 µK) | derived |
| axial trap frequency ω_z/2π | 301.24 kHz | derived from the curvature of the site at its bottom |
| Lamb–Dicke parameter η of one 795 nm photon | 0.110 | derived |
| axial motion, lattice site | bound states of the site U sin²(k_t z) of the standing wave | 46 levels kept; a recoil above them is loss |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩; probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system; their detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| 795 nm mode, revised | LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of 19 µm | enters in chapter 11 |
| start, radial/axial temperature, in the lattice site | \|1,−1⟩; default 200/30 µK (⟨n⟩ = 1.680); colder 100/15 µK (⟨n⟩ = 0.632); hotter 400/60 µK (⟨n⟩ = 3.969) | the axial temperature sets the thermal distribution over the bound levels of the site; the radial temperature acts from chapter 8 |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| excited hyperfine interval | 816.66 MHz | the sixteen sublevels of the D1 line |
| repumping tones | F = 1 repumper σ⁻ along +z; F = 2 repumper σ⁺ along −z | return the atom to the clock pair; their detunings and powers are settings |
| optical setup | one laser; a fiber electro-optic modulator, up to 10 GHz; an acousto-optic modulator passed twice by the backward beam; a quarter-wave plate before the retro-reflecting mirror | the frequencies, powers and polarizations of the four tones |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic shift f_A of either sign, back-reflection R ≤ 0.5 | optimized with the detuning and the forward power |
| magnetic field, optimized | along the fiber axis | a setting of the search, which shifts the second dark resonance against the first |
| trap polarization | linear, transverse to the axis | no vector light shift; the Stark shift is diagonalized with the hyperfine and Zeeman terms |
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | the light shifts and Rabi frequencies vary across the cloud |
| radial motion | classical, thermal at the radial temperature of the start, a hundred times slower than the axial motion | each atom sees the cooling averaged over the area of the core that its radial energy reaches |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | trajectories of single atoms, and the radial heating by the transverse recoil |
<!-- end parameters -->

*Table 10.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 10.2 Unraveling

The state of one atom is a vector in one block of the generator of chapter 9: the internal sublevels of the block times the axial levels of the site. Between two jumps it evolves under the non-Hermitian Hamiltonian H − iK/2 of the block, and its norm decays at the total emission rate. When the norm falls to a random number drawn at the previous jump, a photon is emitted. Its channel, the decay into one ground sublevel with one direction of emission, is drawn with its probability, and the state jumps to the normalized result. A recoil that would take the atom above the kept axial levels removes it, as in the master equation. Each atom starts in |1,−1⟩ with an axial level drawn from the thermal distribution of its orbit (Appendix A).

The axial part of the recoil is in the jump operator, as in the master equation. The transverse part, ħk√(1 − u²) for a photon emitted with the cosine u on the fiber axis, adds on average E_R(1 − u²) to the radial energy, with E_R = h²/(2mλ²) the recoil energy of a 795 nm photon; the absorbed photons travel along the fiber and give no transverse momentum (Appendix B).

## 10.3 Trajectories

<!-- begin trajectories -->
![Quantum trajectories](images/fig1_trajectories.png)

*Figure 10.1. Trajectories from the default initial temperature at the default optimum of chapter 9. (a) ⟨n⟩ against time: the mean of 1600 trajectories over the cloud, with its standard error (band), the master equation (dashed), and five single trajectories of the innermost orbit. (b) The number of spontaneous photons of each trajectory in 10 ms. (c) The radial energy that each trajectory gains in 10 ms from the transverse recoil.*

After 10 ms the trajectories give ⟨n⟩ = 9.26 × 10⁻² ± 6.9 × 10⁻³ for the cloud, against 8.12 × 10⁻² from the master equation. An atom scatters 61.0 spontaneous photons in 10 ms on average, and the transverse recoil of these photons raises its radial energy by 7.36 µK on average, against a radial temperature of 200 µK. With the slope of ⟨n⟩ after 10 ms against the radial energy taken from the orbits of chapter 9, this heating changes ⟨n⟩ after 10 ms of the cloud by about −2.2 × 10⁻³, 0.3 times the standard error of the trajectories.
<!-- end trajectories -->

## 10.4 Discussion

The trajectories reproduce the cooling of the master equation atom by atom, and they quantify the one effect that the master equation of the axial motion leaves out, the radial heating by the scattered photons. Part IV adds the options of the apparatus to the model of Part III.

The derivations are given in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 10_trajectories
python run.py      # results/trajectories.json; needs the results of chapter 9
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
