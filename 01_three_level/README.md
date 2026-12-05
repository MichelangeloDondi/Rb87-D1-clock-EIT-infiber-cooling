# 1. The three-level model

**Question.** Where do the closed forms of EIT cooling hold for a ⁸⁷Rb atom in the 1064 nm lattice reduced to the Λ system of the D1 clock pair, and which detuning, powers and two-photon detuning give the lowest ⟨n⟩ after 10 ms and in the stationary state?

**Result.** Four settings are free: the detuning Δ, the two-photon detuning δ, and the powers of the control and of the probe. Placed with the master equation, the best of them cool the axial motion from ⟨n⟩ = 1.615 to 1.04 × 10⁻⁴ in 10 ms (Table 1, Fig. 1).

| setting | value |
|---|---|
| detuning Δ/2π | 244.1 MHz |
| control Ω_c/2π, power | 18.02 MHz, 0.68 µW |
| probe Ω_p/2π, power | 0.245 MHz, 0.37 nW |
| probe ratio r, placement p | 0.0136, 1.1025 |
| two-photon detuning δ/2π | +30.77 kHz |
| ⟨n⟩ after 10 ms | 1.04 × 10⁻⁴ |
| stationary ⟨n⟩ | 8.42 × 10⁻⁵, against (Γ/4Δ)² = 3.47 × 10⁻⁵ |

*Table 1. The optimum after 10 ms, drawn in Fig. 1. The powers are those of guided beams in the LP01 mode that give these Rabi frequencies on the axis (Appendix E).*

## The model

The clock states |g₁⟩ = |F = 1, m = −1⟩ and |g₂⟩ = |F = 2, m = +1⟩ of 5S₁/₂ and |e⟩ = |F′ = 2, m′ = 0⟩ of 5P₁/₂ form the Λ system of Fig. 1. The *control* drives |g₂⟩ → |e⟩ with σ⁻ light traveling along the fiber axis +z, the *probe* drives |g₁⟩ → |e⟩ with σ⁺ light traveling along −z. In the frame rotating with both fields,

```math
\begin{aligned}
\frac{H}{\hbar} = {} & (\Delta + \delta)|g_1\rangle\langle g_1| + \Delta|g_2\rangle\langle g_2| + \omega_z a^\dagger a \\
& + \frac{\Omega_p}{2}\left(|e\rangle\langle g_1|e^{-i\eta(a + a^\dagger)} + \mathrm{h.c.}\right) + \frac{\Omega_c}{2}\left(|e\rangle\langle g_2|e^{i\eta(a + a^\dagger)} + \mathrm{h.c.}\right) \qquad (1)
\end{aligned}
```

The levels carry neither Zeeman nor Stark shifts, which enter in chapter 4; the lattice enters only through the axial motion. The state |e⟩ decays at Γ into |g₁⟩ and |g₂⟩ in the ratio b₁ : b₂ = 1 : 3 of the squared dipoles of the two legs, and each emitted photon kicks the atom along the axis. The motion, the same in all three states, keeps its N = 37 levels below the lattice depth, and a kick above them is loss (Appendix D and F).

| quantity | value |
|---|---|
| lattice | 500 mW per beam, LP01 mode of 19 µm radius, U/h = 11.19 MHz (536.9 µK) |
| axial frequency ω_z/2π | 301.24 kHz |
| Lamb–Dicke parameter η | 0.110 (2η = 0.220 for the counter-propagating pair) |
| natural linewidth Γ/2π | 5.75 MHz |
| start | \|g₁⟩, thermal axial state at 30 µK, ⟨n⟩ = 1.615 |

*Table 2. The parameters of the model.*

![The three levels of the model at the optimum](images/fig1_scheme.png)

*Figure 1. The optimum of Table 1, on one frequency scale. The control and the probe are detuned by Δ/2π = 244.1 MHz from the excited sublevel of the interference (red) and are two-photon resonant; the table gives each arrow's detuning with its Stark and Zeeman shifts, both zero in this chapter. Arrow widths are proportional to the Rabi frequencies, so the probe arrow is 1.4 percent as wide as the control's.*

## The closed forms

At δ = 0 the state |D⟩ ∝ Ω_c|g₁⟩ − Ω_p|g₂⟩ is dark, and the fields dress the bright combination into a narrow state, δ₊ = (√(Δ² + Ω²) − Δ)/2 above |D⟩ and of width γ₊ ≃ Γδ₊/Δ, with Ω² = Ω_c² + Ω_p². The counter-propagating pair couples |D, n⟩ to it through 2η, most strongly when it sits on the red sideband, δ₊ = ω_z [1, 2]:

```math
\Omega^2 = 4\omega_z(\Delta + \omega_z). \qquad (2)
```

To lowest order in η and in Ω_p, ⟨n⟩ relaxes at W = A₋ − A₊ to A₊/W, with

```math
A_\mp = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2} \frac{\Gamma}{\left(\Delta \pm \omega_z \mp \Omega^2/4\omega_z\right)^2 + \Gamma^2/4}, \qquad (3)
```

and Eq. (2) gives the floor (Γ/4Δ)² (Appendix A to C). The two powers are written as the probe ratio r = Ω_p/Ω_c and the placement p = Ω²/4ω_z(Δ + ω_z), which is 1 at Eq. (2).

## The closed forms against the master equation

![Closed forms against the master equation](images/fig2_benchmark.png)

*Figure 2. The closed forms agree with the master equation only when η and the probe are both small. Closed forms (dashed) and master equation at η = 0.110 (circles) and η/10 (triangles), at p = 1 and δ = 0: (a) stationary ⟨n⟩ and (b) relaxation rate W, the slowest decay rate of the populations, against r at Δ/2π = 200 MHz; (c) stationary ⟨n⟩ against Δ at r = 0.003.*

With η reduced tenfold, the master equation reproduces the closed forms: the stationary ⟨n⟩ within 2.1 percent for r ≤ 0.017 from Δ/2π = 25 MHz to 1.6 GHz, and W within 1 percent up to r = 0.03, with the next decay rates at 2W and 3W. At η = 0.110 the stationary ⟨n⟩ lies 21 percent above (Γ/4Δ)² even at r = 0.003, an excess of higher order in η. As r grows, the probe saturates the narrow resonance: the stationary ⟨n⟩ rises roughly as r², while W stalls near 2 × 10³ s⁻¹.

## The optimum

The settings are placed with the master equation: p is optimized at every Δ and r of Fig. 3, at δ = 0, and the best point is then refined in all four settings at once.

![Optimization maps](images/fig3_map.png)

*Figure 3. ⟨n⟩ after 10 ms (a) and in the stationary state (b) over the detuning and the probe ratio, each at its best placement and δ = 0; white lines are contours. The 10 ms optimum (star) lies at finite settings, whereas the stationary ⟨n⟩ keeps falling toward weak probe and large detuning.*


The stationary ⟨n⟩ has no minimum at finite settings (Fig. 3b): it falls toward (Γ/4Δ)² as the probe weakens and Δ grows. The cooling slows with it, because γ₊ ≃ Γδ₊/Δ narrows and a weak probe drives the red sideband slowly, so the 10 ms optimum lies where the cooling just completes (Fig. 4a). A nonzero δ gains 8 percent: Ω² rises 10 percent above Eq. (2) while the narrow resonance, δ₊/2π = 332.08 kHz, stays on the red sideband of the carrier, δ₊ − δ = ω_z. Its width, γ₊/2π = 7.80 kHz, sets the tolerances (Fig. 4b, c): changing both powers by 1.6 percent raises ⟨n⟩ after 10 ms thirteenfold, and changing δ by 2.4 kHz raises it by 40 percent.

![Cooling at the optimum and its tolerances](images/fig4_optimum.png)

*Figure 4. (a) ⟨n⟩ against time at the optimum, at the best settings with δ = 0 (Δ/2π = 226.3 MHz, r = 0.0150), and from the closed-form rate equation at those settings, which relaxes three times faster to half the stationary value of the master equation. (b, c) ⟨n⟩ after 10 ms and in the stationary state against a common change of both powers and against δ, around the optimum.*

## Discussion

In the three-level model, EIT cooling brings the axial motion from ⟨n⟩ = 1.615 to 1.04 × 10⁻⁴ in 10 ms. The closed forms place the narrow resonance where the master equation does (at δ = 0 the best p is 1.0003) but are optimistic in rate and floor at the real Lamb–Dicke parameter. Here the four settings are independent. In the apparatus, the control and the probe come from one laser through a fiber electro-optic modulator and a double-passed acousto-optic modulator, which tie their frequencies and powers together and bring two repumpers with them; the next chapter must find where the optimum moves under these constraints.

The derivations are in the [appendix](APPENDIX.md), and every number is checked in the [validation](VALIDATION.md).

## References

1. G. Morigi, J. Eschner, and C. H. Keitel, Phys. Rev. Lett. **85**, 4458 (2000).
2. G. Morigi, Phys. Rev. A **67**, 033402 (2003).
