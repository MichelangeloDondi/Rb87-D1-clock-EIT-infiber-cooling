# 0. EIT cooling theory: motional coupling

<!-- begin nav -->
[0. EIT cooling theory](../README.md) · [All chapters](../../README.md#the-refinements-chapter-by-chapter) · [Index](../../INDEX.md) · [1. Three-level model →](../../01_three_level/README.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [0.5 Motional coupling, and why the fields counter-propagate](#05-motional-coupling-and-why-the-fields-counter-propagate)
<!-- end contents -->

## 0.5 Motional coupling, and why the fields counter-propagate

The light acts on the motion through the momentum that it transfers to the atom. In the two-photon transition between the ground states, the absorption of a probe photon followed by the stimulated emission of a control photon, this momentum is ħ(k_p − k_c): 2ħk for counter-propagating fields and almost zero for co-propagating ones. It decides whether the light cools. EIT itself does not need it, since co-propagating fields make the atom just as transparent. Cooling needs a dark state that changes with the position of the atom, which only counter-propagating fields give.

The motion enters Eq. (0.1) through the phase factors of the two fields. In the Lamb–Dicke regime they are expanded to first order, exp[∓iη(a + a†)] ≃ 1 ∓ iη(a + a†). Since the dark state couples to the motion through the difference of the two phases, Eq. (0.13) below, the expansion requires (2η)²(2⟨n⟩ + 1) ≪ 1. The coupling between the motion and the internal states is then

```math
\frac{H_1}{\hbar} = (a + a^\dagger) F, \qquad F = -\frac{i\eta\Omega_p}{2}|e\rangle\langle g_1| + \frac{i\eta\Omega_c}{2}|e\rangle\langle g_2| + \mathrm{h.c.} \qquad (0.12)
```

Acting on the dark state, the two terms add,

```math
F|D\rangle = -i \frac{2\eta \Omega_p\Omega_c}{2\Omega} |e\rangle, \qquad (0.13)
```

because the dark state depends on position through the difference of the two wave vectors, which is 2k for counter-propagating fields. The effective Lamb–Dicke parameter is therefore 2η. The motion thus couples |D, n⟩ to |e, n ∓ 1⟩ with the amplitudes √n V and √(n + 1) V, where

```math
V^2 = \frac{(2\eta)^2\Omega_p^2\Omega_c^2}{4\Omega^2}. \qquad (0.14)
```

**Co-propagating fields do not cool.** The dark state is a superposition of |g₁⟩ and |g₂⟩ whose relative phase is that of the two fields, e^{i(k_p − k_c)z}. If the probe and the control propagated in the same direction, k_p − k_c would be only the difference of their wave numbers, a fraction <!--v:co_fraction-->1.8 × 10⁻⁵<!--/v--> of k: the ratio of the ground hyperfine splitting, <!--v:hfs_GHz-->6.83<!--/v--> GHz, to the optical frequency, <!--v:optical_THz-->377<!--/v--> THz. The effective Lamb–Dicke parameter, 2η for counter-propagating fields, would fall by half this fraction, and the cooling rate, which scales with its square, by <!--v:co_factor-->8.2 × 10⁻¹¹<!--/v-->: from W = <!--v:W_counter-->3.6 × 10³<!--/v--> s⁻¹ at the settings of [Table 0.1](../README.md) to <!--v:W_co-->2.9 × 10⁻⁷<!--/v--> s⁻¹, a time constant of <!--v:co_days-->39<!--/v--> days. The dark state would be the same at every position of the atom, and the light could no longer remove motional quanta through it. A perfect three-level atom would sit in this dark state and keep its motional state, whereas a real atom scatters some light out of it, through its other levels and the off-resonant tones, and each scattered photon kicks it, so that the motion only heats. The master equation of the three-level atom with its axial motion, the model of chapter 1, confirms the first at the settings of Table 0.1: in 10 ms ⟨n⟩ falls from <!--v:dir_start-->1.62<!--/v--> to <!--v:dir_counter-->1.2 × 10⁻⁴<!--/v--> with counter-propagating fields and stays at <!--v:dir_co-->1.62<!--/v--> with co-propagating ones. With counter-propagating fields a displacement of the atom changes the relative phase, makes the dark state partly bright and couples it to the motional sidebands with V² ∝ (2η)², Eq. (0.14). The narrow resonance then favors the red sideband, and each absorption followed by an emission removes on average one motional quantum. In a hollow-core fiber the two beams can only be co- or counter-propagating, and only the counter-propagating configuration cools.

**The Lamb–Dicke condition.** η² is the ratio of the recoil energy of one photon, ħ²k²/2m, to the energy of one motional quantum, ħω_z. Equivalently, η = kx₀, where x₀ = √(ħ/2mω_z) is the rms size of the motional ground state: the atom is confined to a small fraction of the wavelength, and the phase of the light changes little across it. A photon absorbed or emitted then leaves n unchanged in most events and changes it by one quantum with a probability of order η²(2n + 1), while changes by two or more quanta are of higher order. The light drives only the carrier and the first red and blue sidebands, and the narrow resonance can select the red one. For the two counter-propagating beams the parameter is 2η, and the condition (2η)²(2⟨n⟩ + 1) ≪ 1 holds for the axial motion already at the initial temperature ([Sect. 0.10](RATES.md#010-validity-and-outlook)).

**Why the radial motion is not cooled.** The lattice confines the atom along the axis within a fraction of its 532 nm period, but across the fiber only by the intensity profile of the guided mode, which gives the radial trap frequency ω_r/2π = <!--v:omega_r-->3.3<!--/v--> kHz, <!--v:ratio_r-->91<!--/v--> times lower than ω_z. Beams crossing the fiber, which the cladding of a hollow-core fiber does not admit, would still not cool this motion, for two reasons. First, it is far from the Lamb–Dicke regime: η_r = η√(ω_z/ω_r) = <!--v:eta_r-->1.05<!--/v-->, and at <!--v:T_r-->200<!--/v--> µK the radial levels hold ⟨n_r⟩ = <!--v:n_r-->1252<!--/v--> quanta on average, so that η_r²(2⟨n_r⟩ + 1) = <!--v:ld_r-->2737<!--/v-->. The atom moves over many wavelengths, and each photon changes n_r by about η_r² ≈ 1 quantum on average, with a broad spread, instead of exciting one sideband. Second, the sidebands are not resolved: they lie ω_r from the carrier, closer than the width of the narrow resonance, γ₊/2π = <!--v:width-->6.91<!--/v--> kHz in Table 0.1 and wider at the optima of the later chapters, which therefore cannot favor the red one. In the scheme of this study the radial motion therefore keeps the temperature the molasses gives it, and the scattered photons heat it. Chapters 9 and 10 compute both effects.
