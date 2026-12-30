#!/usr/bin/env python3
"""Remove periodic interference fringes from an image with a two-dimensional Fourier filter.

A partially reflecting surface in front of the sensor (a window, a filter, the cover glass of a camera) superimposes a
periodic fringe pattern on the image. The fringes multiply the image, and their spectrum consists of narrow peaks at the
fringe frequencies, at their harmonics and at the beat frequencies of several patterns; in the image itself each peak is
broadened by the spectrum of the scene. Only coherent light makes fringes: light from a lamp or an LED that reaches the
same sensor carries none. Three methods remove them.

The default method, local, models the image as the scene times 1 + m, with m a sum of fringes whose amplitudes and phases
vary slowly across the image, estimates m and divides the image by 1 + m. It works on the ratio of the image to its
envelope, the image smoothed by a Gaussian of --envelope pixels over its valid pixels, where the fringes are narrow peaks
whatever the scene.
  1. The wave vectors. The points of the fringe lattice of the camera, n a + m b, are tested as in the method ratio below,
     and the other peaks of the spectrum of the ratio that stand more than --free-significance times above its local level
     are added to them. With --region the spectrum is taken over that part of the image only.
  2. The fringe at each wave vector k. Its local complex amplitude is the band of the ratio around k, a Gaussian of
     standard deviation s = min(--width, |k|/6) in frequency, divided by the same band of the weight of the valid pixels:
     a normalized convolution, which needs no padding and is as accurate at the edges of the frame and beside pixels left
     out as in the interior.
  3. The protection of the scene. A band of the ratio holds, besides the fringe, the part of the scene and of the noise
     that falls into it: the edges of the scene, the rings that dust specks draw, the structure lit by incoherent light.
     Four reference bands of the same width beside k (3 s inward and outward along k, and 3 s to either side at the same
     radius) measure that part locally, and the fringe is kept with the gain 1 - --protect (R - 2 R0) / P, clipped to 0 and
     1, where P is the power of the band at k, R the larger of the mean powers of the two radial and of the two azimuthal
     reference bands and R0 the median of R, the level of the noise. Where the scene puts as much power beside k as at k,
     nothing is removed. With --region the gain also falls to zero outside the region.
  4. The removal and its refinement. The image is divided by 1 + m, which removes the fringes from bright and dark features
     alike, dust rings included. The envelope of the scene is then taken again from the result, freed of its content in the
     bands, which follows the edges of the scene, and m is estimated anew from the ratio to it (--refine passes).
  5. A second pass looks for what remains in the spectrum of the result within four band widths of each wave vector, the
     part of a peak that a drift of the fringes broadened, and removes it in the same way.
Saturated pixels, at the full scale, are left out of every estimate and divided by 1 + m like the others.

The method ratio works on the image divided by its envelope, the image smoothed by a Gaussian of --envelope
pixels, where the fringes are narrow peaks whatever the scene. The fringes of one camera form a lattice of wave vectors
n a + m b. The generators a and b are found from the strongest peaks of the spectrum of the ratio, or are given with
--lattice, and are refined on the image. Every lattice point up to the order --order, and the pixel-level patterns at the
Nyquist frequency, is kept if it stands more than --significance times above the local level of the spectrum. The ratio is
notched at these points and multiplied back by the envelope wherever the envelope exceeds --floor times its maximum;
where the image is darker the image itself is notched. Saturated pixels, at the full scale, take no part in the estimate.

The method notch applies the notch to the image itself, at peaks that are detected on its spectrum, given on the command
line, read from a JSON file or picked with the mouse. Peaks are detected as the local maxima of log10 |F|, computed on the
image tapered over its outer eighth, that exceed a smoothed background by a threshold, in decades, outside a protected
disk of low frequencies and, optionally, outside bands along the frequency axes.

In these two methods each wave vector f_p and its conjugate -f_p receive the notch 1 - exp(-|f - f_p|^2 / (2 w^2)),
applied to the image padded by mirror reflection with the padding tapered to the image mean, so that the borders add no
spurious lines to the spectrum. The zero frequency is untouched, and the mean of the notched image is preserved exactly.
The notch removes the scene's content in its band everywhere, dust rings and incoherently lit structure included, and the
mirrored fringes of the padding are not notched, so within about 1/(2 pi w) pixels of the borders the fringes are removed
only in part.

Frequencies are in cycles per pixel, fx along the columns and fy along the rows (downward): fringes of period P pixels
lie at |f| = 1/P, and the Nyquist limit is 0.5. A band or a notch also takes the scene's content within about 2 w of its
peak, so w should be the smallest width that removes the fringes: 0.006 for the ratio, which is not broadened by the
scene, and 0.008 for the image.

A pseudocolor image is converted back to the scalar quantity it displays by inverting its colormap (--colormap), filtered
and rendered again with the same colormap, as an indexed image when the colormap has at most 256 entries. Any other RGB
image is filtered on its luminance or on each channel, which suits natural colors but not pseudocolor. An RGB image with
three equal channels is treated as grayscale.

Examples
  python tools/fringe_filter.py mode.png -o mode_filtered.png --diagnostic mode_diagnostic.png --save-peaks peaks.json
  python tools/fringe_filter.py other.png --peaks-file peaks.json
  python tools/fringe_filter.py beam.png --lattice 0.034,-0.002,0.0115,0.097 --envelope 15
  python tools/fringe_filter.py face.png --region 363,304,214 --no-lattice --free-significance 5.5 --envelope 20 --refine 1
  python tools/fringe_filter.py mode.png --method notch --pick --save-peaks peaks.json
  python tools/fringe_filter.py beam.png --colormap inferno --method notch --threshold 0.6 --mask 0.05
  python tools/fringe_filter.py --self-test
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import argparse
import json
import sys
import warnings
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import fft, ndimage
from scipy.spatial import cKDTree

LUMA = np.array([0.2126, 0.7152, 0.0722])   # Rec. 709 luminance weights
DEFAULTS = dict(width=0.008, threshold=1.0, protect_radius=0.02, protect_axes=0.0, max_peaks=10, method="local", ratio_width=0.006,
                envelope=15.0, order=4, significance=5.0, floor=0.02, lattice_threshold=0.6, free_significance=10.0, protect=1.5,
                refine=2)
REFERENCE_STEP = 3.0                         # the reference bands of the method local lie this many band widths from the fringe
NOISE_LEVELS = 2.0                           # the reference power counted as noise, in units of its median, which the gain ignores
DECIMATION = 4                               # the basebands of the method local are computed on a grid this many pixels apart
NYQUIST = [(0.5, 0.0), (0.0, 0.5), (0.5, 0.5), (0.5, -0.5)]
SMOOTH_BINS = 8                              # standard deviation, in frequency bins, of the smoothed spectral background


def load_image(path):
    """The image as float64, (H, W) for grayscale or (H, W, 3) for color, and its full-scale value (255 or 65535)."""
    image = Image.open(path)
    if image.mode.startswith("I"):
        return np.asarray(image, dtype=np.float64), 65535.0
    rgb = np.asarray(image.convert("RGB"), dtype=np.float64)
    gray = np.array_equal(rgb[..., 0], rgb[..., 1]) and np.array_equal(rgb[..., 1], rgb[..., 2])
    return (rgb[..., 0].copy() if gray else rgb), 255.0


def save_image(path, data, full, table=None, index=None):
    """Write a grayscale or RGB array with 8 or 16 bits per sample and no metadata, or, with the color table of a pseudocolor image of at
    most 256 entries and the index of each pixel in it, an indexed image with that table."""
    if table is not None and index is not None and len(table) <= 256 and Path(path).suffix.lower() == ".png":
        image = Image.fromarray(np.clip(index, 0, len(table) - 1).astype(np.uint8), mode="P")
        image.putpalette(np.round(np.asarray(table) * 255).astype(np.uint8).ravel().tolist())
        image.save(path, optimize=True)
        return
    data = np.clip(np.rint(data), 0, full)
    image = Image.fromarray(data.astype(np.uint16 if full > 255 else np.uint8))
    image.save(path, **({"quality": 95} if Path(path).suffix.lower() in (".jpg", ".jpeg") else {}))


def colormap_table(spec):
    """Color table, (N, 3) in [0, 1], of a matplotlib colormap name or of a text file with one 'R G B' row per entry."""
    if Path(spec).is_file():
        table = np.loadtxt(spec, dtype=np.float64, ndmin=2)[:, :3]
        return table / 255.0 if table.max() > 1.0 else table
    import matplotlib
    cmap = matplotlib.colormaps[spec]
    return cmap(np.linspace(0.0, 1.0, cmap.N))[:, :3]


def invert_colormap(rgb, table):
    """Scalar image in [0, 1] whose rendering is nearest to `rgb` (in [0, 1]), and the median color distance.

    A color that occurs at several places of the table, as in cyclic colormaps, takes the occurrence closest to the local
    mean index of the unambiguous pixels around it.
    """
    colors, inverse = np.unique(np.round(table * 255).astype(int), axis=0, return_inverse=True)
    places = [np.flatnonzero(inverse.ravel() == k) for k in range(len(colors))]
    distance, nearest = cKDTree(colors / 255.0).query(rgb.reshape(-1, 3), workers=1)
    nearest = nearest.reshape(rgb.shape[:2])
    index = np.array([p[0] for p in places], dtype=np.float64)[nearest]
    repeated = [k for k, p in enumerate(places) if len(p) > 1 and (nearest == k).any()]
    if repeated:
        known = ~np.isin(nearest, repeated)
        local = ndimage.gaussian_filter(index * known, 2.0) / np.maximum(ndimage.gaussian_filter(known * 1.0, 2.0), 1e-12)
        for k in repeated:
            where = nearest == k
            index[where] = places[k][np.argmin(np.abs(local[where][:, None] - places[k][None, :]), axis=1)]
    return index / (len(table) - 1), float(np.median(distance))


def apply_colormap(scalar, table):
    """RGB rendering, in [0, 1], of a scalar image in [0, 1]."""
    return table[np.clip(np.rint(scalar * (len(table) - 1)), 0, len(table) - 1).astype(int)]


def taper(shape, width):
    """Window equal to 1 inside and falling to 0 as a raised cosine over `width` samples at each border."""
    ramp = 0.5 - 0.5 * np.cos(np.pi * (np.arange(width) + 0.5) / width)
    rows, cols = (np.concatenate([ramp, np.ones(n - 2 * width), ramp[::-1]]) for n in shape)
    return rows[:, None] * cols[None, :]


def prepare(image, pad=None):
    """The image minus its mean, mirror-padded (by one eighth of the longer side unless `pad` is given) and tapered to zero
    over the padding; its mean, the FFT shape and the padding width."""
    pad, mean = int(min(max(image.shape) // 8 if pad is None else pad, min(image.shape) - 1)), image.mean()
    padded = np.pad(image - mean, pad, mode="reflect")
    padded *= taper(padded.shape, pad)
    return padded, mean, tuple(fft.next_fast_len(n, real=True) for n in padded.shape), pad


def canonical(f):
    """Representative of the pair +-f, with components in [-0.5, 0.5) and fx > 0, or fx = 0 and fy >= 0."""
    fx, fy = ((np.asarray(f, dtype=np.float64)[:2] + 0.5) % 1.0) - 0.5
    return (float(fx), float(fy)) if fx > 0 or (fx == 0 and fy >= 0) else (float(-fx), float(-fy))


def pair_distance(f, g):
    """Distance from f to the nearer of +-g, with the periodicity of the spectrum."""
    return min(np.hypot(*((np.subtract(f, np.multiply(s, g)) + 0.5) % 1.0 - 0.5)) for s in (1, -1))


def log_spectrum(image):
    """log10 |F| on the half plane fx >= 0, with fy increasing along axis 0, and the axes fx, fy. The image minus the median
    of its outer eighth is tapered to zero over that eighth, and not mirrored, so that mirrored fringes and the edges of
    the window do not appear as peaks of their own."""
    shape = tuple(fft.next_fast_len(n, real=True) for n in image.shape)
    window = taper(image.shape, min(image.shape) // 8)
    windowed = (image - np.median(image[window < 1])) * window
    level = np.log10(np.abs(fft.rfft2(windowed, s=shape, workers=1)) + 1e-12)
    return np.fft.fftshift(level, axes=0), np.fft.rfftfreq(shape[1]), np.fft.fftshift(np.fft.fftfreq(shape[0]))


def detect_peaks(image, width=DEFAULTS["width"], threshold=DEFAULTS["threshold"], protect_radius=DEFAULTS["protect_radius"],
                 protect_axes=DEFAULTS["protect_axes"], max_peaks=DEFAULTS["max_peaks"]):
    """Fringe peaks of a scalar image as canonical (fx, fy), strongest first, and their heights above the background."""
    level, fx, fy = log_spectrum(image)
    rough = ndimage.gaussian_filter(level, SMOOTH_BINS)
    excess = level - ndimage.gaussian_filter(np.minimum(level, rough + 0.5), SMOOTH_BINS)   # peaks clipped first
    FX, FY = np.meshgrid(fx, fy)
    allowed = (np.hypot(FX, FY) > protect_radius) & (np.abs(FX) >= protect_axes) & (np.abs(FY) >= protect_axes)
    half = max(2, int(round(width * len(fy))))
    maxima = (excess == ndimage.maximum_filter(excess, size=2 * half + 1)) & allowed & (excess > threshold)
    rows, cols = np.nonzero(maxima)
    peaks, heights = [], []
    for r, c in zip(rows[np.argsort(-excess[maxima])], cols[np.argsort(-excess[maxima])]):
        f = canonical((fx[c], fy[r]))                       # bins are far narrower than any notch
        if all(pair_distance(f, q) > 2 * width for q in peaks):
            peaks.append(f)
            heights.append(float(excess[r, c]))
        if len(peaks) == max_peaks:
            break
    return peaks, heights


def notch_filter(image, peaks, width=DEFAULTS["width"], pad=None, mask=0.0):
    """The scalar image with Gaussian notches at +-each peak; the mean is preserved. The width is one number or one per peak.

    With mask > 0 the removed component is kept only where the image, smoothed over 1/(2 pi w) pixels, exceeds `mask`
    times its maximum, with an edge of the same smoothness.
    """
    if not peaks:
        return image.copy()
    widths = np.broadcast_to(np.asarray(width, dtype=np.float64), (len(peaks),))
    padded, mean, shape, pad = prepare(image, pad)
    fy, fx = np.fft.fftfreq(shape[0])[:, None], np.fft.rfftfreq(shape[1])[None, :]
    response = np.ones((shape[0], shape[1] // 2 + 1))
    for (u, v), w in zip(peaks, widths):
        for s in (1, -1):
            dx, dy = (fx - s * u + 0.5) % 1.0 - 0.5, (fy - s * v + 0.5) % 1.0 - 0.5
            response *= 1.0 - np.exp(-(dx ** 2 + dy ** 2) / (2.0 * w ** 2))
    response[0, 0] = 1.0
    out = fft.irfft2(fft.rfft2(padded, s=shape, workers=1) * response, s=shape, workers=1)
    removed = image - out[pad:pad + image.shape[0], pad:pad + image.shape[1]] - mean
    if mask > 0:
        scale = 1.0 / (2.0 * np.pi * widths.min())
        smooth = ndimage.gaussian_filter(image, scale)
        removed *= ndimage.gaussian_filter((smooth > mask * smooth.max()).astype(np.float64), scale)
    return image - (removed - removed.mean())


def envelope(image, valid, sigma):
    """The image smoothed by a Gaussian of `sigma` pixels over its valid pixels only."""
    num = ndimage.gaussian_filter(np.where(valid, image, 0.0), sigma)
    den = ndimage.gaussian_filter(valid.astype(np.float64), sigma)
    return num / np.maximum(den, 1e-6)


def ratio_and_weight(image, valid, env, floor=0.03):
    """The ratio image / envelope - 1 and the weight (envelope / its maximum)^2, both zero where the envelope is below
    `floor` times its maximum or the pixel is not valid; the weight is the inverse variance of the ratio for shot noise."""
    top = np.percentile(env[valid], 99.9) if valid.any() else env.max()
    inside = valid & (env > floor * top)
    return np.where(inside, image / np.maximum(env, 1e-12) - 1.0, 0.0), np.where(inside, (env / top) ** 2, 0.0)


class RatioSpectrum:
    """The amplitude spectrum, per unit weight, of the weighted ratio of an image to its envelope, on a grid twice as fine
    as the image's own frequencies, with the search and refinement of peaks and the local level of the spectrum."""

    def __init__(self, image, valid, sigma):
        ratio, weight = ratio_and_weight(image, valid, envelope(image, valid, sigma))
        self.n = fft.next_fast_len(2 * max(image.shape))
        self.amp = np.abs(fft.fft2(weight * ratio, s=(self.n, self.n), workers=1)) / max(weight.sum(), 1e-12)

    def _index(self, f):
        return int(round(f[1] * self.n)) % self.n, int(round(f[0] * self.n)) % self.n

    def _window(self, f, radius):
        i0, j0 = self._index(f)
        k = int(np.ceil(radius * self.n))
        rows, cols = (np.arange(i0 - k, i0 + k + 1) % self.n), (np.arange(j0 - k, j0 + k + 1) % self.n)
        offsets = np.arange(-k, k + 1) / self.n
        return self.amp[np.ix_(rows, cols)], i0, j0, k, offsets

    def peak(self, f, radius):
        """The frequency of the largest amplitude within `radius` of f, refined by a parabola through the logarithm of the
        amplitude along each axis, and that amplitude."""
        sub, i0, j0, k, _ = self._window(f, radius)
        a, b = np.unravel_index(np.argmax(sub), sub.shape)
        log = np.log(sub + 1e-300)
        fy, fx = (i0 - k + a) / self.n, (j0 - k + b) / self.n
        if 0 < a < sub.shape[0] - 1:
            den = log[a - 1, b] - 2 * log[a, b] + log[a + 1, b]
            fy += 0.5 * (log[a - 1, b] - log[a + 1, b]) / den / self.n if den != 0 else 0.0
        if 0 < b < sub.shape[1] - 1:
            den = log[a, b - 1] - 2 * log[a, b] + log[a, b + 1]
            fx += 0.5 * (log[a, b - 1] - log[a, b + 1]) / den / self.n if den != 0 else 0.0
        return canonical((fx, fy)), float(sub[a, b])

    def level(self, f, r_in=0.006, r_out=0.012):
        """The median amplitude in the ring r_in < |f' - f| < r_out: the local level against which a peak is judged."""
        sub, _, _, _, offsets = self._window(f, r_out)
        dist = np.hypot(*np.meshgrid(offsets, offsets))
        return float(np.median(sub[(dist > r_in) & (dist < r_out)]))

    def strongest(self, protect, threshold, max_peaks):
        """Local maxima of log10 of the amplitude that exceed a smoothed background by `threshold` decades, outside the disk
        |f| < protect, as canonical frequencies, strongest first."""
        level = np.log10(np.fft.fftshift(self.amp) + 1e-300)
        f = np.fft.fftshift(np.fft.fftfreq(self.n))
        rough = ndimage.gaussian_filter(level, 2 * SMOOTH_BINS)
        excess = level - ndimage.gaussian_filter(np.minimum(level, rough + 0.5), 2 * SMOOTH_BINS)
        FX, FY = np.meshgrid(f, f)
        maxima = (excess == ndimage.maximum_filter(excess, size=9)) & (np.hypot(FX, FY) > protect) & (excess > threshold)
        rows, cols = np.nonzero(maxima)
        order = np.argsort(-excess[rows, cols])
        found = []
        for r, c in zip(rows[order], cols[order]):
            q = canonical((f[c], f[r]))
            if all(pair_distance(q, g) > 0.003 for g in found):
                found.append(q)
            if len(found) == max_peaks:
                break
        return found


