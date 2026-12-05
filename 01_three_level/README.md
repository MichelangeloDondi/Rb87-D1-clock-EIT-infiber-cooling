# 1. The three-level model

This chapter applies the theory of chapter 0 to the Λ system formed by the clock states of ⁸⁷Rb and one excited sublevel of the D1 line, in the 1064 nm lattice of the fiber. It solves the master equation with the exact recoil operator, establishes where the closed forms of chapter 0 hold at the Lamb–Dicke parameter of the lattice, and determines the detuning, the two-photon detuning and the two powers that minimize the mean axial occupation ⟨n⟩ after 10 ms.

**Result.** With the four settings free and optimized with the master equation, the axial motion cools from ⟨n⟩ = <!--v:nstart-->1.615<!--/v--> to <!--v:n10-->1.04 × 10⁻⁴<!--/v--> in 10 ms, and to <!--v:nss-->8.42 × 10⁻⁵<!--/v--> in the stationary state (Table 1.1, Fig. 1.1). The closed forms locate the optimum correctly, but at the Lamb–Dicke parameter of the lattice they overestimate the cooling rate and underestimate the stationary occupation.

<!-- begin optimum -->
| setting | value |
|---|---|
| detuning of the control Δ/2π | 244.1 MHz |
| two-photon detuning δ/2π | +30.77 kHz |
| control: Ω_c/2π, power | 18.02 MHz, 0.68 µW |
| probe: Ω_p/2π, power | 0.245 MHz, 0.37 nW |
| probe ratio r = Ω_p/Ω_c, placement p | 0.0136, 1.1025 |
| ⟨n⟩ after 10 ms | 1.04 × 10⁻⁴ |
| stationary ⟨n⟩ | 8.42 × 10⁻⁵ |
<!-- end optimum -->

*Table 1.1. The optimum of the three-level model. The powers are those of a guided LP01 beam that produces the stated Rabi frequency on the fiber axis (Appendix B); the probe ratio r and the placement p are defined in section 0.7.*

## 1.1 Parameters

<!-- begin parameters -->
| quantity | value | in this chapter |
|---|---|---|
| trap wavelength | 1064 nm | the lattice depth, the axial frequency and the Lamb–Dicke parameter |
| trap beams | two counter-propagating beams of 500 mW each, with the same linear polarization | a standing wave with an antinode intensity of four times the peak intensity of one beam |
| trap mode | LP01, 1/e² intensity radius 19 µm | the intensity on the fiber axis |
| lattice depth U/h on the axis | 11.19 MHz (536.9 µK) | derived |
| axial trap frequency ω_z/2π | 301.24 kHz | derived; the motion is harmonic |
| Lamb–Dicke parameter η of one 795 nm photon | 0.110 | derived |
| axial levels below the depth | 37 | the axial levels kept; a recoil above them is loss |
| cooling transition | D1 line, 794.98 nm, Γ/2π = 5.75 MHz | the Λ system \|1,−1⟩, \|2,+1⟩, \|2′,0⟩ |
| control and probe | control σ⁻ along +z on \|2,+1⟩ → \|2′,0⟩; probe σ⁺ along −z on \|1,−1⟩ → \|2′,0⟩ | the two fields of the Λ system; their detunings and powers are the four settings |
| 795 nm mode | LP01 with the 1/e² intensity radius of the 1064 nm mode, 19 µm, as an assumption | the Rabi frequency per unit power |
| 795 nm mode, revised | LP01 of the fiber whose 1064 nm mode has a 1/e² intensity radius of 19 µm | enters in chapter 10 |
| start | thermal axial state at 30 µK (⟨n⟩ = 1.615) in \|1,−1⟩ | the initial state |
| cooling time | 10 ms | the figure of merit ⟨n⟩ after this time |
| excited hyperfine interval | 816.66 MHz | enters in chapter 2 |
| repumping tones | F = 1 repumper σ⁻ along +z; F = 2 repumper σ⁺ along −z | enters in chapter 2 |
| optical setup | one laser; a fiber electro-optic modulator, up to 10 GHz; an acousto-optic modulator passed twice by the backward beam; a quarter-wave plate before the retro-reflecting mirror | enters in chapter 3 |
| settings of the setup | modulation frequency f_EOM and index β, acousto-optic shift f_A of either sign, back-reflection R ≤ 0.5 | enters in chapter 3 |
| magnetic field | 3.229 G along the fiber axis, at which the clock frequency in the lattice is stationary in the field | enters in chapter 4 |
| magnetic field, optimized | along the fiber axis | enters in chapter 5 |
| trap polarization | linear, transverse to the axis | enters in chapter 4 |
| radial temperature | 200 µK | enters in chapter 7 |
<!-- end parameters -->

