# 2. Lattice-site motion

Chapter 1 treats the axial motion as a harmonic oscillator of frequency ω_z, set by the curvature at the bottom of the lattice site. The site itself is the potential U sin²(k_t z) of the standing wave, and its level spacing decreases with the level n by about one lattice-photon recoil energy, E_r = (ħk_t)²/2m, per quantum. The red sideband of each level therefore lies at its own frequency, while the narrow resonance of chapter 0 is only a few kilohertz wide. This chapter replaces the harmonic oscillator with the bound states of the site and re-optimizes the four settings of the three-level model.

![Red sidebands of the lattice site](images/fig1_sidebands.png)

*Figure 2.1. (a) The red-sideband frequency of the lowest twenty axial levels in the harmonic oscillator and in the lattice site. The horizontal bands mark the narrow resonance, centered at δ₊ − δ and of full width γ₊, at the optimum of this chapter (gray) and at that of chapter 1 (hatched). (b) The cooling rate per quantum that the narrow resonance gives each level of the site, Γ V² |G(Δ + δ + ω_n)|² with ω_n the red sideband of the level (chapter 0, Eq. 0.15), at the two optima, and that of every level of the harmonic oscillator at the optimum of chapter 1.*

**Result.** With the four settings re-optimized, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.680<!--/v--> to <!--v:n10-->8.25 × 10⁻⁴<!--/v--> in 10 ms, <!--v:factor-->7.9<!--/v--> times the value of chapter 1, and the axial ground-state population is then <!--v:P0-->0.9994<!--/v-->. At the optimum of chapter 1 the site reaches only <!--v:n10_previous_config-->9.82 × 10⁻²<!--/v-->, so re-optimizing lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain-->119<!--/v-->. The optimum widens the narrow resonance from γ₊/2π = <!--v:width1-->7.80<!--/v--> kHz to <!--v:width2-->17.73<!--/v--> kHz. It then covers the red sidebands of more levels, at the cost of a higher limit (Γ/4Δ)².

<!-- begin optimum -->
| setting | value |
|---|---|
| start: radial and axial temperature, ⟨n⟩ | 200 µK, 30 µK, 1.680 |
| detuning of the control Δ/2π | 104.1 MHz |
| two-photon detuning δ/2π | +25.8 kHz |
| control: Ω_c/2π, power | 11.61 MHz, 0.28 µW |
| probe: Ω_p/2π, power | 0.519 MHz, 1.68 nW |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0447, 1.0727 |
| ⟨n⟩ after 10 ms | 8.25 × 10⁻⁴ |
| population of the axial ground level after 10 ms | 0.9994 |
| stationary ⟨n⟩ | 6.79 × 10⁻⁴ |
<!-- end optimum -->

*Table 2.1. The optimum of the three-level model with the axial motion of the lattice site. The powers are those of a guided LP01 beam that produces the stated Rabi frequency on the fiber axis (chapter 1, Appendix B).*

## 2.1 Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| trap wavelength | 1064 nm | the lattice depth, the axial frequency and the Lamb–Dicke parameter |
| trap beams | two counter-propagating beams of 500 mW each, with the same linear polarization | a standing wave with an antinode intensity of four times the peak intensity of one beam |
| trap beams, stronger | two counter-propagating beams of 1 W each, with the same linear polarization | enters in chapter 16 |
| trap mode | LP01, 1/e² intensity radius 19 µm | the intensity on the fiber axis |
| lattice depth U/h on the axis | 11.19 MHz (536.9 µK) | derived |
| axial trap frequency ω_z/2π | 301.24 kHz | derived from the curvature of the site at its bottom |
| Lamb–Dicke parameter η of one 795 nm photon | 0.110 | derived |
| axial motion, lattice site | bound states of the site U sin²(k_t z) of the standing wave | 46 levels kept; a recoil above them is loss |
| axial motion, lattice site, truncated | the lowest 20 bound states of the site where the atom is, or all of them where the site holds fewer | enters in chapter 9 |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩; probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system; their detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| 795 nm mode, revised | LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of 19 µm | enters in chapter 13 |
| start: internal state, radial/axial temperature, in the lattice site | all atoms in \|1,−1⟩, every other sublevel empty; default 200/30 µK (⟨n⟩ = 1.680); colder 100/15 µK (⟨n⟩ = 0.632); hotter 400/60 µK (⟨n⟩ = 3.969) | the internal state is that of a complete optical pumping, which chapter 12 adds to the model; the axial temperature sets the thermal distribution over the bound levels of the site; the radial temperature acts from chapter 8 |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| excited hyperfine interval | 816.66 MHz | enters in chapter 3 |
| repumping tones | F = 1 repumper σ⁻ along +z; F = 2 repumper σ⁺ along −z | enters in chapter 3 |
| optical setup | one laser; a fiber electro-optic modulator, up to 10 GHz; an acousto-optic modulator passed twice by the backward beam; a quarter-wave plate before the retro-reflecting mirror | enters in chapter 4 |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic shift f_A of either sign, back-reflection R ≤ 0.5 | enters in chapter 4 |
| magnetic field | 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field | enters in chapter 5 |
| magnetic field, optimized | along the fiber axis | enters in chapter 6 |
| trap polarization | linear, transverse to the axis | enters in chapter 5 |
| position of the atoms | on the fiber axis, at the bottom of a lattice site | all atoms share the same dynamics |
| position of the atoms, distributed | Maxwell–Boltzmann in the radial and axial potential at the temperatures of the start | enters in chapter 8 |
| radial motion | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 9 |
| radial motion, followed | classical orbits of the bound atoms, thermal at the radial temperature of the start, a hundred times slower than the axial motion | enters in chapter 10 |
| spontaneous emission | quantum jumps, each with the axial recoil and the transverse recoil of the emitted photon | enters in chapter 10 |
<!-- end parameters -->