def lattice_from_peaks(peaks, order=DEFAULTS["order"], tol=0.0025):
    """Two generators a, b that explain the most peaks, each up to its sign, as n a + m b with |n|, |m| <= order, refined by
    least squares; one generator and None when the peaks are harmonics of a single fringe; None when there are none."""
    P = np.array(peaks, dtype=np.float64).reshape(-1, 2)
    if len(P) == 0:
        return None
    best = None
    for i in range(min(len(P), 8)):
        for j in range(i + 1, min(len(P), 8)):
            for sign in (1.0, -1.0):
                M = np.column_stack([P[i], sign * P[j]])
                if abs(np.linalg.det(M)) < 1e-6:
                    continue
                rows, targets = [], []
                for q in P:
                    for sq in (1.0, -1.0):
                        nm = np.rint(np.linalg.solve(M, sq * q))
                        if 0 < np.abs(nm).sum() and np.abs(nm).max() <= order and np.hypot(*(sq * q - M @ nm)) < tol:
                            rows.append(nm)
                            targets.append(sq * q)
                            break
                score = len(rows) - 1e-3 * (np.hypot(*P[i]) + np.hypot(*P[j]))
                if best is None or score > best[0]:
                    best = (score, rows, targets)
    if best is None or len(best[1]) < 2 or np.linalg.matrix_rank(np.array(best[1])) < 2:
        return (tuple(P[0]), None)
    sol = np.linalg.lstsq(np.array(best[1]), np.array(best[2]), rcond=None)[0]
    return tuple(sol[0]), tuple(sol[1])


