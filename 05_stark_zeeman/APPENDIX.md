# Appendix to chapter 5: the shifted sublevels

## A. The hyperfine, Zeeman and Stark terms

In the basis |m_J⟩|m_I⟩ of each fine-structure level, the Hamiltonian is the hyperfine term A I·J, the Zeeman term μ_B(g_J J_z + g_I I_z)B with the field along the fiber axis, and the Stark term of the lattice light ([`core/structure.py`](../core/structure.py)). For J = 1/2 the Stark term of linearly polarized light is scalar, −U for the ground level and +|α(5P₁/₂)/α(5S₁/₂)|U for the excited level, with a small correction in the ground level that differs between F = 1 and F = 2 through the hyperfine dependence of the polarizability. The three terms commute with the total projection m_F, so that the Hamiltonian is diagonalized in each subspace of fixed m_F; each eigenstate keeps the name |F, m_F⟩ of the field-free state with which it overlaps most, and the dipole matrix elements A_q[e, g] of chapter 3, Eq. (A1), are computed between these eigenstates.

## B. The clock field

The two clock states |1,−1⟩ and |2,+1⟩ shift with the field by nearly the same amount, and the frequency of the clock transition depends on B through the second-order Zeeman shift and the small difference of the nuclear contributions. The field B₀ at which this frequency is stationary, dν/dB = 0, is found numerically from the diagonalization at the lattice depth of the study ([`core/structure.py`](../core/structure.py), `clock_field`), and is quoted in the chapter. At this field, field noise shifts the clock transition only to second order, which keeps the two-photon resonance of the cooling stable against fluctuations of the field.

## C. The settings

The settings are those of chapter 4, with the detuning Δ referred to the shifted transition |2,+1⟩ → |2′,0⟩ and the two-photon detuning δ_eff between the clock states shifted by the field, the lattice and the eliminated couplings. The search for the default start begins at the optimum of chapter 4, and those for the colder and hotter starts at the optimum of the default start, with steps four times smaller. Every search uses the pattern search of chapter 4, Appendix D, with the doubling steps from its first iteration.