*Table 2.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 2.2 Model

The internal states, the fields and the master equation are those of chapter 1 (section 1.2); only the axial motion changes. Its Hamiltonian describes one lattice site,

```math
H_z = \frac{p_z^2}{2m} + U\sin^2(k_t z), \qquad |k_t z| \le \frac{\pi}{2}, \qquad (2.1)
```

with p_z the axial momentum, the depth U/h = <!--v:U-->11.19<!--/v--> MHz, the wave number k_t = 2π/λ_t of the lattice light and the potential held at U beyond the edges of the site. Its eigenstates |n⟩, with energies E_n measured from the lowest, are computed by diagonalization in a basis of harmonic-oscillator states (Appendix A). The model keeps the N = <!--v:N_lattice-->46<!--/v--> lowest levels, which lie below U and are converged in the basis. A recoil into higher levels, which lie close to the top of the site and tunnel to its neighbors, counts as loss. The recoil e^{iη(a + a†)} of every photon, with η the Lamb–Dicke parameter of chapter 1 and a + a† = z/z₀ the position in units of z₀ = (ħ/2mω_z)^{1/2}, is evaluated in the eigenbasis of the site (Appendix B). Here a and a† are the ladder operators of the harmonic oscillator of chapter 1, which serve as a basis, not those of the site. The initial state is thermal over the kept levels, P_n ∝ exp(−E_n/k_BT). Because the levels lie below those of the harmonic oscillator, its mean at 30 µK, ⟨n⟩ = <!--v:nstart-->1.680<!--/v-->, exceeds the <!--v:nstart_prev-->1.615<!--/v--> of chapter 1.

The search runs in four coordinates (Appendix C): the detuning Δ, the probe ratio r, the two-photon detuning δ, and the offset ε of the narrow resonance from the red sideband of the harmonic oscillator, δ₊ = ω_z + δ + ε, which fixes the common power.

## 2.3 Anharmonic red sidebands

In the site, the red sideband of the level n, (E_n − E_{n−1})/h, decreases from <!--v:spacing1-->299.2<!--/v--> kHz for n = 1 and <!--v:spacing2-->297.1<!--/v--> kHz for n = 2 to <!--v:spacing_top-->120.5<!--/v--> kHz for the highest kept level, whereas the harmonic oscillator places every sideband at ω_z/2π = <!--v:harmonic-->301.24<!--/v--> kHz (Fig. 2.1a). Near the bottom of the site the decrease is E_r/h = <!--v:recoil-->2.03<!--/v--> kHz per quantum, as perturbation theory predicts (Appendix A).

The narrow resonance of chapter 1, of width <!--v:width1-->7.80<!--/v--> kHz centered at <!--v:narrow1-->301.3<!--/v--> kHz, covers the red sidebands of the levels n ≤ <!--v:last1-->1<!--/v--> only, within half its width, and the level n = 10 cools <!--v:rate_drop-->28<!--/v--> times more slowly per quantum than n = 1 (Fig. 2.1b). The higher levels of a thermal cloud at 30 µK therefore cool slowly, and the cloud keeps a tail at high n after 10 ms. The optimum of this chapter widens the resonance to <!--v:width2-->17.73<!--/v--> kHz and centers it at <!--v:narrow2-->297.3<!--/v--> kHz, below the harmonic sideband, so that it covers the levels n ≤ <!--v:last2-->6<!--/v-->.

## 2.4 Optimum

![Optimization maps](images/fig2_map.png)

*Figure 2.2. ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio around the optimum (star), with ε and δ held; white lines are contours.*