*Table 1.2. The parameters of the apparatus and of the study. A row marked with a later chapter does not enter the present model.*

## 1.2 Model

The clock states |g₁⟩ = |F = 1, m_F = −1⟩ and |g₂⟩ = |F = 2, m_F = +1⟩ of 5S₁/₂, together with |e⟩ = |F′ = 2, m_F′ = 0⟩ of 5P₁/₂, form the Λ system of Fig. 1.1. The control drives |g₂⟩ → |e⟩ with σ⁻ polarization and propagates along +z; the probe drives |g₁⟩ → |e⟩ with σ⁺ polarization and propagates along −z. The model is that of chapter 0, Eqs. (0.1) and (0.2), with three specifications for this atom and this lattice:

* The levels carry no Zeeman or Stark shifts; these enter in chapter 4, and the lattice enters here only through the axial oscillator.
* The state |e⟩ decays into |g₁⟩ and |g₂⟩ in the ratio b₁ : b₂ = 1 : 3 of the squared dipole matrix elements of the two legs, and the emitted photon follows the σ dipole pattern about the fiber axis, 𝒩(u) = 3(1 + u²)/8 (Appendix A).
* The motion retains the N = 37 levels below the lattice depth, and a recoil into higher levels is counted as loss; the recoil operator is not expanded in η (Appendix C).

![The three levels of the model at the optimum](images/fig1_scheme.png)

*Figure 1.1. The optimum of Table 1.1 on a common frequency axis. The control (a2) and the probe (b2) are detuned by Δ/2π = <!--v:Delta-->244.1<!--/v--> MHz above the excited sublevel at which the two excitation paths interfere (red). The table lists the detuning of each transition with its Stark and Zeeman shifts, both zero in this chapter. Arrow widths are proportional to the Rabi frequencies, so that the probe arrow is <!--v:probe_width-->1.4<!--/v--> percent as wide as the control arrow.*

## 1.3 Validity of the closed forms

The closed forms of chapter 0 hold to second order in η and in the excitation of the narrow resonance. Fig. 1.2 compares them with the master equation at the Lamb–Dicke parameter of the lattice and at a tenth of it.

![Closed forms against the master equation](images/fig2_benchmark.png)

*Figure 1.2. The closed forms agree with the master equation only when both η and the probe are small. Closed forms (dashed) and master equation at η = 0.110 (circles) and at η/10 (triangles), at p = 1 and δ = 0: (a) stationary ⟨n⟩ and (b) relaxation rate W, the slowest decay rate of the populations, against r at Δ/2π = 200 MHz; (c) stationary ⟨n⟩ against Δ at r = 0.003.*

With η reduced tenfold, the master equation reproduces the closed forms: the stationary ⟨n⟩ agrees within <!--v:bench_nss-->2.0<!--/v--> percent for r ≤ 0.017 from Δ/2π = 25 MHz to 1.6 GHz, and W agrees with Eq. (0.15) within <!--v:bench_W-->0.5<!--/v--> percent up to r = 0.03, with the next decay rates at 2W and 3W, as the rate equation (0.17) predicts. At η = 0.110 the stationary ⟨n⟩ exceeds the closed form by <!--v:excess_real-->21<!--/v--> percent already at r = <!--v:r_min-->0.003<!--/v-->, a correction of higher order in η, to which the recoil of the photons scattered while the atom returns to the dark state after a cooling event contributes. As r increases, the probe saturates the narrow resonance, Eq. (0.22): the stationary ⟨n⟩ grows approximately as r², while W saturates near <!--v:W_max-->1.9 × 10³<!--/v--> s⁻¹.

