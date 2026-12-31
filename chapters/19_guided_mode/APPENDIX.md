# Appendix 19. Light in two guided modes

<!-- begin nav -->
[← 18. Initial temperature and a second drive tone](../18_initial_temperature/README.md) · [19. Light in two guided modes](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md) · [20. Loading and transport →](../20_transport/README.md)
<!-- end nav -->

## A. The settings optimized in two modes

<!-- begin settings -->
| Light | Δ/2π (MHz) | Ω_p/Ω_c | ε/2π (kHz) | δ_eff/2π (kHz) | B (G) |
|---|---|---|---|---|---|
| D2 line, clock pair, one EOM, one mode | 84 | 0.073 | −15 | +88 | 4.4 |
| D2 line, clock pair, one EOM, two modes | 84 | 0.076 | −16 | +96 | 4.4 |
| D2 line, clock pair, AOMs, one mode | 64 | 0.081 | +12 | −3 | 23.3 |
| D2 line, clock pair, AOMs, two modes | 62 | 0.090 | +16 | −3 | 23.1 |
| D2 line, stretched pair, one EOM, one mode | 33 | 0.063 | +42 | −50 | −50.0 |
| D2 line, stretched pair, one EOM, two modes | 34 | 0.073 | +43 | −54 | −50.0 |
| D2 line, stretched pair, AOMs, one mode | 50 | 0.058 | +44 | +26 | −31.3 |
| D2 line, stretched pair, AOMs, two modes | 49 | 0.065 | +44 | +26 | −31.7 |
| D1 line, clock pair, one EOM, one mode | 48 | 0.132 | +64 | +14 | 3.4 |
| D1 line, clock pair, one EOM, two modes | 44 | 0.167 | +89 | +14 | 3.4 |
| D1 line, clock pair, pump laser, one mode | 69 | 0.090 | +6 | −107 | −24.3 |
| D1 line, clock pair, pump laser, two modes | 42 | 0.133 | +39 | −92 | −24.4 |
| D1 line, clock pair, AOMs, one mode | 60 | 0.138 | +59 | −22 | 21.8 |
| D1 line, clock pair, AOMs, two modes | 47 | 0.172 | +86 | −15 | 18.1 |
| D1 line, clock pair, AOMs, shifting tone, one mode | 78 | 0.070 | +70 | +49 | 34.5 |
| D1 line, clock pair, AOMs, shifting tone, two modes | 67 | 0.074 | +72 | +49 | 34.6 |
| D1 line, stretched pair, one EOM, one mode | 55 | 0.076 | +30 | −106 | −50.0 |
| D1 line, stretched pair, one EOM, two modes | 45 | 0.123 | +41 | −104 | −50.0 |
| D1 line, stretched pair, AOMs, one mode | 76 | 0.125 | +44 | −21 | 50.0 |
| D1 line, stretched pair, AOMs, two modes | 63 | 0.163 | +72 | −11 | 50.0 |
| D1 line, stretched pair, AOMs, shifting tone, one mode | 71 | 0.071 | +9 | −12 | 50.0 |
| D1 line, stretched pair, AOMs, shifting tone, two modes | 59 | 0.080 | +18 | −13 | 50.0 |
<!-- end settings -->

*Table 19.1. The settings of the configurations of [chapter 14](../14_polarization/README.md) for one mode, and those searched with one percent of the power of every beam in LP₀₂. Those with the shifting tone start from chapters [33](../33_aom_light/README.md) and [34](../34_cooling_channels/README.md).*

The search follows the gradient of the [estimate](../32_free_tones/APPENDIX.md#a-the-estimate) from the settings of one mode. The estimate is the mean over five pairs of phases of the two modes, in the lattice and in the cooling light. At each pair 128 atoms move for 3 ms in the potential of the two modes, which gives the time that they spend at each distance from the axis.

For the least favorable [launch](README.md#the-launch-of-the-two-cooling-beams) the estimate is the mean over eight places along a beat length. The search starts from both settings of Table 19.1 and from the same ones with 1.6 times the ratio Ω_p/Ω_c, and follows the two best starts. Its settings are in `results/launches.json`.