The optimum moves from Δ/2π = <!--v:Delta_prev-->244.1<!--/v--> MHz and r = <!--v:ratio_prev-->0.0136<!--/v--> in chapter 1 to Δ/2π = <!--v:Delta-->104.1<!--/v--> MHz and r = <!--v:ratio-->0.0447<!--/v-->. The lower detuning widens the narrow resonance, Eq. (0.8), and the stronger probe raises the on-resonance cooling rate, (2η)²Ω_p²/Γ, Eq. (0.21), by a factor of <!--v:probe_gain-->4.5<!--/v-->. The limit (Γ/4Δ)² rises from <!--v:floor_prev-->3.5 × 10⁻⁵<!--/v--> to <!--v:floor-->1.9 × 10⁻⁴<!--/v-->, and the stationary ⟨n⟩ is <!--v:nss-->6.79 × 10⁻⁴<!--/v-->. The optimum is also broader than that of chapter 1: a common change of both powers by 1.6 percent raises ⟨n⟩ after 10 ms by <!--v:power_tol-->10.7<!--/v--> percent, against a factor of <!--v:power_rise_prev-->13<!--/v--> in chapter 1, and over ±12 kHz around the optimum in δ it rises by at most <!--v:delta_flat-->3<!--/v--> percent (Fig. 2.3b, c). Along the scan in the two-photon detuning the other search coordinates are held, so that the optical powers follow the placement of the narrow resonance; it is not a scan at fixed laboratory powers ([Known limitations](../README.md#known-limitations)). The two-photon detuning is therefore determined only to a few kilohertz.

![Cooling at the optimum and its tolerances](images/fig3_optimum.png)

*Figure 2.3. (a) ⟨n⟩ against time at the optimum, and at the optimum of chapter 1 in its harmonic model and in the model of this chapter. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of the powers of the control and the probe, and against the two-photon detuning, around the optimum.*

## 2.5 Initial temperature

<!-- begin starts -->
| | 100/15 µK | 200/30 µK | 400/60 µK |
|---|---|---|---|
| initial ⟨n⟩ | 0.632 | 1.680 | 3.969 |
| Δ/2π (MHz) | 195.0 | 104.1 | 69.6 |
| δ/2π (kHz) | +27.8 | +25.8 | +24.8 |
| Ω_c/2π (MHz) | 15.93 | 11.61 | 9.49 |
| probe ratio r | 0.0216 | 0.0447 | 0.0694 |
| narrow width γ₊/2π (kHz) | 9.55 | 17.73 | 26.49 |
| ⟨n⟩ after 10 ms | 2.28 × 10⁻⁴ | 8.25 × 10⁻⁴ | 1.70 × 10⁻³ |
| stationary ⟨n⟩ | 1.82 × 10⁻⁴ | 6.79 × 10⁻⁴ | 1.56 × 10⁻³ |
| fraction lost in 10 ms | 2.2 × 10⁻⁹ | 5.7 × 10⁻⁸ | 8.7 × 10⁻⁵ |
<!-- end starts -->

*Table 2.3. The optimum for each starting temperature, radial/axial.*

The optimum follows the thermal distribution of each start. The hotter cloud occupies more levels, whose red sidebands spread further, and its optimum widens the narrow resonance to γ₊/2π = <!--v:width_hotter-->26.49<!--/v--> kHz at Δ/2π = <!--v:Delta_hotter-->69.6<!--/v--> MHz. The colder cloud occupies fewer levels, and its optimum narrows the resonance to <!--v:width_colder-->9.55<!--/v--> kHz at Δ/2π = <!--v:Delta_colder-->195.0<!--/v--> MHz, which lowers the limit (Γ/4Δ)². After 10 ms the colder start reaches ⟨n⟩ = <!--v:n10_colder-->2.28 × 10⁻⁴<!--/v--> and the hotter start <!--v:n10_hotter-->1.70 × 10⁻³<!--/v-->. At the settings of the default optimum the two clouds would reach <!--v:at_default_colder-->6.79 × 10⁻⁴<!--/v--> and <!--v:at_default_hotter-->3.28 × 10⁻²<!--/v-->, so re-optimizing for the start lowers ⟨n⟩ after 10 ms by a factor of <!--v:gain_colder-->3.0<!--/v--> for the colder cloud and <!--v:gain_hotter-->19<!--/v--> for the hotter one. The settings must therefore match the temperature of the cloud that the preceding cooling stage delivers.

![Cooling dynamics from the three starts](images/fig4_dynamics.png)

*Figure 2.4. (a) ⟨n⟩ against time from the three starts, each at its own optimum. (b) The populations P_n of the axial levels from the default start at its optimum, at 0, 0.3, 1, 3 and 10 ms. After 10 ms the levels from n = 5 up keep populations of a few 10⁻⁷ each, the remainder of the thermal tail, which together make up <!--v:tail-->18<!--/v--> percent of ⟨n⟩. The small rise at the highest kept level, at populations below 10⁻⁷, results from truncating the motion at that level, and the [validation](VALIDATION.md) bounds its weight.*

## 2.6 Fano profile

<!-- begin fano -->
![Fano profile of the dark state at the optimum](images/fig5_fano.png)

*Figure 2.5. The Fano profile of the dark state at the optimum, built from its resonances. The probe, at the offset ν from its frequency at the optimum, excites the atom through each dressed state with the amplitude A_j(ν) = r_j/(ν − λ_j) (Eq. 2 of [`core/spectrum.py`](../core/spectrum.py)); the amplitudes add to A(ν), and the excitation rate is S(ν) = −2 Im A(ν). (a) Modulus of the amplitude of each resonance and of their sum over the whole spectrum, in units of S₀/2, with S₀ = Ω_p²/Γ the peak rate of the probe transition alone (dotted); the shaded band is the range of (c)–(e). (b) Their phases, those of the response −A_j, which turn by π across each resonance. (c, d) The same around the carrier and the motional sidebands, on a modulus scale that shows the cancellation at the carrier. (e) The spectrum S(ν)/S₀ there, on a logarithmic scale, with its values at the carrier (ν = 0), at the red sideband (ν = +(E₁ − E₀)/ħ, which cools) and at the blue sideband (ν = −(E₁ − E₀)/ħ, which heats); the arrow marks the full width at half maximum of the narrow peak.*

The broad resonance (mostly |2′,0⟩) is the probe transition, shifted by the control; the narrow one (mostly |2,+1⟩) is the F = 2 sublevel of the Λ system, which the control mixes with the excited state. The probe drives all of them from the same state and back, so their amplitudes add before the rate is taken, as those of two resonances do in a Fano profile (a, b). Below the narrow resonance its amplitude and that of the broad one have nearly opposite phases (d). Where their moduli are equal they cancel (c): the atom is dark, and the probe does not excite the carrier. Above the narrow resonance its phase has turned by π, the amplitudes add, and the narrow peak appears. The best cancellation lies at ν/2π = −25.8 kHz, where the moduli are in the ratio 1.000 and the phases 1.000 π apart, and 2|A|/S₀ falls to 1.0 × 10⁻¹¹.

The narrow peak lies at ν/2π = +296.7 kHz, −2.5 kHz from the red sideband at +299.2 kHz. It is 1.00 S₀ high and γ/2π = 17.7 kHz wide (full width at half maximum), 3.1 × 10⁻³ Γ, whereas the probe transition alone is S₀ high and Γ wide. The spectrum is 0.93 S₀ at the red sideband, 1.6 × 10⁻⁴ S₀ at the blue sideband, a ratio of 5770, and 5.7 × 10⁻⁶ S₀ at the carrier (e).
<!-- end fano -->

## 2.7 Discussion

The anharmonicity of the site is a large correction to the model of chapter 1. At the optimum of chapter 1 the narrow resonance addresses only the lowest red sidebands, and the levels above them, which hold much of a thermal cloud at 30 µK, cool slowly. Re-optimizing recovers most of this loss by widening the resonance; the remaining cost is the higher limit (Γ/4Δ)² of a wider resonance at a smaller detuning. The resonance width is therefore set by the spread of the red sidebands over the occupied levels, about nE_r for the level n, and no longer by the cooling time alone. At a fixed temperature about k_BT/ħω_z levels are occupied, so the spread of their red sidebands, about k_BT E_r/ħω_z, falls as the inverse square root of the lattice power, which chapter 16 doubles. The wider resonance also tolerates more of the radial variation of the light shift: it stays within half its width of the red sideband out to r_⊥ = <!--v:r_tol-->2.6<!--/v--> µm from the axis, against <!--v:r_tol_prev-->2.3<!--/v--> µm in chapter 1, and <!--v:inside-->7<!--/v--> percent of a cloud at 200 µK lie within that distance. Chapters 8 to 10 and 14 address the radial distribution of the atoms.

From chapter 3 on, the axial motion is that of the site. Chapter 3 replaces the Λ system by the sixteen sublevels of the D1 line.

The [appendix](APPENDIX.md) gives the derivations, and the [validation](VALIDATION.md) verifies each number.

## Reproduction

```bash
cd 02_lattice_motion
python run.py      # results/*.json for the three starts; about 25 minutes on eight cores, below 0.2 GB per process; needs the results of chapter 1
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
