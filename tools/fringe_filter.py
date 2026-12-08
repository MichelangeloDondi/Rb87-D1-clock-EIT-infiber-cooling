#!/usr/bin/env python3
"""Remove periodic interference fringes from an image with a two-dimensional Fourier notch filter.

A partially reflecting surface in the imaging path (a window, a filter, the cover glass of a camera) superimposes a nearly
sinusoidal fringe pattern on the image. Its spectrum consists of narrow peaks at the fringe frequency, at its harmonics and
at the beat frequencies of several patterns, whereas the scene occupies mostly low frequencies. Fringe peaks are the
local maxima of log10 |F|, computed on the image tapered over its outer eighth, that exceed a smoothed background by a
threshold, in decades, outside a protected disk of low frequencies and, optionally, outside bands along the frequency
axes; they may instead be given on the command line, read from a JSON file, or picked with the mouse. Each peak f_p and
its conjugate -f_p receive the notch 1 - exp(-|f - f_p|^2 / (2 w^2)), applied to the image padded by mirror reflection
with the padding tapered to the image mean, so that the borders add no spurious lines to the spectrum and are filtered
like the interior. The zero frequency is untouched, and the mean of the image is preserved exactly.

Frequencies are in cycles per pixel, fx along the columns and fy along the rows (downward): fringes of period P pixels
lie at |f| = 1/P, and the Nyquist limit is 0.5. A notch also removes the scene's content within about 2 w of its peak, so
w should be the smallest width that removes the fringes; fringes confined to a region of D pixels are spread over about
1/D around their peak. Within about 1/(2 pi w) pixels of the borders the fringes are removed only in part.

A pseudocolor image is converted back to the scalar quantity it displays by inverting its colormap (--colormap), filtered
and rendered again with the same colormap. Any other RGB image is filtered on its luminance or on each channel, which
suits natural colors but not pseudocolor; an RGB image with three equal channels is treated as grayscale.

Examples
  python tools/fringe_filter.py mode.png -o mode_filtered.png --diagnostic mode_diagnostic.png --save-peaks peaks.json
  python tools/fringe_filter.py other.png --peaks-file peaks.json
  python tools/fringe_filter.py mode.png --pick --save-peaks peaks.json
  python tools/fringe_filter.py beam.png --colormap inferno --threshold 0.6 --mask 0.05
  python tools/fringe_filter.py --self-test
"""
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
DEFAULTS = dict(width=0.008, threshold=1.0, protect_radius=0.02, protect_axes=0.0, max_peaks=10)
SMOOTH_BINS = 8                              # standard deviation, in frequency bins, of the smoothed spectral background


def load_image(path):
    """The image as float64, (H, W) for grayscale or (H, W, 3) for color, and its full-scale value (255 or 65535)."""
    image = Image.open(path)
    if image.mode.startswith("I"):
        return np.asarray(image, dtype=np.float64), 65535.0
    rgb = np.asarray(image.convert("RGB"), dtype=np.float64)
    gray = np.array_equal(rgb[..., 0], rgb[..., 1]) and np.array_equal(rgb[..., 1], rgb[..., 2])
    return (rgb[..., 0].copy() if gray else rgb), 255.0


