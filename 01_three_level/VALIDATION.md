# Validation of chapter 1

Each number of the chapter is checked against an independent route or against a refined computation. The values below are read from [`results/`](results/), and [`checks.py`](checks.py) asserts each comparison. Unless stated otherwise, they are taken at the optimum after 10 ms.

## The closed forms against the master equation

With η reduced tenfold to η/10 = 0.0110, at p = 1, δ = 0 and Δ/2π = 200 MHz, the master equation and the closed forms of Eq. (3) give:

| r | stationary ⟨n⟩ / (Γ/4Δ)² | W / W(Eq. 3) | second rate / W | third rate / W |
|---|---|---|---|---|
| 0.0030 | 1.0019 | 0.9988 | 1.998 | 2.993 |
| 0.0053 | 1.0025 | 0.9987 | 1.997 | 2.992 |
| 0.0095 | 1.0045 | 0.9984 | 1.997 | 2.990 |
| 0.0169 | 1.0109 | 0.9975 | 1.995 | 2.985 |
| 0.0300 | 1.0310 | 0.9946 | 1.989 | 2.966 |
| 0.0533 | 1.0939 | 0.9850 | 1.967 | 2.896 |
| 0.0949 | 1.2860 | 0.9523 | 1.876 | 2.604 |
| 0.1687 | 1.8320 | 0.8367 | 1.552 | 1.783 |
| 0.3000 | 3.0856 | 0.5736 | 1.106 | 1.125 |

The three slowest decay rates of the populations in the master equation are those of the rate equation, W, 2W and 3W, within 1.1 percent for r ≤ 0.03. At r = 0.003 the stationary ⟨n⟩ agrees with (Γ/4Δ)² within 2.1 percent from Δ/2π = 25 MHz to 1.6 GHz.

## Truncation of the axial motion

The quoted ⟨n⟩ after 10 ms keeps the N = 37 harmonic levels that lie below the lattice depth; a recoil above them is loss. The stationary state is computed with 20 levels.

| N | ⟨n⟩ after 10 ms | stationary ⟨n⟩ |
|---|---|---|
| 20 | 8.9788 × 10⁻⁵ | 8.41668 × 10⁻⁵ |
| 25 | 9.6102 × 10⁻⁵ | 8.41665 × 10⁻⁵ |
| 29 | 1.0031 × 10⁻⁴ | 8.41665 × 10⁻⁵ |
| 33 | 1.0295 × 10⁻⁴ | 8.41666 × 10⁻⁵ |
| 37 | 1.0430 × 10⁻⁴ | 8.41658 × 10⁻⁵ |
| 41 | 1.0489 × 10⁻⁴ | 8.41666 × 10⁻⁵ |

From 33 to 37 levels ⟨n⟩ after 10 ms changes by 1.3 percent and from 37 to 41 by 0.6 percent; the stationary ⟨n⟩ changes by less than 2 × 10⁻⁵ of its value from 20 to 41 levels.

At N = 37 the fraction of atoms lost in 10 ms is 1.2 × 10⁻⁷.

## Numerical routes

| check | result |
|---|---|
| emission pattern with 16 instead of 8 Gauss–Legendre nodes | relative change 7.2 × 10⁻⁸ of ⟨n⟩ after 10 ms, 6.8 × 10⁻¹⁵ of the stationary ⟨n⟩ |
| start in an equal mixture of \|g₁⟩ and \|g₂⟩ instead of \|g₁⟩ | ⟨n⟩ after 10 ms higher by 5.4 percent: the chapter quotes the start in \|g₁⟩ |
| Krylov space of 36 instead of 24 vectors | relative change 4.5 × 10⁻⁸ |
| stationary state from the Krylov space at N = 37 instead of the direct solve at N = 20 | relative change 1.2 × 10⁻⁵ |
| ⟨n⟩(t) from 0.1 µs to 10 ms against the exact diagonalization of the dense generator, both at N = 16 | largest relative difference 6.6 × 10⁻⁶ |
| recomputation of the optimum from the stored settings | exact to 10⁻⁶ |

The solver itself is tested in [`core/test_lindblad.py`](../core/test_lindblad.py): the stationary state of a driven two-level atom against its closed form, the resolvent against a dense solve, the time evolution against the dense exponential, and the population lost by a recoil out of the kept levels.