def lattice_points(a, b, order=DEFAULTS["order"], fmax=0.49):
    """The canonical points n a + m b, |n|, |m| <= order, 0 < |f| < fmax, each pair +-f once; with b None, the harmonics of a."""
    points = []
    for n in range(-order, order + 1):
        for m in (range(-order, order + 1) if b is not None else (0,)):
            if n == 0 and m == 0:
                continue
            f = canonical(n * np.asarray(a) + (m * np.asarray(b) if b is not None else 0.0))
            if np.hypot(*f) < fmax and all(pair_distance(f, q) > 1e-9 for q in points):
                points.append(f)
    return points


def refine_generators(spectrum, a, b, radius=0.004):
    """The generators refined from the measured positions of their low orders, where these stand out of the spectrum."""
    combos = ((1, 0), (2, 0), (3, 0)) if b is None else ((1, 0), (0, 1), (1, 1), (1, -1), (2, 0), (0, 2), (2, 1), (1, 2))
    rows, targets = [], []
    for n, m in combos:
        f0 = n * np.asarray(a) + (m * np.asarray(b) if b is not None else 0.0)
        if np.hypot(*f0) > 0.48:
            continue
        f, height = spectrum.peak(f0, radius)
        if height > 8 * spectrum.level(f0):
            for s in (1, -1):                               # the measured point is canonical: take the sign nearest f0
                delta = (s * np.asarray(f) - f0 + 0.5) % 1.0 - 0.5
                if np.hypot(*delta) < 2 * radius:
                    rows.append((n, m))
                    targets.append(f0 + delta)
                    break
    if b is None:
        if rows:
            return tuple(np.mean([t / n for (n, _), t in zip(rows, targets)], axis=0)), None
        return tuple(a), None
    A = np.array(rows, dtype=np.float64)
    if len(rows) >= 2 and np.linalg.matrix_rank(A) == 2:
        sol = np.linalg.lstsq(A, np.array(targets), rcond=None)[0]
        return tuple(sol[0]), tuple(sol[1])
    return tuple(a), tuple(b)


def find_lattice(image, valid, sigma=DEFAULTS["envelope"], hint=None, order=DEFAULTS["order"], significance=DEFAULTS["significance"],
                 threshold=DEFAULTS["lattice_threshold"], protect=0.012, nyquist=True):
    """The fringe wave vectors of an image: the points of its fringe lattice, found from the spectrum of the ratio or from
    the generators `hint`, that stand more than `significance` times above the local level, with the pixel-level patterns
    at the Nyquist frequency. Returns the wave vectors and a record of the lattice."""
    spectrum = RatioSpectrum(image, valid, sigma)
    if hint is None:
        lattice = lattice_from_peaks(spectrum.strongest(protect, threshold, 12), order)
        if lattice is None:
            return [], dict(a=None, b=None, kept=[], heights=[])
        a, b = lattice
    else:
        a, b = hint
    a, b = refine_generators(spectrum, a, b)
    candidates = lattice_points(a, b, order) + (NYQUIST if nyquist else [])
    kept, heights = [], []
    for f in candidates:
        g, height = spectrum.peak(f, 0.0015)
        ratio = height / max(spectrum.level(f), 1e-300)
        if ratio > significance:
            kept.append(g if f not in NYQUIST else f)
            heights.append(ratio)
    return kept, dict(a=a, b=b, kept=kept, heights=heights)


def ratio_notch(image, valid, peaks, width=DEFAULTS["ratio_width"], sigma=DEFAULTS["envelope"], floor=DEFAULTS["floor"], pad=None,
                departure=0.5, plain_width=0.010):
    """The image with its multiplicative fringes removed: E notch(image / E) where the envelope E exceeds `floor` times its
    maximum and the image, freed of its fringes by the plain notch, departs from E by less than `departure` of E; the plain
    notch of the image elsewhere: at the dark background and at the sharp edges of bright objects, where the ratio carries
    the structure of the scene. The plain notch at a wave vector f is |f|/4 wide, within width and `plain_width`, because
    the image itself needs wider notches than the ratio but the scene must keep its frequencies below |f|. A smooth blend
    joins the two."""
    if not peaks:
        return np.asarray(image, dtype=np.float64).copy()
    env = envelope(image, valid, sigma)
    top = np.percentile(env, 99.95)
    ratio = np.where(env > floor * top, image / np.maximum(env, 1e-12), 1.0)
    plain = notch_filter(image, peaks, [float(np.clip(np.hypot(*f) / 4, width, plain_width)) for f in peaks], pad)
    trust = ndimage.gaussian_filter(np.clip(1 - np.abs(plain / np.maximum(env, 1e-12) - 1) / departure, 0.0, 1.0), sigma / 2)
    blend = np.clip((env / top - floor) / (3 * floor), 0.0, 1.0) * trust
    return blend * env * notch_filter(ratio, peaks, width, pad) + (1 - blend) * plain


def ratio_log_spectrum(image, valid, sigma=DEFAULTS["envelope"]):
    """log10 of the amplitude spectrum of the weighted ratio, on the half plane fx >= 0 like log_spectrum."""
    ratio, weight = ratio_and_weight(image, valid, envelope(image, valid, sigma))
    shape = tuple(fft.next_fast_len(n, real=True) for n in image.shape)
    level = np.log10(np.abs(fft.rfft2(weight * ratio, s=shape, workers=1)) + 1e-12)
    return np.fft.fftshift(level, axes=0), np.fft.rfftfreq(shape[1]), np.fft.fftshift(np.fft.fftfreq(shape[0]))


# the method local --------------------------------------------------------------------------------------------------------------
def _decimable(n, d):
    """the smallest length at least n that is d times a fast FFT length, and that FFT length"""
    m = int(np.ceil(n / d))
    while fft.next_fast_len(m) != m:
        m += 1
    return m * d, m


def is_nyquist(k):
    """whether the pattern of wave vector k equals its conjugate, as the pixel-level patterns at the Nyquist frequency do"""
    return all(abs(2 * c - round(2 * c)) < 1e-9 for c in k[:2])


def band_width(k, width=DEFAULTS["ratio_width"]):
    """the standard deviation, in cycles per pixel, of the band of the method local at k: width, or |k|/6 when that is smaller, so that
    the band and its reference bands stay clear of the zero frequency"""
    f = np.hypot(*k[:2])
    return width if is_nyquist(k) else min(width, f / 6.0)