## 1.4 Optimum

The settings are optimized with the master equation. The placement p is optimized at every point (Δ, r) of Fig. 1.3 at δ = 0, and the best point is then refined in all four settings simultaneously.

![Optimization maps](images/fig3_map.png)

*Figure 1.3. ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio, each at its best placement and at δ = 0; white lines are contours. The optimum after 10 ms (star) lies at finite settings, whereas the stationary ⟨n⟩ decreases monotonically toward a weak probe and a large detuning.*

The stationary ⟨n⟩ has no minimum at finite settings (Fig. 1.3b): it approaches (Γ/4Δ)² as the probe weakens and Δ grows. At the same time the cooling becomes slower, because the narrow width decreases as Δ⁻¹, Eq. (0.21), and a weak probe drives the red sideband slowly. The optimum after 10 ms therefore lies where the cooling is just complete within that time (Fig. 1.4a), and its stationary ⟨n⟩ remains above the limit (Γ/4Δ)² = <!--v:floor-->3.47 × 10⁻⁵<!--/v-->. A nonzero two-photon detuning lowers ⟨n⟩ after 10 ms by <!--v:gain-->8<!--/v--> percent: Ω² lies <!--v:excess-->10<!--/v--> percent above the cooling condition, Eq. (0.19), while the narrow resonance, at δ₊/2π = <!--v:shift-->332.08<!--/v--> kHz and with δ/2π = <!--v:delta-->+30.77<!--/v--> kHz, remains on the red sideband of the carrier, δ₊ − δ = ω_z. Its width, γ₊/2π = <!--v:width-->7.80<!--/v--> kHz, sets the tolerances (Fig. 1.4b, c): a common change of both powers by 1.6 percent raises ⟨n⟩ after 10 ms by a factor of <!--v:power_rise-->13<!--/v-->, and a change of δ by 2.4 kHz raises it by <!--v:delta_rise-->41<!--/v--> percent.

![Cooling at the optimum and its tolerances](images/fig4_optimum.png)

*Figure 1.4. (a) ⟨n⟩ against time at the optimum, at the best settings with δ = 0 (Δ/2π = <!--v:Delta0-->226.3<!--/v--> MHz, r = <!--v:ratio0-->0.0150<!--/v-->, ⟨n⟩ = <!--v:n10_0-->1.14 × 10⁻⁴<!--/v--> after 10 ms), and from the closed-form rate equation at those settings, which relaxes at W = <!--v:W_closed-->3.2 × 10³<!--/v--> s⁻¹ toward <!--v:nss_closed-->4.0 × 10⁻⁵<!--/v-->, whereas the master equation reaches <!--v:nss0-->9.2 × 10⁻⁵<!--/v--> in the stationary state. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of both powers and against δ, around the optimum.*

## 1.5 Discussion

In the three-level model, EIT cooling brings the axial motion from ⟨n⟩ = <!--v:nstart-->1.615<!--/v--> to <!--v:n10-->1.04 × 10⁻⁴<!--/v--> in 10 ms. The closed forms of chapter 0 place the narrow resonance where the master equation places it (at δ = 0 the best placement is p = <!--v:p0-->1.0003<!--/v-->), but at the Lamb–Dicke parameter of the lattice they overestimate the rate and underestimate the stationary occupation. The model is a closed Λ system. In the atom, |e⟩ also decays to four other sublevels of 5S₁/₂, and the control and the probe drive these sublevels as well; chapter 2 replaces the Λ system by the sixteen sublevels of the D1 line, with two repumping tones that return the atom to the clock pair. Chapter 3 then derives the four tones from one laser through a fiber electro-optic modulator and a double-passed acousto-optic modulator, which tie their frequencies and powers together.

The specifications of the model are detailed in the [appendix](APPENDIX.md), and each number is verified in the [validation](VALIDATION.md).

## Reproduction

```bash
cd 01_three_level
python run.py      # results/*.json; about 40 minutes on eight cores, below 0.6 GB per process
python plots.py    # images/ and the generated tables and numbers of README.md and VALIDATION.md
python checks.py   # one line PASS or FAIL per check
```