def save_image(path, data, full):
    """Write a grayscale or RGB array with 8 or 16 bits per sample and no metadata."""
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
    of its outer eighth is tapered to zero over that eighth rather than mirrored, so that mirrored fringes and the edges of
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
    """The scalar image with Gaussian notches at +-each peak; the mean is preserved.

    With mask > 0 the removed component is kept only where the image, smoothed over 1/(2 pi w) pixels, exceeds `mask`
    times its maximum, with an edge of the same smoothness.
    """
    if not peaks:
        return image.copy()
    padded, mean, shape, pad = prepare(image, pad)
    fy, fx = np.fft.fftfreq(shape[0])[:, None], np.fft.rfftfreq(shape[1])[None, :]
    response = np.ones((shape[0], shape[1] // 2 + 1))
    for u, v in peaks:
        for s in (1, -1):
            dx, dy = (fx - s * u + 0.5) % 1.0 - 0.5, (fy - s * v + 0.5) % 1.0 - 0.5
            response *= 1.0 - np.exp(-(dx ** 2 + dy ** 2) / (2.0 * width ** 2))
    response[0, 0] = 1.0
    out = fft.irfft2(fft.rfft2(padded, s=shape, workers=1) * response, s=shape, workers=1)
    removed = image - out[pad:pad + image.shape[0], pad:pad + image.shape[1]] - mean
    if mask > 0:
        scale = 1.0 / (2.0 * np.pi * width)
        smooth = ndimage.gaussian_filter(image, scale)
        removed *= ndimage.gaussian_filter((smooth > mask * smooth.max()).astype(np.float64), scale)
    return image - (removed - removed.mean())


def scalar_view(data, full, table=None):
    """The scalar image that is analyzed: the inverted colormap, the luminance of RGB, or the grayscale image itself."""
    if table is not None:
        return invert_colormap(data / full, table)[0]
    return data @ LUMA if data.ndim == 3 else data


def filter_image(data, full, peaks, width=DEFAULTS["width"], pad=None, mask=0.0, table=None, rgb_mode="luminance"):
    """Filter a grayscale, RGB or pseudocolor image and return it with the input's shape and full scale."""
    run = lambda plane: notch_filter(plane, peaks, width, pad, mask)
    if table is not None:
        return apply_colormap(np.clip(run(invert_colormap(data / full, table)[0]), 0.0, 1.0), table) * full
    if data.ndim == 2:
        return np.clip(run(data), 0, full)
    if rgb_mode == "channels":
        return np.clip(np.dstack([run(data[..., c]) for c in range(3)]), 0, full)
    luminance = data @ LUMA
    return np.clip(data + (run(luminance) - luminance)[..., None], 0, full)


def write_peaks(path, peaks, width):
    record = {"units": "cycles per pixel; fx along the columns, fy along the rows", "width": width,
              "peaks": [[round(u, 6), round(v, 6)] for u, v in peaks]}
    Path(path).write_text(json.dumps(record, indent=2) + "\n")


def read_peaks(path):
    record = json.loads(Path(path).read_text())
    return [canonical(p) for p in record["peaks"]], record.get("width")


def show_spectrum(ax, spectrum, peaks, width, protect_radius):
    """Draw log10 |F| on the full plane, with the notches (circles of radius 2 w) and the protected disk (dashed)."""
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
    for u, v in peaks:
        for s in (1, -1):
            ax.add_patch(Circle((s * u, s * v), 2 * width, fill=False, lw=0.8, color="#D55E00"))
    ax.set(xlim=(-reach, reach), ylim=(reach, -reach), xlabel="$f_x$ (cycles/pixel)", ylabel="$f_y$ (cycles/pixel)")


def diagnostic(path, data, out, full, table, peaks, width, protect_radius):
    """Four panels: the original, its spectrum with the notches, the filtered image and the removed component."""
    from matplotlib.figure import Figure
    before, after = scalar_view(data, full, table), scalar_view(out, full, table)
    fig = Figure(figsize=(11, 9), layout="constrained")
    ax = fig.subplots(2, 2)
    for a, img, title in ((ax[0, 0], data, "(a) original"), (ax[1, 0], out, "(c) filtered")):
        a.imshow(img / full, cmap="gray", vmin=0, vmax=1)
        a.set(title=title, xlabel="x (pixels)", ylabel="y (pixels)")
    show_spectrum(ax[0, 1], log_spectrum(before), peaks, width, protect_radius)
    ax[0, 1].set_title(f"(b) log$_{{10}}$ |F| with {len(peaks)} notch pairs, w = {width:g}")
    limit = max(np.percentile(np.abs(before - after), 99.9), 1e-12)
    shown = ax[1, 1].imshow(before - after, cmap="RdBu_r", vmin=-limit, vmax=limit)
    ax[1, 1].set(title="(d) removed component", xlabel="x (pixels)", ylabel="y (pixels)")
    fig.colorbar(shown, ax=ax[1, 1], shrink=0.8)
    fig.savefig(path, dpi=120)


class PeakPicker:
    """Choice of peaks with the mouse: a left click on the spectrum adds the brightest bin within 2 w of the click, a right
    click removes the nearest peak, and the filtered preview is redrawn; closing the window ends the choice."""

    def __init__(self, image, peaks, width, protect_radius, pad, mask, render):
        import matplotlib.pyplot as plt
        self.image, self.peaks, self.width, self.protect_radius = image, list(peaks), width, protect_radius
        self.pad, self.mask, self.render, self.spectrum = pad, mask, render, log_spectrum(image)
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
        self.preview.set_data(self.render(notch_filter(self.image, self.peaks, self.width, self.pad, self.mask)))
        self.preview.autoscale()
        self.fig.canvas.draw_idle()


def self_test():
    """A Gaussian spot under tilted multiplicative fringes, the same spot without fringes, and two colormap inversions."""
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
    for ok, text in results:
        print(("PASS " if ok else "FAIL ") + text)
    return 0 if all(ok for ok, _ in results) else 1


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
    add("--peak", action="append", default=[], metavar="FX,FY", type=lambda s: tuple(map(float, s.split(","))),
        help="a fringe peak in cycles/pixel (repeatable); its conjugate is added automatically")
    add("--peaks-file", metavar="JSON", help="peaks (and width) written earlier by --save-peaks or --pick")
    add("--detect", action="store_true", help="detect peaks also when peaks are given (otherwise only when none is)")
    add("--width", type=float, help=f"notch width w, the standard deviation of each Gaussian notch, in cycles/pixel "
        f"(default: the value in --peaks-file, else {DEFAULTS['width']})")
    add("--threshold", type=float, default=DEFAULTS["threshold"], help="detection threshold in decades of |F| above "
        "the smoothed background (default %(default)s; lower it for weak fringes)")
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
    peaks, width = [canonical(p) for p in args.peak], args.width
    if args.peaks_file:
        loaded, saved_width = read_peaks(args.peaks_file)
        peaks, width = peaks + loaded, width or saved_width
    width = width or DEFAULTS["width"]
    if args.detect or not peaks:
        found, heights = detect_peaks(scalar, width, args.threshold, args.protect_radius, args.protect_axes, args.max_peaks)
        peaks += [f for f in found if all(pair_distance(f, q) > 2 * width for q in peaks)]
        for (u, v), h in zip(found, heights):
            print(f"detected ({u:+.5f}, {v:+.5f}) cycles/pixel: period {1 / np.hypot(u, v):.2f} pixels, "
                  f"{h:.2f} decades above the background")
    if args.pick:
        import matplotlib.pyplot as plt
        render = (lambda s: apply_colormap(np.clip(s, 0, 1), table)) if table is not None else (lambda s: s)
        picker = PeakPicker(scalar, peaks, width, args.protect_radius, args.pad, args.mask, render)
        plt.show()
        peaks, args.save_peaks = picker.peaks, args.save_peaks or str(output.with_suffix(".peaks.json"))
    out = filter_image(data, full, peaks, width, args.pad, args.mask, table, args.rgb_mode)
    save_image(output, out, full)
    print(f"{len(peaks)} notch pairs of width {width:g} cycles/pixel; filtered image written to {output}")
    if args.save_peaks:
        write_peaks(args.save_peaks, peaks, width)
    if args.diagnostic:
        diagnostic(args.diagnostic, data, out, full, table, peaks, width, args.protect_radius)
    return 0


if __name__ == "__main__":
    sys.exit(main())