class Bands:
    """Gaussian bands of an image: the spectrum of weight times data and of the weight, on a grid zero-padded beyond four standard
    deviations of the narrowest band, so that nothing wraps around, the baseband of each band on a grid DECIMATION pixels apart, where
    it is sampled finely enough, and the sum of fields given on that grid, each moved back to its band, on every pixel."""

    def __init__(self, data, weight, s_min=0.003, d=DECIMATION):
        H, W = data.shape
        margin = int(np.ceil(4.0 / (2.0 * np.pi * s_min))) + 8
        (self.Ny, self.my), (self.Nx, self.mx) = _decimable(H + margin, d), _decimable(W + margin, d)
        self.d, self.shape = d, (H, W)
        self.F = fft.fft2(weight * data, s=(self.Ny, self.Nx), workers=1)
        self.Fw = fft.fft2(weight, s=(self.Ny, self.Nx), workers=1)
        self.u = np.r_[0:(self.my + 1) // 2, -(self.my // 2):0][:, None]       # the frequency bins of the decimated grid, in FFT order
        self.v = np.r_[0:(self.mx + 1) // 2, -(self.mx // 2):0][None, :]
        self.sum = np.zeros((self.Ny, self.Nx), complex)
        self._weight = {}

    def _bins(self, c):
        return int(round(c[1] * self.Ny)), int(round(c[0] * self.Nx))

    def baseband(self, c, s, F=None):
        """the band of standard deviation s at c, demodulated at the frequency bin nearest c, on the decimated grid"""
        jc, ic = self._bins(c)
        fy = ((jc + self.u) / self.Ny - c[1] + 0.5) % 1.0 - 0.5
        fx = ((ic + self.v) / self.Nx - c[0] + 0.5) % 1.0 - 0.5
        block = (self.F if F is None else F)[(jc + self.u) % self.Ny, (ic + self.v) % self.Nx] * np.exp(-(fx ** 2 + fy ** 2) / (2 * s ** 2))
        return fft.ifft2(block, workers=1) / self.d ** 2

    def weight(self, s):
        """the weight smoothed by the Gaussian of the bands of width s, on the decimated grid"""
        if s not in self._weight:
            self._weight[s] = self.baseband((0.0, 0.0), s, self.Fw).real
        return self._weight[s]

    def amplitude(self, c, s):
        """the local complex amplitude of the band at c, the normalized convolution, brought smoothly to zero where the smoothed weight
        falls from 0.1 to 0.01 of its maximum, beyond the valid pixels, so that the sum of the bands has no step to ring at"""
        D = self.weight(s)
        t = np.clip((D / D.max() - 0.01) / 0.09, 0.0, 1.0)
        return self.baseband(c, s) / np.maximum(D, 0.01 * D.max()) * t * t * (3.0 - 2.0 * t)

    def add(self, field, c, factor=1.0):
        """add the real part of factor times the field, given on the decimated grid in the baseband of c, moved to its band"""
        jc, ic = self._bins(c)
        self.sum[(jc + self.u) % self.Ny, (ic + self.v) % self.Nx] += factor * fft.fft2(field, workers=1) * self.d ** 2

    def synthesis(self):
        """the real part of the sum of the fields added, on every pixel of the image"""
        return fft.ifft2(self.sum, workers=1).real[:self.shape[0], :self.shape[1]]

    def coarse(self, image):
        """an image of the shape of the data sampled on the decimated grid, zero beyond it"""
        out = np.zeros((self.my, self.mx))
        part = image[::self.d, ::self.d]
        out[:part.shape[0], :part.shape[1]] = part
        return out


def reference_bands(k, peaks, s, step=REFERENCE_STEP, protect=0.008):
    """the centers of the reference bands of the band at k, with their kind: step s inward and outward along k (radial) and step s to
    either side at the radius of k (azimuthal). Those within 2.5 s of a fringe wave vector or nearer than protect to the origin are left
    out"""
    f = np.hypot(*k)
    u = np.asarray(k, dtype=np.float64) / f
    v = np.array([-u[1], u[0]])
    t = step * s / f
    candidates = [(np.asarray(k) + sign * step * s * u, "radial") for sign in (1, -1)]
    candidates += [(f * (np.cos(t) * u + sign * np.sin(t) * v), "azimuthal") for sign in (1, -1)]
    return [(tuple(c), kind) for c, kind in candidates if np.hypot(*c) > protect and all(pair_distance(c, p) > 2.5 * s for p in peaks)]


def fringe_field(image, valid, peaks, width=DEFAULTS["ratio_width"], sigma=DEFAULTS["envelope"], floor=DEFAULTS["floor"],
                 protect=DEFAULTS["protect"], region=None, env=None):
    """The fringe modulation m of the image at the wave vectors peaks: the sum over the wave vectors of the local fringe of the ratio
    image / env - 1, each times its gain (module docstring, steps 2 and 3). env is the envelope, by default the image smoothed by a
    Gaussian of sigma pixels over its valid pixels. The ratio is used where env exceeds floor times its maximum and the pixel is valid.
    With a region, m is multiplied by it on every pixel as well, so that the image outside the region is left exactly as it was.
    Returns m, the envelope and, per wave vector, its band width and its median gain over the image."""
    env = envelope(image, valid, sigma) if env is None else env
    top = np.percentile(env[valid], 99.9) if valid.any() else env.max()
    inside = valid & (env > floor * top)
    bands = Bands(np.where(inside, image / np.maximum(env, 1e-12) - 1.0, 0.0), inside.astype(np.float64),
                  s_min=min(band_width(k, width) for k in peaks))
    zone = None if region is None else bands.coarse(np.asarray(region, dtype=np.float64))
    record = []
    for k in peaks:
        s = band_width(k, width)
        a = bands.amplitude(k, s)
        gain = np.ones(a.shape)
        refs = reference_bands(k, peaks, s) if protect > 0 and not is_nyquist(k) else []
        if refs:
            smooth = 1.0 / (2.0 * np.pi * s) / bands.d
            power = ndimage.gaussian_filter(np.abs(a) ** 2, smooth)
            levels = {kind: [ndimage.gaussian_filter(np.abs(bands.amplitude(c, s)) ** 2, smooth) for c, t in refs if t == kind]
                      for kind in ("radial", "azimuthal")}
            reference = np.max([np.mean(v, axis=0) for v in levels.values() if v], axis=0)
            D = bands.weight(s)
            core = (D > 0.5 * D.max()) & (zone > 0.5 if zone is not None else True)
            noise = np.median(reference[core]) if core.any() else 0.0
            gain = np.clip(1.0 - protect * np.maximum(reference - NOISE_LEVELS * noise, 0.0) / np.maximum(power, 1e-30), 0.0, 1.0)
        if zone is not None:
            gain = gain * zone
        bands.add(gain * a, k, 1.0 if is_nyquist(k) else 2.0)
        D = bands.weight(s)
        where = (D > 0.5 * D.max()) & (zone > 0.5 if zone is not None else True)
        record.append(dict(k=tuple(float(c) for c in k), width=float(s), gain=float(np.median(gain[where])) if where.any() else 0.0))
    m = bands.synthesis()
    return (m if region is None else m * np.asarray(region, dtype=np.float64)), env, record


def scene_envelope(image, valid, peaks, width=DEFAULTS["ratio_width"], sigma=DEFAULTS["envelope"]):
    """the image, freed of its fringes, without its content in the bands of the wave vectors peaks: an envelope that follows the scene
    at every other frequency, its edges included, at least 0.05 times the image smoothed by a Gaussian of sigma pixels"""
    bands = Bands(np.where(valid, image, 0.0), valid.astype(np.float64), s_min=min(band_width(k, width) for k in peaks))
    for k in peaks:
        bands.add(bands.amplitude(k, band_width(k, width)), k, 1.0 if is_nyquist(k) else 2.0)
    smooth = envelope(image, valid, sigma)
    return np.where(valid, np.maximum(image - bands.synthesis(), 0.05 * smooth), smooth)


def local_notch(image, valid, peaks, width=DEFAULTS["ratio_width"], sigma=DEFAULTS["envelope"], floor=DEFAULTS["floor"],
                protect=DEFAULTS["protect"], region=None, refine=DEFAULTS["refine"]):
    """the image divided by 1 + m, m the fringe modulation at the wave vectors peaks (fringe_field), estimated again refine times
    against the envelope of the scene of the previous result (scene_envelope), and the record of the last estimate"""
    image = np.asarray(image, dtype=np.float64)
    if not peaks:
        return image.copy(), []
    m, _, record = fringe_field(image, valid, peaks, width, sigma, floor, protect, region)
    out = image / np.clip(1.0 + m, 0.2, None)
    for _ in range(refine):
        m, _, record = fringe_field(image, valid, peaks, width, sigma, floor, protect, region,
                                    env=scene_envelope(out, valid, peaks, width, sigma))
        out = image / np.clip(1.0 + m, 0.2, None)
    return out, record


def find_fringes(image, valid, sigma=DEFAULTS["envelope"], hint=None, order=DEFAULTS["order"], significance=DEFAULTS["significance"],
                 free_significance=DEFAULTS["free_significance"], region=None, protect_radius=0.012, nyquist=True,
                 width=DEFAULTS["ratio_width"], lattice=True):
    """The fringe wave vectors of an image for the method local: the points of its fringe lattice (find_lattice, unless lattice is
    false) and the other peaks of the spectrum of the ratio that stand more than free_significance times above its local level, the
    spectrum taken over the valid pixels where region exceeds 0.5. Returns the wave vectors and a record."""
    sel = valid if region is None else valid & (np.asarray(region) > 0.5)
    record = dict(a=None, b=None, kept=[], heights=[])
    if lattice:
        record = find_lattice(image, sel, sigma, hint, order, significance, protect=protect_radius, nyquist=nyquist)[1]
    kept, heights, free = list(record["kept"]), list(record["heights"]), []
    if free_significance and np.isfinite(free_significance):
        spectrum = RatioSpectrum(image, sel, sigma)
        for f in spectrum.strongest(protect_radius, 0.3, 40):
            g, height = spectrum.peak(f, 0.0015)
            ratio = height / max(spectrum.level(g), 1e-300)
            if ratio > free_significance and all(pair_distance(g, q) > 2 * band_width(g, width) for q in kept):
                kept.append(g)
                heights.append(ratio)
                free.append(g)
    return kept, dict(record, kept=kept, heights=heights, free=free)


def residual_peaks(image, valid, peaks, sigma=DEFAULTS["envelope"], width=DEFAULTS["ratio_width"], significance=DEFAULTS["significance"],
                   region=None, reach=4.0, protect_radius=0.012):
    """the peaks of the spectrum of the ratio of a filtered image that stand more than significance times above the local level within
    reach band widths of a removed wave vector, beyond protect_radius, at most one per wave vector, the most significant of the 40 largest
    local maxima there: the parts of a broadened fringe peak that its band missed"""
    sel = valid if region is None else valid & (np.asarray(region) > 0.5)
    spectrum = RatioSpectrum(image, sel, sigma)
    out = []
    for k in peaks:
        radius = reach * band_width(k, width)
        sub, i0, j0, n, offsets = spectrum._window(k, radius)
        fy = ((i0 / spectrum.n + offsets + 0.5) % 1.0 - 0.5)[:, None]          # the offsets are in cycles per pixel
        fx = ((j0 / spectrum.n + offsets + 0.5) % 1.0 - 0.5)[None, :]
        allowed = (np.hypot(fx, fy) > protect_radius) & (np.hypot(*np.meshgrid(offsets, offsets)) < radius)
        maxima = allowed & (sub == ndimage.maximum_filter(sub, size=5))
        best = None
        for a, b in sorted(zip(*np.nonzero(maxima)), key=lambda rc: -sub[rc])[:40]:
            g, height = spectrum.peak((fx[0, b], fy[a, 0]), 0.0015)
            ratio = height / max(spectrum.level(g), 1e-300)
            if np.hypot(*g) > protect_radius and ratio > significance and (best is None or ratio > best[1]) \
                    and all(pair_distance(g, q) > 1.5 * band_width(g, width) for q in out):
                best = (g, ratio)
        if best is not None:
            out.append(best[0])
    return out


def local_filter(image, valid, peaks=None, second=None, sigma=DEFAULTS["envelope"], hint=None, width=DEFAULTS["ratio_width"],
                 floor=DEFAULTS["floor"], protect=DEFAULTS["protect"], region=None, refine=DEFAULTS["refine"], second_pass=True,
                 significance=DEFAULTS["significance"], free_significance=DEFAULTS["free_significance"], lattice=True):
    """The method local on a scalar image: the wave vectors (find_fringes, unless peaks are given), the removal (local_notch), and the
    second pass at the residual peaks (residual_peaks, unless second, the list of the second pass, is given). Returns the filtered
    image and a record: the lattice, the wave vectors of both passes, their heights, band widths and median gains."""
    image = np.asarray(image, dtype=np.float64)
    if peaks is None:
        peaks, record = find_fringes(image, valid, sigma, hint, significance=significance, free_significance=free_significance,
                                     region=region, width=width, lattice=lattice)
    else:
        record = dict(a=None, b=None, kept=list(peaks), heights=[], free=[])
    out, bands = local_notch(image, valid, peaks, width, sigma, floor, protect, region, refine)
    if second is None:
        second = residual_peaks(out, valid, peaks, sigma, width, significance, region) if (second_pass and peaks) else []
    bands2 = []
    if second:
        out, bands2 = local_notch(out, valid, second, width, sigma, floor, protect, region, refine)
    return out, dict(record, peaks=list(peaks), second=list(second), bands=bands, bands_second=bands2)


def region_disk(shape, x, y, r, edge=10.0):
    """a region for the method local: 1 inside the disk of center (x, y) and radius r pixels, 0 outside, with a linear edge of edge
    pixels centered on the circle"""
    rows, cols = np.indices(shape)
    return np.clip((r - np.hypot(cols - x, rows - y)) / edge + 0.5, 0.0, 1.0)


def scalar_view(data, full, table=None):
    """The scalar image that is analyzed: the inverted colormap, the luminance of RGB, or the grayscale image itself."""
    if table is not None:
        return invert_colormap(data / full, table)[0]
    return data @ LUMA if data.ndim == 3 else data


def filter_image(data, full, peaks, width=DEFAULTS["width"], pad=None, mask=0.0, table=None, rgb_mode="luminance",
                 method="notch", sigma=DEFAULTS["envelope"], floor=DEFAULTS["floor"], local=None, index=False):
    """Filter a grayscale, RGB or pseudocolor image and return it with the input's shape and full scale. With method
    "local" the image is divided by the fringe modulation estimated at the wave vectors peaks and at those of the second pass,
    local["second"], with the options local["protect"], local["region"] and local["refine"] (local_filter). With "ratio" the
    fringes are notched in the image divided by its envelope, and with "notch" the image itself is notched. Pixels at the full
    scale are left out of every estimate. With index and a pseudocolor image, the index of each pixel in the color table is
    returned as well."""
    local = local or {}

    def run(plane, top):
        if method == "local":
            return local_filter(plane, plane < top, peaks, local.get("second", []), sigma, width=width, floor=floor,
                                protect=local.get("protect", DEFAULTS["protect"]), region=local.get("region"),
                                refine=local.get("refine", DEFAULTS["refine"]))[0]
        if method == "ratio":
            return ratio_notch(plane, plane < top, peaks, width, sigma, floor, pad)
        return notch_filter(plane, peaks, width, pad, mask)
    if table is not None:
        scalar = np.clip(run(invert_colormap(data / full, table)[0], 1.0 - 0.5 / len(table)), 0.0, 1.0)
        rendered = apply_colormap(scalar, table) * full
        return (rendered, np.rint(scalar * (len(table) - 1)).astype(int)) if index else rendered
    if data.ndim == 2:
        return np.clip(run(data, full - 0.5), 0, full)
    if rgb_mode == "channels":
        return np.clip(np.dstack([run(data[..., c], full - 0.5) for c in range(3)]), 0, full)
    luminance = data @ LUMA
    if method == "local":                          # the fringes multiply every channel alike
        factor = np.where(luminance > 0, run(luminance, full - 0.5) / np.maximum(luminance, 1e-12), 1.0)
        return np.clip(data * factor[..., None], 0, full)
    return np.clip(data + (run(luminance, full - 0.5) - luminance)[..., None], 0, full)


def write_peaks(path, peaks, width, method="notch", sigma=None, local=None):
    """Write the wave vectors and the settings that repeat the filtering exactly. For the method local the wave vectors of the
    second pass, the band width of each, the protection, the refinements, the region and the median gain of each band are
    written too."""
    record = {"units": "cycles per pixel, fx along the columns and fy along the rows", "width": width, "method": method,
              "peaks": [[round(u, 6), round(v, 6)] for u, v in peaks]}
    if method in ("ratio", "local"):
        record["envelope_pixels"] = sigma
    if method == "local" and local:
        record["second_pass"] = [[round(u, 6), round(v, 6)] for u, v in local.get("second", [])]
        record["band_widths"] = [round(band_width(k, width), 6) for k in list(peaks) + list(local.get("second", []))]
        record["protect"], record["refine"] = local.get("protect", DEFAULTS["protect"]), local.get("refine", DEFAULTS["refine"])
        if local.get("region_disk"):
            record["region_disk_px"] = [round(float(v), 2) for v in local["region_disk"]]
        for key in ("bands", "bands_second"):
            if local.get(key):
                record["median_gain" + ("_second_pass" if key == "bands_second" else "")] = [round(b["gain"], 3) for b in local[key]]
    Path(path).write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n")


def read_peaks(path):
    """The peaks, the width, the method and the whole record written by --save-peaks. A record without a method was made by the
    notch."""
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    return [canonical(p) for p in record["peaks"]], record.get("width"), record.get("method", "notch"), record


def show_spectrum(ax, spectrum, peaks, width, protect_radius):
    """Draw log10 |F| on the full plane, with the notches or bands (circles of radius 2 w, w one number or one per peak) and the
    protected disk (dashed)."""
    from matplotlib.patches import Circle
    level, fx, fy = spectrum
    mirror = np.roll(level[::-1], 1 - len(fy) % 2, axis=0)  # |F(-fx, fy)| = |F(fx, -fy)|
    full = np.hstack([mirror[:, :0:-1], level])
    fxs = np.concatenate([-fx[:0:-1], fx])
    reach = min(0.5, max([0.15] + [1.3 * max(abs(u), abs(v)) for u, v in peaks]))
    shown = full[np.abs(fy) <= reach][:, np.abs(fxs) <= reach]
    ax.imshow(full, cmap="gray", extent=(fxs[0], fxs[-1], fy[-1], fy[0]), vmin=np.percentile(shown, 30),
              vmax=np.percentile(shown, 99.95))
    ax.add_patch(Circle((0, 0), protect_radius, fill=False, ls="--", lw=0.8, color="#0072B2"))
    for (u, v), w in zip(peaks, np.broadcast_to(np.asarray(width, dtype=np.float64), (len(peaks),))):
        for s in (1, -1):
            ax.add_patch(Circle((s * u, s * v), 2 * w, fill=False, lw=0.8, color="#D55E00"))
    ax.set(xlim=(-reach, reach), ylim=(reach, -reach), xlabel="$f_x$ (cycles/pixel)", ylabel="$f_y$ (cycles/pixel)")


def diagnostic(path, data, out, full, table, peaks, width, protect_radius, method="notch", sigma=DEFAULTS["envelope"]):
    """Four panels: the original, its spectrum (of the ratio to the envelope for the method ratio) with the notches, the
    filtered image and the removed component."""
    from matplotlib.figure import Figure
    before, after = scalar_view(data, full, table), scalar_view(out, full, table)
    fig = Figure(figsize=(11, 9), layout="constrained")
    ax = fig.subplots(2, 2)
    for a, img, title in ((ax[0, 0], data, "(a) original"), (ax[1, 0], out, "(c) filtered")):
        a.imshow(img / full, cmap="gray", vmin=0, vmax=1)
        a.set(title=title, xlabel="x (pixels)", ylabel="y (pixels)")
    top = 1.0 - 0.5 / len(table) if table is not None else full - 0.5
    spectrum = ratio_log_spectrum(before, before < top, sigma) if method in ("ratio", "local") else log_spectrum(before)
    widths = [band_width(k, width) for k in peaks] if method == "local" else width
    show_spectrum(ax[0, 1], spectrum, peaks, widths, protect_radius)
    what = "image / envelope" if method in ("ratio", "local") else "image"
    kind = "bands" if method == "local" else "notch pairs"
    ax[0, 1].set_title(f"(b) log$_{{10}}$ |F| of the {what}, {len(peaks)} {kind}, w = {width:g}")
    limit = max(np.percentile(np.abs(before - after), 99.9), 1e-12)
    shown = ax[1, 1].imshow(before - after, cmap="RdBu_r", vmin=-limit, vmax=limit)
    ax[1, 1].set(title="(d) removed component", xlabel="x (pixels)", ylabel="y (pixels)")
    fig.colorbar(shown, ax=ax[1, 1], shrink=0.8)
    fig.savefig(path, dpi=120)


class PeakPicker:
    """Choice of peaks with the mouse: a left click on the spectrum adds the brightest bin within 2 w of the click, a right
    click removes the nearest peak, and the filtered preview is redrawn; closing the window ends the choice."""

    def __init__(self, image, peaks, width, protect_radius, pad, mask, render, spectrum=None, apply=None):
        import matplotlib.pyplot as plt
        self.image, self.peaks, self.width, self.protect_radius = image, list(peaks), width, protect_radius
        self.pad, self.mask, self.render = pad, mask, render
        self.spectrum = spectrum if spectrum is not None else log_spectrum(image)
        self.apply = apply or (lambda img, peaks: notch_filter(img, peaks, self.width, self.pad, self.mask))
        self.fig, (self.ax, preview) = plt.subplots(1, 2, figsize=(14, 6.5), layout="constrained")
        self.fig.suptitle("left click: add the peak nearest the click    right click: remove a peak    close to finish")
        self.preview = preview.imshow(render(image), cmap="gray")
        preview.set(title="filtered image", xlabel="x (pixels)", ylabel="y (pixels)")
        self.fig.canvas.mpl_connect("button_press_event", lambda e: self.click(e.xdata, e.ydata, e.button)
                                    if e.inaxes is self.ax and e.xdata is not None else None)
        self.update()

    def click(self, fx, fy, button):
        f = canonical((fx, fy))
        if int(button) == 1:
            level, fxs, fys = self.spectrum
            near = np.hypot(*np.meshgrid(fxs - f[0], fys - f[1])) < 2 * self.width
            if near.any():
                r, c = np.unravel_index(np.argmax(np.where(near, level, -np.inf)), level.shape)
                f = canonical((fxs[c], fys[r]))
            self.peaks += [f] if all(pair_distance(f, q) > self.width for q in self.peaks) else []
        elif int(button) == 3 and self.peaks:
            self.peaks.pop(int(np.argmin([pair_distance(f, q) for q in self.peaks])))
        self.update()

    def update(self):
        self.ax.clear()
        show_spectrum(self.ax, self.spectrum, self.peaks, self.width, self.protect_radius)
        self.ax.set_title(f"log$_{{10}}$ |F| with {len(self.peaks)} peaks")
        self.preview.set_data(self.render(self.apply(self.image, self.peaks)))
        self.preview.autoscale()
        self.fig.canvas.draw_idle()


def self_test():
    """A Gaussian spot under tilted multiplicative fringes, the same spot without fringes, two colormap inversions, the methods ratio
    and notch on the fringe lattices of the two cameras, and the method local against the method ratio on synthetic photographs with
    the features of the real ones (local_tests)."""
    rng = np.random.default_rng(7)
    y, x = np.mgrid[0:800, 0:900].astype(np.float64)
    w, x0, y0 = 180.0, 452.0, 397.0                         # 1/e^2 intensity radius and center of the spot, in pixels
    spot = np.exp(-2.0 * ((x - x0) ** 2 + (y - y0) ** 2) / w ** 2)
    noise = 0.01 * rng.standard_normal(spot.shape)
    fringed = spot * (1.0 + 0.4 * np.cos(2 * np.pi * (0.106 * x + 0.047 * y) + 0.3)) + noise
    inside = spot > np.exp(-2.0)

    def radius(img):                                        # sqrt(2 <r^2>) within 2.2 w, equal to w for a Gaussian spot
        weight = img * (np.hypot(x - x0, y - y0) < 2.2 * w)
        cx, cy = (weight * x).sum() / weight.sum(), (weight * y).sum() / weight.sum()
        return np.sqrt(2 * (weight * ((x - cx) ** 2 + (y - cy) ** 2)).sum() / weight.sum())

    peaks, _ = detect_peaks(fringed)
    filtered = notch_filter(fringed, peaks)
    gain = np.std((fringed - spot - noise)[inside]) / np.std((filtered - spot - noise)[inside])
    change = radius(filtered) / radius(spot + noise) - 1.0
    clean = spot + noise
    clean_peaks, _ = detect_peaks(clean)
    untouched = np.sqrt(np.mean((notch_filter(clean, clean_peaks) - clean) ** 2))
    far = np.hypot(x - x0, y - y0) > 3 * w
    masked = notch_filter(fringed, peaks, mask=0.02)
    viridis, twilight = colormap_table("viridis"), colormap_table("twilight")
    levels = np.rint(spot * 255) / 255
    back, _ = invert_colormap(np.round(apply_colormap(levels, viridis) * 255) / 255, viridis)
    ramp = np.tile(np.linspace(0.0, 1.0, 400), (40, 1))
    cyclic, _ = invert_colormap(apply_colormap(ramp, twilight), twilight)
    results = [
        (bool(peaks) and pair_distance(peaks[0], (0.106, 0.047)) < 0.002,
         "the fringe peak is detected first" + (f", at ({peaks[0][0]:.4f}, {peaks[0][1]:.4f})" if peaks else "")),
        (gain > 20, f"the fringe amplitude falls by a factor {gain:.0f} (more than 20 required)"),
        (abs(change) < 0.01, f"the second-moment radius changes by {100 * change:+.3f} percent (less than 1 required)"),
        (abs(filtered.mean() - fringed.mean()) < 1e-9, "the mean of the image is preserved"),
        (len(clean_peaks) <= 1 and untouched < 0.1 * 0.01,
         f"without fringes {len(clean_peaks)} peaks are detected and the image changes by {untouched:.1e} rms"),
        (np.abs(masked - fringed)[far].max() < 1e-6 < np.abs(filtered - fringed)[far].max(),
         "with --mask the image far from the spot is left unchanged, and without it the noise there is filtered"),
        (np.abs(back - levels).max() <= 1.0 / 255 + 1e-9, "an 8-bit viridis rendering is inverted to within one entry"),
        (np.abs(cyclic - np.rint(ramp * 509) / 509).max() < 0.01, "a cyclic (twilight) rendering is inverted without jumps"),
    ]
    results += lattice_tests()
    results += local_tests()
    for ok, text in results:
        print(("PASS " if ok else "FAIL ") + text)
    return 0 if all(ok for ok, _ in results) else 1


def synthetic_mode(kind, seed=3):
    """A hexagonal mode with sharp edges times a fringe lattice with slowly drifting phases, with shot and read noise:
    kind "dashes" has periods of 29 and 10 pixels and a non-sinusoidal factor, as the Manta camera of the photographs;
    kind "grid" has two periods of 38 pixels at +-45 degrees, as the FLIR camera. Returns truth, image, generators, center,
    size."""
    rng = np.random.default_rng(seed)
    shape, c, size = ((520, 640), (330.0, 250.0), 120.0) if kind == "dashes" else ((420, 480), (240.0, 205.0), 140.0)
    a, b = ((0.0340, -0.0020), (0.0118, 0.0968)) if kind == "dashes" else ((0.0190, 0.0180), (0.0180, -0.0180))
    y, x = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float64)
    X, Y = x - c[0], y - c[1]
    hexagon = np.max([np.abs(X * np.cos(0.35 + k * np.pi / 3) + Y * np.sin(0.35 + k * np.pi / 3)) for k in range(3)], axis=0)
    truth = 180.0 * np.exp(-2.0 * (hexagon / size) ** 3) + 1.5
    drift = [ndimage.gaussian_filter(rng.standard_normal(shape), 120.0) for _ in range(2)]
    drift = [0.6 * d / d.std() for d in drift]
    phase = [2 * np.pi * (g[0] * x + g[1] * y) + d for g, d in zip((a, b), drift)]
    if kind == "dashes":
        fringes = (1 + 0.3 * np.cos(phase[0])) * (1 + 0.3 * np.tanh(2 * np.cos(phase[1])) / np.tanh(2))
    else:
        fringes = 1 + 0.12 * np.cos(phase[0]) + 0.12 * np.cos(phase[1])
    image = truth * fringes / fringes.mean()
    image = np.clip(np.rint(image + rng.standard_normal(shape) * np.sqrt(0.4 * image + 1.0)), 0, 255)
    return truth, image, (a, b), c, size


def cut_error(out, truth, c, size):
    """rms difference from the truth along six cuts through the center, after a 3-pixel smoothing, per unit peak."""
    out, truth = ndimage.gaussian_filter(out, 3.0), ndimage.gaussian_filter(truth, 3.0)
    s = np.linspace(-1.4 * size, 1.4 * size, 400)
    errors = []
    for k in range(6):
        t = 0.35 + k * np.pi / 6
        at = [c[1] + s * np.sin(t), c[0] + s * np.cos(t)]
        errors.append(np.sqrt(np.mean((ndimage.map_coordinates(out, at, order=1) - ndimage.map_coordinates(truth, at, order=1)) ** 2)))
    return float(np.mean(errors)) / truth.max()


def second_moment_radius(img, c, size):
    y, x = np.indices(img.shape)
    w = np.clip(img - 1.5, 0, None) * (np.hypot(x - c[0], y - c[1]) < 1.6 * size)
    mx, my = (w * x).sum() / w.sum(), (w * y).sum() / w.sum()
    return np.sqrt((w * ((x - mx) ** 2 + (y - my) ** 2)).sum() / w.sum())


def lattice_tests():
    """The method ratio on the two synthetic fringe lattices: the lattice is found, the error along the cuts is compared
    with the plain notch at the same wave vectors, the second-moment radius is kept, and a clean image is left alone."""
    results = []
    for kind, bound in (("dashes", 1.05), ("grid", 0.7)):
        truth, image, (a, b), c, size = synthetic_mode(kind)
        valid = image < 254.5
        peaks, record = find_lattice(image, valid, 15.0 if kind == "dashes" else 20.0, protect=0.012)
        found = all(min([pair_distance(canonical(g), q) for q in peaks] or [1.0]) < 0.002 for g in (a, b))
        true_points = lattice_points(a, b, DEFAULTS["order"]) + NYQUIST
        stray = [q for q in peaks if min(pair_distance(q, t) for t in true_points) > 0.003]
        results.append((found and not stray, f"{kind}: without a hint the generators are found within 0.002 cycles/pixel "
                                             f"and the {len(peaks)} wave vectors removed all lie on the true lattice ({len(stray)} stray)"))
        new = ratio_notch(image, valid, peaks, DEFAULTS["ratio_width"], 15.0 if kind == "dashes" else 20.0)
        old = notch_filter(image, peaks, DEFAULTS["width"])
        e_new, e_old, e_raw = cut_error(new, truth, c, size), cut_error(old, truth, c, size), cut_error(image, truth, c, size)
        results.append((e_new <= bound * e_old, f"{kind}: error along the cuts {100 * e_raw:.2f} % of the peak unfiltered, "
                                                f"{100 * e_old:.2f} % with the notch on the image, {100 * e_new:.2f} % with the ratio "
                                                f"(at most {bound} times the notch required)"))
        change = second_moment_radius(new, c, size) / second_moment_radius(image, c, size) - 1
        results.append((abs(change) < 0.005, f"{kind}: the filter changes the second-moment radius by {100 * change:+.2f} percent "
                                             f"(less than 0.5 required)"))
    truth, _, _, c, size = synthetic_mode("dashes")
    rng = np.random.default_rng(11)
    clean = np.clip(np.rint(truth + rng.standard_normal(truth.shape) * np.sqrt(0.4 * truth + 1.0)), 0, 255)
    peaks, _ = find_lattice(clean, clean < 254.5, 15.0, hint=((0.0340, -0.0020), (0.0118, 0.0968)), nyquist=False)
    change = np.sqrt(np.mean((ratio_notch(clean, clean < 254.5, peaks) - clean) ** 2))
    results.append((len(peaks) <= 2 and change < 0.5, f"without fringes {len(peaks)} lattice points stand out and the image "
                                                      f"changes by {change:.2f} counts rms (noise {np.sqrt(np.mean(0.4 * truth + 1)):.1f})"))
    return results


# the method local on synthetic photographs ----------------------------------------------------------------------------------
SCENES = ("dashes", "frame", "dust", "grid", "lamp")
SCENE_HINTS = {"dashes": ((0.0340, -0.0020), (0.0115, 0.0970)), "grid": ((0.0190, 0.0180), (0.0180, -0.0180))}


def synthetic_scene(name, seed=3):
    """A synthetic photograph with a known truth, for each failure of the notch seen on the real photographs: "dashes", a hexagonal
    mode under the fringes of the Manta camera (synthetic_mode, below the full scale), "frame", the same mode cut by the top of
    the frame, "dust", the same with the Fresnel rings of four dust specks, which the coherent light carries and the fringes multiply,
    "grid", the mode under the grid of the FLIR camera, and "lamp", a mode under three chirped fringes that are not a lattice of two
    generators, with dust rings, on a face whose walls a lamp lights without fringes. Returns the truth, the image, its valid pixels,
    the regions where the error is measured, the wave vectors of the fringes and the center of the mode."""
    rng = np.random.default_rng(seed)
    shape, c, size, peak, kind = {"grid": ((420, 480), (240.0, 205.0), 140.0, 180.0, "grid"),
                                  "lamp": ((540, 720), (400.0, 290.0), 130.0, 110.0, "lamp")}.get(
        name, ((520, 640), (330.0, 70.0 if name == "frame" else 250.0), 120.0, 140.0, "dashes"))
    y, x = np.mgrid[0:shape[0], 0:shape[1]].astype(np.float64)
    X, Y = x - c[0], y - c[1]
    hexagon = np.max([np.abs(X * np.cos(0.35 + k * np.pi / 3) + Y * np.sin(0.35 + k * np.pi / 3)) for k in range(3)], axis=0)
    coherent = peak * np.exp(-2.0 * (hexagon / size) ** 3)
    incoherent = np.zeros(shape)
    if kind == "lamp":                         # bright straight walls lit by the lamp, and its even light on the face
        walls = np.zeros(shape)
        for _ in range(14):
            p0, t, length = rng.uniform([0, 0], [shape[1], shape[0]]), rng.uniform(0, np.pi), rng.uniform(60, 220)
            u = (x - p0[0]) * np.cos(t) + (y - p0[1]) * np.sin(t)
            v = -(x - p0[0]) * np.sin(t) + (y - p0[1]) * np.cos(t)
            walls = np.maximum(walls, np.exp(-v ** 2 / 18.0) * (np.abs(u) < length / 2))
        incoherent = 45.0 + 60.0 * ndimage.gaussian_filter(walls, 1.0)
    specks = [(c[0] + dx, c[1] + dy, z) for dx, dy, z in ((-60, -40, 6.0), (45, 20, 5.0), (10, 75, 7.0), (-90, 60, 5.5))] \
        if name in ("dust", "lamp") else []
    for cx, cy, z in specks:                   # a dark center and chirped rings that fade out over 30 pixels
        r2 = (x - cx) ** 2 + (y - cy) ** 2
        coherent *= 1.0 - 0.5 * np.exp(-r2 / (2 * (0.8 * z) ** 2)) \
            + 0.18 * np.cos(np.pi * r2 / z ** 2) * np.exp(-r2 / 1800.0) * (1 - np.exp(-r2 / (2 * z ** 2)))
    drift = [ndimage.gaussian_filter(rng.standard_normal(shape), 120.0) for _ in range(3)]
    drift = [0.6 * d / d.std() for d in drift]
    if kind == "dashes":
        ks = [(0.0340, -0.0020), (0.0118, 0.0968)]
        ph = [2 * np.pi * (k[0] * x + k[1] * y) + d for k, d in zip(ks, drift)]
        fringes = (1 + 0.3 * np.cos(ph[0])) * (1 + 0.3 * np.tanh(2 * np.cos(ph[1])) / np.tanh(2))
    elif kind == "grid":
        ks = [(0.0190, 0.0180), (0.0180, -0.0180)]
        fringes = 1 + sum(0.12 * np.cos(2 * np.pi * (k[0] * x + k[1] * y) + d) for k, d in zip(ks, drift))
    else:
        ks = [(0.01714, 0.01710), (0.01438, -0.01718), (0.03346, 0.00068)]
        chirp = 2 * np.pi * 0.0008 * ((x - shape[1] / 2) ** 2 + (y - shape[0] / 2) ** 2) / 600.0
        fringes = 1 + sum(a * np.cos(2 * np.pi * (k[0] * x + k[1] * y) + d + chirp) for k, d, a in zip(ks, drift, (0.06, 0.10, 0.09)))
    truth = coherent + incoherent + 1.5
    image = coherent * fringes / fringes.mean() + incoherent + 1.5
    image = np.clip(np.rint(image + rng.standard_normal(shape) * np.sqrt(0.4 * image + 1.0)), 0, 255)
    valid = image < 254.5
    lit = coherent > 0.1 * coherent.max()
    regions = {"mode": lit & valid}
    if name == "frame":
        regions["frame edge"] = lit & valid & (y < 40)
    if specks:
        regions["dust rings"] = np.any([np.hypot(x - cx, y - cy) < 60 for cx, cy, _ in specks], axis=0) & valid
    if kind == "lamp":
        regions["walls"] = (incoherent > 50.0) & (coherent < 0.05 * coherent.max())
    regions["dark"] = (coherent < 0.01 * coherent.max()) & (incoherent < 46.0)
    return truth, image, valid, regions, ks, c


def scene_errors(out, truth, image, valid, regions, peak, s=2.0):
    """per region, in percent of the peak of the mode, the rms of the error of out, smoothed over the valid pixels by a Gaussian of s
    pixels, and for the regions without fringes (walls, dark) the rms change from the image instead"""
    def smooth(e):
        return ndimage.gaussian_filter(np.where(valid, e, 0.0), s) / np.maximum(ndimage.gaussian_filter(valid * 1.0, s), 1e-9)
    error, change = smooth(out - truth), smooth(out - image)
    return {k: float(100 * np.sqrt(np.mean((change if k in ("walls", "dark") else error)[m] ** 2)) / peak)
            for k, m in regions.items() if m.any()}


def local_tests():
    """The method local against the method ratio on the synthetic scenes: the error in the mode, at the edge of the frame and at the
    dust rings, the change of the walls lit by the lamp and of the dark background, and a clean image left alone."""
    results, table = [], {}
    for name in SCENES:
        truth, image, valid, regions, ks, c = synthetic_scene(name)
        peak = np.percentile(truth[regions["mode"]], 99)
        sigma = 20.0 if name in ("grid", "lamp") else 15.0
        hint = SCENE_HINTS["grid" if name in ("grid", "lamp") else "dashes"]
        old, _ = find_lattice(image, valid, sigma, hint=hint)
        before = scene_errors(ratio_notch(image, valid, old, DEFAULTS["ratio_width"], sigma), truth, image, valid, regions, peak)
        if name == "lamp":                     # no lattice: the free peaks within the disk lit by the coherent light
            region = region_disk(image.shape, c[0], c[1], 150.0)
            new, rec = local_filter(image, valid, None, None, sigma, region=region, free_significance=5.5, lattice=False, refine=1)
            alone, _ = local_filter(image, valid, rec["peaks"], rec["second"], sigma, refine=1)
            before["walls without the region"] = before["walls"]
            after = dict(scene_errors(new, truth, image, valid, regions, peak),
                         **{"walls without the region": scene_errors(alone, truth, image, valid, regions, peak)["walls"]})
            found = all(min(pair_distance(canonical(k), q) for q in rec["peaks"] + rec["second"]) < 0.002 for k in ks)
            results.append((found, "lamp: the three fringes that are not a lattice are found within 0.002 cycles/pixel"))
        else:
            new, rec = local_filter(image, valid, None, None, sigma, hint=hint)
            after = scene_errors(new, truth, image, valid, regions, peak)
        table[name] = (before, after)
    bounds = {("dashes", "mode"): 1.0, ("frame", "mode"): 0.75, ("frame", "frame edge"): 0.55, ("dust", "mode"): 0.9,
              ("dust", "dust rings"): 0.9, ("grid", "mode"): 1.0, ("lamp", "mode"): 0.95, ("lamp", "dust rings"): 1.0,
              ("lamp", "walls"): 0.05, ("lamp", "walls without the region"): 1.0, ("lamp", "dark"): 0.1}
    for name, (before, after) in table.items():
        for key in before:
            what = "change" if key.startswith(("walls", "dark")) else "error"
            if key == "dark" and name != "lamp":      # the noise of the dark background, left almost as it was by both methods
                results.append((after[key] < 0.15, f"{name}, dark background: change {before[key]:.3f} % of the peak with the method "
                                                   f"ratio, {after[key]:.3f} % with the method local (less than 0.15 required)"))
                continue
            bound = bounds.get((name, key), 1.0)
            results.append((after[key] <= bound * before[key] + 1e-3,
                            f"{name}, {key}: {what} {before[key]:.3f} % of the peak with the method ratio, {after[key]:.3f} % with the "
                            f"method local (at most {bound:g} times required)"))
    truth, _, _, _, _, _ = synthetic_scene("dashes")
    rng = np.random.default_rng(11)
    clean = np.clip(np.rint(truth + rng.standard_normal(truth.shape) * np.sqrt(0.4 * truth + 1.0)), 0, 255)
    new, rec = local_filter(clean, clean < 254.5, None, None, 15.0, hint=SCENE_HINTS["dashes"])
    change = np.sqrt(np.mean((new - clean) ** 2))
    results.append((change < 0.3, f"local: without fringes {len(rec['peaks']) + len(rec['second'])} bands are used and the image "
                                  f"changes by {change:.2f} counts rms (noise {np.sqrt(np.mean(0.4 * truth + 1)):.1f})"))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0], epilog=__doc__.split("\n", 2)[2],
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    add = parser.add_argument
    add("input", nargs="?", help="image to filter: grayscale (8 or 16 bits), RGB or pseudocolor (PNG, TIFF or JPEG)")
    add("-o", "--output", help="filtered image (default: INPUT_filtered.png beside the input)")
    add("--colormap", metavar="NAME", help="the image is pseudocolor in this colormap: a matplotlib name, or a text file "
        "with one 'R G B' row (0-255 or 0-1) per entry, from the lowest value to the highest")
    add("--rgb-mode", choices=("luminance", "channels"), default="luminance", help="for RGB without --colormap: filter "
        "the luminance and add its change to every channel (default), or filter each channel")
    add("--method", choices=("local", "ratio", "notch"), help="local: divide the image by its fringe modulation, estimated "
        "locally at the points of its fringe lattice and at the other significant peaks of the spectrum of the ratio, with "
        "the scene protected (the default), ratio: notch the image divided by its envelope at the points of its fringe "
        "lattice, notch: notch the image itself at detected or given peaks (the default method is the one recorded in a "
        "--peaks-file)")
    add("--lattice", metavar="AX,AY[,BX,BY]", type=lambda s: tuple(map(float, s.split(","))), help="generators of the "
        "fringe lattice in cycles/pixel, refined on the image (methods local and ratio, by default found from the spectrum "
        "of the ratio)")
    add("--no-lattice", action="store_true", help="method local: do not test the points of a fringe lattice, only the free "
        "peaks (for fringes whose wave vectors do not form a lattice of two generators)")
    add("--envelope", type=float, default=DEFAULTS["envelope"], metavar="SIGMA", help="standard deviation in pixels of the "
        "Gaussian that gives the envelope, larger than the fringe periods (methods local and ratio, default %(default)s)")
    add("--order", type=int, default=DEFAULTS["order"], help="largest |n| and |m| of the lattice points n a + m b that are "
        "tested (methods local and ratio, default %(default)s)")
    add("--significance", type=float, default=DEFAULTS["significance"], help="a lattice point, or a peak of the second "
        "pass, is removed when its peak stands this many times above the local level of the spectrum (methods local and "
        "ratio, default %(default)s)")
    add("--free-significance", type=float, default=DEFAULTS["free_significance"], help="method local: a peak that is not a "
        "lattice point is removed when it stands this many times above the local level (default %(default)s, 0 for none)")
    add("--region", metavar="X,Y,R", type=lambda s: tuple(map(float, s.split(","))), help="method local: the fringes are "
        "sought and removed only within the disk of center (X, Y) and radius R pixels, the part of the image lit by the "
        "coherent light, with an edge 10 pixels wide (default: everywhere)")
    add("--protect", type=float, default=DEFAULTS["protect"], help="method local: the weight of the reference bands in the "
        "gain that protects the scene, 0 to remove every band whole (default %(default)s)")
    add("--refine", type=int, default=DEFAULTS["refine"], help="method local: the passes that estimate the fringes again "
        "against the envelope of the scene of the previous result (default %(default)s)")
    add("--no-second-pass", action="store_true", help="method local: skip the second pass at the residual peaks")
    add("--floor", type=float, default=DEFAULTS["floor"], help="the ratio is used where the envelope exceeds this fraction "
        "of its maximum (methods local and ratio, the method ratio notching the image itself elsewhere, default %(default)s)")
    add("--peak", action="append", default=[], metavar="FX,FY", type=lambda s: tuple(map(float, s.split(","))),
        help="a fringe peak in cycles/pixel (repeatable); its conjugate is added automatically")
    add("--peaks-file", metavar="JSON", help="peaks (and width) written earlier by --save-peaks or --pick")
    add("--detect", action="store_true", help="detect peaks also when peaks are given (otherwise only when none is)")
    add("--width", type=float, help=f"notch or band width w, the standard deviation of each Gaussian notch or band, in "
        f"cycles/pixel (default: the value in --peaks-file, else {DEFAULTS['ratio_width']} for the methods local and ratio and "
        f"{DEFAULTS['width']} for notch, the method local narrowing the band at k to |k|/6 where that is smaller)")
    add("--threshold", type=float, help="detection threshold in decades of |F| above the smoothed background (default "
        f"{DEFAULTS['lattice_threshold']} on the spectrum of the ratio, {DEFAULTS['threshold']} on the spectrum of the image; "
        "lower it for weak fringes)")
    add("--protect-radius", type=float, default=DEFAULTS["protect_radius"], help="no peak is detected below this "
        "spatial frequency, in cycles/pixel, which protects the scene (default %(default)s)")
    add("--protect-axes", type=float, default=DEFAULTS["protect_axes"], metavar="HALF_WIDTH", help="no peak is "
        "detected within this distance of the fx and fy axes, where the row and column patterns of a sensor and the "
        "straight edges of a scene lie, in cycles/pixel (default %(default)s: off)")
    add("--max-peaks", type=int, default=DEFAULTS["max_peaks"], help="largest number of detected peak pairs, "
        "strongest first (default %(default)s)")
    add("--mask", type=float, default=0.0, metavar="LEVEL", help="keep the removed component only where the smoothed "
        "image exceeds LEVEL times its maximum, which spares dark regions and the sharp edges outside a beam from the "
        "ringing of notches near the axes (default %(default)s: everywhere)")
    add("--pad", type=int, help="width of the mirror padding in pixels (default: one eighth of the longer side)")
    add("--save-peaks", metavar="JSON", help="write the peaks and width used, to repeat the filtering exactly")
    add("--diagnostic", metavar="PNG", help="write a figure of the original, the spectrum with the notches, the "
        "filtered image and the removed component")
    add("--pick", action="store_true", help="choose the peaks with the mouse, starting from the given or detected ones, "
        "with a preview; the choice is written to --save-peaks (default: OUTPUT.peaks.json)")
    add("--self-test", action="store_true", help="run the built-in test on synthetic images and exit")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if not args.input:
        parser.error("an input image is required")
    output = Path(args.output or Path(args.input).with_name(Path(args.input).stem + "_filtered.png"))
    if output.resolve() == Path(args.input).resolve():
        parser.error("the output would overwrite the input")
    data, full = load_image(args.input)
    table = colormap_table(args.colormap) if args.colormap else None
    data = np.dstack([data] * 3) if table is not None and data.ndim == 2 else data
    scalar, error = invert_colormap(data / full, table) if table is not None else (scalar_view(data, full), 0.0)
    if error > 0.02:
        warnings.warn(f"the image is far from the colormap {args.colormap} (median color distance {error:.3f})")
    if table is None and data.ndim == 3:
        warnings.warn(f"RGB image without --colormap: filtering the {args.rgb_mode}; for pseudocolor give --colormap")
    top = 1.0 - 0.5 / len(table) if table is not None else full - 0.5
    valid = scalar < top
    peaks, width, second = [canonical(p) for p in args.peak], args.width, None
    if args.peaks_file:
        loaded, saved_width, saved_method, saved = read_peaks(args.peaks_file)
        peaks, width = peaks + loaded, width or saved_width
        args.method = args.method or saved_method
        if saved_method == "local" and "second_pass" in saved:
            second = [canonical(p) for p in saved["second_pass"]]
        if args.region is None and saved.get("region_disk_px"):
            args.region = tuple(saved["region_disk_px"])
    args.method = args.method or DEFAULTS["method"]
    ratio, local = args.method == "ratio", args.method == "local"
    width = width or (DEFAULTS["ratio_width"] if (ratio or local) else DEFAULTS["width"])
    region = region_disk(scalar.shape, *args.region) if (local and args.region) else None
    hint = (args.lattice[:2], args.lattice[2:4] if len(args.lattice) >= 4 else None) if args.lattice else None
    if args.detect or not peaks:
        if local:
            found, record = find_fringes(scalar, valid, args.envelope, hint, args.order, args.significance, args.free_significance,
                                         region, width=width, lattice=not args.no_lattice)
            if record["a"] is not None:
                gen = [g for g in (record["a"], record["b"]) if g is not None]
                print("fringe lattice: " + ", ".join(f"({u:+.5f}, {v:+.5f}) cycles/pixel, period {1 / np.hypot(u, v):.2f} pixels"
                                                      for u, v in gen))
            heights = record["heights"]
            unit = "times the local level of the spectrum"
        elif ratio:
            threshold = DEFAULTS["lattice_threshold"] if args.threshold is None else args.threshold
            found, record = find_lattice(scalar, valid, args.envelope, hint, args.order, args.significance, threshold)
            if record["a"] is not None:
                gen = [g for g in (record["a"], record["b"]) if g is not None]
                print("fringe lattice: " + ", ".join(f"({u:+.5f}, {v:+.5f}) cycles/pixel, period {1 / np.hypot(u, v):.2f} pixels"
                                                      for u, v in gen))
            heights = record["heights"]
            unit = "times the local level of the spectrum"
        else:
            threshold = DEFAULTS["threshold"] if args.threshold is None else args.threshold
            found, heights = detect_peaks(scalar, width, threshold, args.protect_radius, args.protect_axes, args.max_peaks)
            unit = "decades above the background"
        peaks += [f for f in found if all(pair_distance(f, q) > 2 * width for q in peaks)]
        for (u, v), h in zip(found, heights):
            print(f"removed ({u:+.5f}, {v:+.5f}) cycles/pixel: period {1 / max(np.hypot(u, v), 1e-12):.2f} pixels, {h:.2f} {unit}")
    if args.pick:
        import matplotlib.pyplot as plt
        render = (lambda s: apply_colormap(np.clip(s, 0, 1), table)) if table is not None else (lambda s: s)
        spectrum = ratio_log_spectrum(scalar, valid, args.envelope) if (ratio or local) else None
        apply = (lambda img, pk: ratio_notch(img, valid, pk, width, args.envelope, args.floor, args.pad)) if ratio else None
        if local:
            apply = (lambda img, pk: local_filter(img, valid, pk, [], args.envelope, width=width, floor=args.floor, protect=args.protect,
                                                  region=region, refine=0)[0])
        picker = PeakPicker(scalar, peaks, width, args.protect_radius, args.pad, args.mask, render, spectrum, apply)
        plt.show()
        peaks, args.save_peaks = picker.peaks, args.save_peaks or str(output.with_suffix(".peaks.json"))
    options, index = None, None
    if local:
        # the scalar image is filtered once, its second pass found on it, and the result rendered in the format of the input
        filtered, rec = local_filter(scalar, valid, peaks, [] if args.no_second_pass else second, args.envelope, width=width,
                                     floor=args.floor, protect=args.protect, region=region, refine=args.refine, significance=args.significance)
        second = rec["second"]
        options = dict(second=second, protect=args.protect, region=region, refine=args.refine, region_disk=args.region,
                       bands=rec["bands"], bands_second=rec["bands_second"])
        for u, v in second:
            print(f"second pass ({u:+.5f}, {v:+.5f}) cycles/pixel: period {1 / max(np.hypot(u, v), 1e-12):.2f} pixels")
        if table is not None:
            filtered = np.clip(filtered, 0.0, 1.0)
            out, index = apply_colormap(filtered, table) * full, np.rint(filtered * (len(table) - 1)).astype(int)
        elif data.ndim == 2:
            out = np.clip(filtered, 0, full)
        elif args.rgb_mode == "luminance":
            out = np.clip(data * np.where(scalar > 0, filtered / np.maximum(scalar, 1e-12), 1.0)[..., None], 0, full)
        else:
            out = filter_image(data, full, peaks, width, args.pad, args.mask, table, args.rgb_mode, args.method, args.envelope, args.floor,
                               options)
    else:
        out = filter_image(data, full, peaks, width, args.pad, args.mask, table, args.rgb_mode, args.method, args.envelope, args.floor,
                           index=table is not None)
        out, index = out if table is not None else (out, None)
    save_image(output, out, full, table, index)
    kind = "bands" if local else "notch pairs"
    print(f"{len(peaks) + len(second or [])} {kind} of width {width:g} cycles/pixel, method {args.method}, filtered image written to {output}")
    if args.save_peaks:
        write_peaks(args.save_peaks, peaks, width, args.method, args.envelope, options)
    if args.diagnostic:
        diagnostic(args.diagnostic, data, out, full, table, peaks, width, args.protect_radius, args.method, args.envelope)
    return 0


if __name__ == "__main__":
    sys.exit(main())
