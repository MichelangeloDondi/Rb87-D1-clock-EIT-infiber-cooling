# Design choices

The apparatus and the model rest on a few choices that every chapter inherits. This page states each choice and the reason for it.

## Magnetic field along the fiber

Light inside the hollow core travels only along the fiber axis z, and the guided mode is nearly a plane wave, so its polarization is transverse to z. With the field, and with it the quantization axis, along z, every beam drives only σ⁺ and σ⁻ transitions, which is what makes the clock Λ system addressable. A transverse field tilts the quantization axis and gives each beam π and opposite-σ components that open transitions out of the dark state ([chapter 0, Sect. 0.2](00_theory/README.md#02-model)). Chapters 6 and 7 compute the effect of a transverse field and of field noise in both directions.

## Counter-propagating probe and control

The dark state depends on the atom's position through the phase difference of the two fields, e^{i(k_p − k_c)z}. Co-propagating beams have k_p − k_c ≈ 0, so the dark state does not couple to the motion and the light only heats; counter-propagating beams give k_p − k_c ≈ 2k and the effective Lamb–Dicke parameter 2η that the cooling needs ([chapter 0, Sect. 0.5](00_theory/README.md#05-motional-coupling)).

## Which leg carries the strong field

The control (strong) drives |2,+1⟩ → |2′,0⟩ and the probe (weak) drives |1,−1⟩ → |2′,0⟩, so that the dark state, close to the state of the weak field, is mostly |1,−1⟩. Three considerations favor this assignment, none of them decisive on its own:

* The strong field drives the stronger transition: the dipole factor of |2,+1⟩ → |2′,0⟩ is 1/4, against 1/12 for |1,−1⟩ → |2′,0⟩, so the same control Rabi frequency needs a third of the power.
* In the optics of chapter 4 the strong field is the carrier of the forward beam, which carries the full power, while the backward beam returns at most R = 0.5 of it.
* The strong field is 6.8 GHz from every transition of the F = 1 sublevel that holds the dark state, which keeps its scattering of the dark state small; the swapped assignment has the same detuning from the F = 2 transitions, so this point is symmetric.

A fair comparison with the swapped assignment must re-optimize every setting in the same apparatus rather than swap two at the optimum found here; it is left for later, with the stretched-state scheme.

## Sign of the acousto-optic shift

The probe is the upper sideband of the backward beam and the control the carrier of the forward beam, so two-photon resonance requires f_EOM + f_A ≈ 6.83 GHz. With f_A < 0, the backward carrier, which is the F = 2 repumper, lies |f_A| below the control and can be tuned close to the transitions of F = 2 to F′ = 1, about 0.8 GHz below F′ = 2, where it empties the four F = 2 sublevels outside the clock pair. With f_A > 0 it lies above F′ = 2 instead, far from every F = 2 transition, while the F = 1 repumper moves close to F = 1 to F′ = 1; F = 2 holds twice as many sublevels to empty as F = 1. The searches of chapters 4 to 7 allow either sign and settle at f_A = −0.90 to −0.98 GHz; chapter 7 repeats its search from the mirrored setting f_A > 0 and records the result. Such a shift is a double pass in the order −1 of a modulator driven at |f_A|/2 = 450 to 490 MHz, or a double pass in the order −2 of a modulator near 200 MHz driven at |f_A|/4 = 225 to 245 MHz.

## Sidebands of the electro-optic modulator

Chapters 4 to 7 keep the carrier and the upper first-order sideband, which carry the four tones. The lower first-order and the second-order sidebands (±2) add tones that the model omits.

## Back-reflection and the acoustic shift

A single laser, one electro-optic modulator and a retro-reflection through an acousto-optic modulator generate all four tones, which ties the repumpers to the probe and the control through f_EOM, f_A and R. A fiber Bragg grating that separates the probe from the control would remove the back-reflection and the acoustic shift and free the Rabi frequencies and detunings of the tones, at the cost of stabilizing the grating and of generating the repumpers separately, for instance from further acousto-optic modulators or from a second radio-frequency tone on the modulator. Every chapter that optimizes the back-reflection takes it at its bound, R = 0.5, which a smaller double-pass efficiency would lower.
