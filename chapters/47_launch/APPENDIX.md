# Appendix 47. From the lens to the modes

<!-- begin nav -->
[← 46. Cesium in the same lattice](../46_cesium/README.md) · [47. Launch of the light into the fiber](README.md) · [All chapters](../../chapters/README.md) · [Index](../../docs/INDEX.md)
<!-- end nav -->

<!-- begin contents -->
**Contents:** [A. The amplitude of a mode](#a-the-amplitude-of-a-mode) · [B. Image of the fiber end on the return path](#b-image-of-the-fiber-end-on-the-return-path) · [C. The center and the width of the light](#c-the-center-and-the-width-of-the-light) · [D. The loss of the higher modes](#d-the-loss-of-the-higher-modes) · [References](#references)
<!-- end contents -->

## A. The amplitude of a mode

The mode LP<sub>lm</sub> of a core of the radius $`a`$ has the field $`J_l(ur/a)\cos l\varphi`$, with $`u = u_{lm}`$ the zero number m of $`J_l`$. The angle φ starts from the direction of the displacement. The field at the end of the fiber is the Fourier transform of that in the plane of the lens. A point of this plane at the distance $`s`$ from the axis has the transverse wave number $`ks/f`$, and $`q = kas/f`$ measures it in units of $`1/a`$.

A displacement of the focus by d multiplies the field F in this plane by a phase,

```math
F_d(q, \psi) = F(q, \psi) e^{-iq(d/a)\cos\psi}, \qquad (\text{A}47.1)
```

and a tilt of the light by the angle ϑ displaces beam and iris together by $`ka\vartheta`$. The amplitude of a mode follows from the angular part $`F_l`$ of this field and the Fourier transform of the mode,

```math
c_{lm} \propto i^l \int_0^\infty F_l(q) \frac{u J_l(q)}{u^2 - q^2} q dq. \qquad (\text{A}47.2)
```

The program [`core/launch.py`](../../core/launch.py) computes every launch of this chapter in this way.

A small displacement d of the focus or a small tilt ϑ puts the share

```math
s_{11} \simeq (k\Theta d)^2 \qquad \text{or} \qquad s_{11} \simeq (kX\vartheta)^2 \qquad (\text{A}47.3)
```

of the light into LP₁₁, with the length X and the angle Θ of Appendix C. These are the squares of the elements $`\langle\mathrm{LP}_{11}|\partial/\partial x|\mathrm{LP}_{01}\rangle d`$ and $`\langle\mathrm{LP}_{11}|x|\mathrm{LP}_{01}\rangle k\vartheta`$. They hold for a beam with the profile of LP₀₁ and lie within 4 percent of the computed shares behind the iris.

## B. Image of the fiber end on the return path

The light that leaves the fiber passes a lens of the focal length f, the AOM, a second lens f₃ and the mirror. The AOM lies in the focal planes of both lenses. A ray that leaves the fiber at the distance x and at the angle α comes back, in the coordinates of the mirrored path, as

```math
\begin{pmatrix} x' \\ \alpha' \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} x \\ \alpha \end{pmatrix}. \qquad (\text{A}47.4)
```

Every point of the fiber end is thus imaged on itself. This is the cat's eye of [the double pass](../../docs/MODULATORS.md). A flat mirror in the place of the AOM gives x′ = −x and α′ = −α. The image is then turned by π about the axis.

At the end of the fiber the light behind a cat's eye has the profile of the forward beam. At the depth z the phase between LP₁₁ and LP₀₁ in the two beams differs by 4πz/L, with L = <!--v:beat_11-->7.7<!--/v--> mm the beat length of the two modes. The two spots coincide again at the depths L/2 and L.

## C. The center and the width of the light

With the share s of the light in LP₁₁ and the phase φ of LP₁₁ against LP₀₁ the center of the light lies at

```math
x = 2X\sqrt{s(1-s)}\cos\varphi, \qquad X = \langle \mathrm{LP}_{01}|x|\mathrm{LP}_{11}\rangle, \qquad (\text{A}47.5)
```

from the axis. LP₁₁ has the smaller wave number, so that φ falls by 2π in one beat length $`L = 4\pi ka^2/(u_{11}^2 - u_{01}^2)`$. The center therefore follows a sine curve, whose slope is the angle of the light behind the fiber,

```math
\vartheta = 2\Theta\sqrt{s(1-s)}\sin\varphi, \qquad \Theta = \frac{2\pi X}{L}. \qquad (\text{A}47.6)
```

The two images measure the cosine and the sine of the same phase, which gives Eq. (47.2). At 780 nm X = <!--v:X-->8.6<!--/v--> µm and Θ = <!--v:Theta-->7.0<!--/v--> mrad.

The width of the far field shows a tilt whatever the phases are. A mode with the zero u has the transverse wave number u/a, and the fiber keeps the power of every mode. A tilt by ϑ adds kϑ to the wave number of all the light at the launch. The rms angle behind the fiber then grows as

```math
\vartheta_{\mathrm{rms}}^2 = \vartheta_0^2 + \vartheta^2, \qquad (\text{A}47.7)
```

with ϑ₀ = <!--v:width_0-->12<!--/v--> mrad for a beam along the axis.

## D. The loss of the higher modes

In a hollow waveguide with a smooth wall the loss of a mode is proportional to u² [1]. LP₁₁ would lose <!--v:loss_11-->2.5<!--/v--> times as many decibels as LP₀₁, LP₀₂ <!--v:loss_02-->5.3<!--/v--> times and LP₀₈ <!--v:loss_08-->103<!--/v--> times. The structure of a kagome cladding changes these numbers, which have to be measured. The computations leave the loss out and keep eight modes of each angular order, so that their light holds more of the higher modes than the fiber would carry.

## References

1. E. A. J. Marcatili and R. A. Schmeltzer, Bell Syst. Tech. J. **43**, 1783 (1964).
