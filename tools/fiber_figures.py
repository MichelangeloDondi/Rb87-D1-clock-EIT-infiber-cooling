#!/usr/bin/env python3
"""Figures of the hollow-core fiber: its face, and the profiles of the 1064 nm light it guides.

    python tools/fiber_figures.py face               images/apparatus/fiber_face.pdf and .png
    python tools/fiber_figures.py prepare NAME --work DIR [--data DIR]
                                                     images/apparatus/profiles/data/NAME.png and NAME.json
    python tools/fiber_figures.py profile NAME [--data DIR] [--out DIR]
                                                     images/apparatus/profiles/NAME.pdf and .png, NAME_3d.pdf and .png,
                                                     and NAME_widths.json
    python tools/fiber_figures.py --self-test

Every scale of a photograph, in pixels per micrometer, and every center comes from images/apparatus/calibration.json, which states how
each was measured.

The face. Panel (a) is the 1064 nm light guided in the core, with the kagome region lit around it, in the false colors of the camera and
freed of its interference fringes, (b) a microscope image of the whole facet and (c) a closer image of the core under oblique
illumination. The scale of (b) comes from the cladding, whose radius is 158 um: a circle fitted to its edge gives its radius in pixels.
The scale of (a) is that of the photograph of which it is a crop, and the scale of (c) comes from the circle inscribed in the core, 49 um
in diameter. Each panel has its own scale bar, and (c) is as tall as (a) and (b) together.

The guided light. prepare reads the analysis of one photograph from DIR: NAME.npz (the arrays original, defringed and valid, in camera
counts, the image freed of its interference fringes by the method ratio of tools/fringe_filter.py, and false at saturated or painted
pixels), NAME_mode.json (the scale, the vertex direction of the hexagonal core, the background and the center of the light), NAME.json
(the record of the fringe filter) and calib.json (the calibration of the scale). It writes a crop of +-40 um around the center of the
light as a 16-bit PNG, the counts times 100 clipped at 0, with 65535 at the pixels left out, and a JSON record.

profile reads only these two files. Two models are fitted by least squares to the image, background subtracted, averaged over blocks of
about BIN_UM, on the blocks within FIT_RADIUS_UM of the center that hold no pixel left out:
  - a two-dimensional elliptical Gaussian: amplitude, center, two 1/e^2 radii and the direction of the first,
  - a logistic hexagon, a flat top on a regular hexagon whose edge falls as a logistic function of the hexagonal distance d from the
    center, the largest projection on the three directions of the midpoints of the sides: I = H / (1 + exp((d - r0) / s)). Every line of
    constant intensity is a regular hexagon, of inscribed radius r0 at half of H, r0 - s ln 9 at 90 percent and r0 + s ln 9 at 10 percent.
    Free are the center, H, r0, the edge width s and the direction theta of one vertex. The fit starts from the vertex direction of the
    core, and from 20 degrees on either side of it, and keeps the best of the three.
The figure shows the photograph with the hexagons at 90 and 10 percent of H and with six cuts through the center of the logistic hexagon,
V1 to V3 through opposite vertices of its hexagons and S1 to S3 through the midpoints of opposite sides, the residual of each model in
percent of the peak, and the data, the sections of both models and both residuals along the six cuts. The half-width h of a cut is half
the distance between its outermost crossings of 1/e^2 of its own maximum. For a hexagon the ratio hV/hS of the mean half-widths along the
two kinds of cut is 2/sqrt(3) = 1.155, and for a circle it is 1. A second figure, NAME_3d, shows the photograph as a surface over the
plane of the image, its intensity averaged over blocks of SURFACE_BIN_UM, with both models drawn over it as cages of their lines of
constant intensity and of twelve meridians.

Angles are measured in the photograph, from its x axis (the columns, to the right) toward its y axis (the rows, downward). The
figures show the photographs as taken, with y pointing up on their axes.
"""
import argparse
import io
import json
import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                                       # noqa: E402
from PIL import Image                                                                    # noqa: E402
from scipy import ndimage, optimize, special                                             # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core import style                                                                   # noqa: E402

APPARATUS = ROOT / "images" / "apparatus"
PROFILES = APPARATUS / "profiles"
DATA = PROFILES / "data"
CALIBRATION = APPARATUS / "calibration.json"


def calibration():
    """the scales and centers of the photographs of the fiber, as measured and stated in CALIBRATION"""
    return json.loads(CALIBRATION.read_text())


# the face ---------------------------------------------------------------------------------------------------------------------------------
MODE_FILE = "guided_mode_in_core.png"            # (a), the guided light with the kagome region lit, de-fringed, in false colors
WIDE_FILE = "fiber_facet_wide.jpg"               # (b), the whole facet
CORE_FILE = "fiber_facet_core.jpg"               # (c), the core under oblique illumination
CROSS_FILE = "fiber_cross_section.jpg"           # the manufacturer's cross section, whose stated cladding radius the self-test checks
WIDE_HALF_UM = 174.0             # half the field of (b), centered on the cladding: the largest square inside the image
CORE_HALF_UM = 90.0              # half the field of (c), centered on the core

# the guided light -------------------------------------------------------------------------------------------------------------------------
CROP_HALF_UM = 40.0              # half the side of the stored crop, limited by the frame
COUNT_SCALE = 100.0              # the stored image is the counts times COUNT_SCALE
LEFT_OUT = 65535                 # the stored value of a pixel left out of every estimate: saturated, or painted by the camera software
FIT_RADIUS_UM = 32.0             # the models are fitted, and their residuals measured, within this distance of the stored center
VIEW_HALF_UM = 36.0              # half the range of the axes of the images and of the cuts
BIN_UM = 0.3                     # the fits use the image averaged over square blocks of about this side, a whole number of pixels
PEAK_SMOOTH_UM = 0.5             # the peak is the maximum of the image smoothed by a Gaussian of this width
BAND_UM = 0.5                    # each cut is the mean of parallel lines one pixel apart across this width
THETA_STARTS_DEG = (-20.0, 0.0, 20.0)   # the starts of the orientation of the logistic hexagon, from the vertex direction of the core
SURFACE_BIN_UM = 0.8             # the surface of the three-dimensional figure is the image averaged over square blocks of about this side
SURFACE_HALF_UM = 32.0           # and spans this distance on either side of the center of the logistic hexagon
CAGE_LEVELS = (0.9, 0.5, 0.1)    # the lines of constant intensity drawn for each model, in fractions of its height
CAGE_FLOOR = 0.02                # the meridians of each model reach down to this fraction of its height
SQRT3 = np.sqrt(3.0)
# the cameras: their description, and the settings with which their photographs were freed of their fringes (tools/fringe_filter.py,
# find_lattice and ratio_notch): the envelope, the significance of a lattice point, the notch width, the floor of the envelope and the
# lattice hint, in cycles per pixel
CAMERAS = {
    "thorlabs": dict(description="Thorlabs CCD camera, 1280 x 1024 pixels, 8 bits (model not recorded)",
                     fringe=dict(method="ratio", envelope_px=15.0, significance=5.0, notch_width_cycles_per_px=0.006, floor=0.02,
                                 lattice_hint_cycles_per_px=[[0.0340, -0.0020], [0.0115, 0.0970]])),
    "flir": dict(description="FLIR camera, 720 x 540 pixels, 8 bits (model not recorded)",
                 fringe=dict(method="ratio", envelope_px=20.0, significance=5.0, notch_width_cycles_per_px=0.006, floor=0.02,
                             lattice_hint_cycles_per_px=[[0.0190, 0.0180], [0.0180, -0.0180]])),
}
GAUSSIAN_COLOR, HEXAGON_COLOR = style.OKABE_ITO["orange"], style.OKABE_ITO["blue"]
GAUSSIAN_STYLE, HEXAGON_STYLE = style.DASHED, (0, (5.0, 1.6, 1.0, 1.6))
LEFT_OUT_COLOR = style.OKABE_ITO["yellow"]
SURFACE_GRAYS = ("#F5F5F5", "#7A7A7A")   # the surface of the photograph in the three-dimensional figure: a neutral gray, from light at
                                         # zero intensity to darker at the peak, shaded by a light
BOX_ASPECT = (1.0, 1.0, 0.62)    # the box of the three-dimensional figure, x, y and intensity
VIEW_DEG = (32.0, -62.0)         # and the elevation and the azimuth from which it is seen


# geometry ---------------------------------------------------------------------------------------------------------------------------------
def hexagon_distance(dx, dy, vertex_deg):
    """the largest projection of (dx, dy) on the three directions of the midpoints of the sides of a regular hexagon whose vertices point
    along vertex_deg (and every 60 degrees from it): a point lies on the regular hexagon of inscribed radius r when this equals r, and
    the inscribed radius of a regular hexagon of side a is a sqrt(3)/2"""
    t = np.radians(vertex_deg + 30.0 + 60.0 * np.arange(3))
    return np.max([np.abs(dx * np.cos(a) + dy * np.sin(a)) for a in t], axis=0)


def hexagon_mask(shape, center, r, vertex_deg):
    """the pixels whose centers lie inside the regular hexagon of inscribed radius r (pixels) centered at center (column, row)"""
    y, x = np.indices(shape, dtype=float)
    return hexagon_distance(x - center[0], y - center[1], vertex_deg) < r


def hexagon_vertices(side, theta_deg):
    """the seven vertices (the first repeated) of the regular hexagon of the given side centered at the origin, one vertex along
    theta_deg, in the photograph's axes (x to the right, y downward)"""
    t = np.radians(theta_deg + 60.0 * np.arange(7))
    return side * np.cos(t), side * np.sin(t)


def logistic_hexagon_image(x, y, height, x0, y0, r0, s, theta_deg):
    """the logistic hexagon at the points (x, y): height / (1 + exp((d - r0) / s)), d the hexagonal distance from (x0, y0) of a regular
    hexagon with a vertex along theta_deg"""
    d = hexagon_distance(x - x0, y - y0, theta_deg)
    return height * special.expit((r0 - d) / max(s, 1e-9))


def level_radius(r0, s, level):
    """the inscribed radius of the hexagon on which the logistic hexagon (r0, s) is at the given fraction of its height, nan where it never
    reaches it"""
    d = r0 - s * np.log(level / (1.0 - level))
    return float(d) if d > 0.0 else np.nan


def gaussian_image(x, y, amplitude, x0, y0, w1, w2, phi):
    """the elliptical Gaussian of 1/e^2 radii w1 along phi and w2 across it, at the points (x, y)"""
    u = (x - x0) * np.cos(phi) + (y - y0) * np.sin(phi)
    v = -(x - x0) * np.sin(phi) + (y - y0) * np.cos(phi)
    return amplitude * np.exp(-2.0 * (u / w1) ** 2 - 2.0 * (v / w2) ** 2)


def cut(image, valid, center, theta_deg, half_length, band=0, step=0.5):
    """the profile of image along the line through center (column, row) in the direction theta_deg, from -half_length to +half_length
    pixels in steps of step, each point the mean of 2 band + 1 parallel lines one pixel apart. Returns the positions, the values (nan
    outside the image) and whether every pixel behind a value is valid"""
    s = np.arange(-half_length, half_length + 0.5 * step, step)
    t = np.radians(theta_deg)
    o = np.arange(-band, band + 1, dtype=float)[:, None]
    x = center[0] + s[None] * np.cos(t) - o * np.sin(t)
    y = center[1] + s[None] * np.sin(t) + o * np.cos(t)
    inside = np.all((x >= 0) & (x <= image.shape[1] - 1) & (y >= 0) & (y <= image.shape[0] - 1), axis=0)
    values = ndimage.map_coordinates(image, [y, x], order=1, mode="nearest").mean(axis=0)
    good = np.all(ndimage.map_coordinates(valid.astype(float), [y, x], order=0, mode="constant", cval=0.0) > 0.5, axis=0)
    return s, np.where(inside, values, np.nan), good & inside


def half_width(s, v, level=np.exp(-2.0)):
    """half the distance between the outermost crossings of level times the maximum of the profile v (its background subtracted), the
    maximum taken after a five-point running mean, with nan values left out"""
    ok = np.isfinite(v)
    if ok.sum() < 5:
        return np.nan
    peak = np.max(ndimage.uniform_filter1d(np.where(ok, v, 0.0), 5))
    above = np.flatnonzero(ok & (v > level * peak))
    if len(above) < 2:
        return np.nan
    i, j = above[0], above[-1]

    def cross(a, b):
        return s[a] + (level * peak - v[a]) * (s[b] - s[a]) / (v[b] - v[a])
    left = cross(i - 1, i) if i > 0 and ok[i - 1] else s[i]
    right = cross(j, j + 1) if j < len(s) - 1 and ok[j + 1] else s[j]
    return 0.5 * (right - left)


def radial_profile(image, center):
    """the mean of image over rings one pixel wide around center, out to the nearest border: (radii, means)"""
    y, x = np.indices(image.shape)
    r = np.hypot(x - center[0], y - center[1])
    r_max = min(center[0], center[1], image.shape[1] - 1 - center[0], image.shape[0] - 1 - center[1])
    edges = np.arange(0.0, r_max, 1.0)
    k = np.digitize(r.ravel(), edges)
    total = np.bincount(k, image.ravel(), len(edges) + 1)[1:len(edges)]
    count = np.bincount(k, None, len(edges) + 1)[1:len(edges)]
    return edges[:-1] + 0.5, total / count


def steepest_edge(image, center, r_min):
    """the radius beyond r_min at which the mean of image over rings around center changes fastest (smoothed over two pixels)"""
    r, m = radial_profile(image, center)
    slope = np.abs(np.gradient(ndimage.gaussian_filter1d(m, 2.0), r))
    slope[r < r_min] = 0.0
    return float(r[np.argmax(slope)])


# the stored image of the guided light -----------------------------------------------------------------------------------------------------
def encode(counts, valid):
    """the counts as stored: times COUNT_SCALE, clipped at 0, 16 bits, LEFT_OUT where not valid"""
    out = np.clip(np.rint(counts * COUNT_SCALE), 0, LEFT_OUT - 1).astype(np.uint16)
    out[~valid] = LEFT_OUT
    return out


def decode(stored):
    """(counts, valid) of a stored image"""
    stored = np.asarray(stored)
    valid = stored != LEFT_OUT
    return np.where(valid, stored / COUNT_SCALE, 0.0), valid


def prepare(name, work, data_dir=DATA):
    """write the crop of the de-fringed photograph NAME and its record into data_dir, from the analysis in the folder work"""
    work, data_dir = Path(work), Path(data_dir)
    arrays = np.load(work / ("%s.npz" % name))
    mode = json.loads((work / ("%s_mode.json" % name)).read_text())
    record = json.loads((work / ("%s.json" % name)).read_text())
    calib = json.loads((work / "calib.json").read_text())["photos"][name]
    camera = CAMERAS[calib.get("camera", "thorlabs")]
    counts, valid = arrays["defringed"].astype(float), arrays["valid"].astype(bool)
    scale = float(mode["scale"])
    cx, cy = mode["center"]
    half = CROP_HALF_UM * scale
    c0, c1 = max(0, int(round(cx - half))), min(counts.shape[1], int(round(cx + half)) + 1)
    r0, r1 = max(0, int(round(cy - half))), min(counts.shape[0], int(round(cy + half)) + 1)
    data_dir.mkdir(parents=True, exist_ok=True)
    Image.fromarray(encode(counts[r0:r1, c0:c1], valid[r0:r1, c0:c1])).save(data_dir / ("%s.png" % name), optimize=True,
                                                                           compress_level=9)
    fringe = {k: v for k, v in record.get("fringe", {}).items() if v is not None}
    filt = dict(camera["fringe"], program="tools/fringe_filter.py",
                frequency_convention="cycles per pixel, fx along the columns and fy along the rows")
    if "width" in fringe:
        filt["notch_width_cycles_per_px"] = fringe["width"]
    for key, out in (("a", "lattice_a_cycles_per_px"), ("b", "lattice_b_cycles_per_px"), ("ks", "removed_wave_vectors_cycles_per_px"),
                     ("snr", "removed_heights_over_local_spectrum"), ("orders", "orders"), ("refined_from", "refined_from")):
        if key in fringe:
            filt[out] = fringe[key]
    stored = "saved in the false colors of the camera software, its counts recovered by inverting their color table" \
        if "false colors" in record.get("kind", "") else "saved in gray, its counts read directly"
    info = {
        "photograph": "%s.png" % name,
        "camera": camera["description"],
        "photograph_format": stored,
        "light": "1064 nm, guided in the hollow core",
        "image": "%s.png: the de-fringed photograph in camera counts times %g, clipped at 0, 16 bits, with %d at a pixel left out of every "
                 "estimate (saturated, or painted by the camera software)" % (name, COUNT_SCALE, LEFT_OUT),
        "count_scale": COUNT_SCALE,
        "left_out_value": LEFT_OUT,
        "px_per_um": scale,
        "px_per_um_relative_uncertainty": calib.get("scale_rel_err"),
        "px_per_um_source": calib.get("scale_source"),
        "vertex_deg": float(mode["vertex_deg"]),
        "vertex_source": calib.get("vertex_source"),
        "angle_convention": "from the x axis of the photograph (columns, to the right) toward its y axis (rows, downward)",
        "crop_origin_px": [c0, r0],
        "crop_origin_meaning": "column and row, in the photograph, of the first pixel of the crop",
        "crop_size_px": [c1 - c0, r1 - r0],
        "center_px": [cx - c0, cy - r0],
        "center_meaning": "center of a two-dimensional Gaussian fitted to the light, in the crop (column, row)",
        "background_counts": float(mode["background"]),
        "background_source": mode.get("background_source"),
        "fringe_filter": filt,
    }
    (data_dir / ("%s.json" % name)).write_text(json.dumps(info, indent=1) + "\n")
    print("wrote %s and %s: %d x %d pixels, %.4f pixels per um" % (data_dir / ("%s.png" % name), data_dir / ("%s.json" % name),
                                                                   c1 - c0, r1 - r0, scale))


# the fits ---------------------------------------------------------------------------------------------------------------------------------
def binned(image, valid, b):
    """the image averaged over b x b blocks, a block valid when all its pixels are, and the coordinates of the block centers (pixels)"""
    h, w = image.shape[0] // b, image.shape[1] // b
    mean = image[:h * b, :w * b].reshape(h, b, w, b).mean(axis=(1, 3))
    ok = valid[:h * b, :w * b].reshape(h, b, w, b).all(axis=(1, 3))
    y, x = np.indices((h, w), dtype=float)
    return mean, ok, b * x + 0.5 * (b - 1), b * y + 0.5 * (b - 1)


def block(scale):
    """the side, in pixels, of the blocks over which the fits average the image: the whole number of pixels closest to BIN_UM"""
    return max(1, int(round(BIN_UM * scale)))


def fit_gaussian(xb, yb, z, peak, center, scale):
    """the Gaussian (amplitude, x0, y0, w1, w2, phi) fitted by least squares to the values z at the points (xb, yb), lengths in pixels,
    w1 >= w2 and phi in (-90, 90] degrees"""
    w0 = 20.0 * scale
    p0 = [peak, center[0], center[1], w0, 0.8 * w0, 0.3]
    g = optimize.least_squares(lambda p: gaussian_image(xb, yb, *p) - z, p0,
                               x_scale=[peak, 0.1 * w0, 0.1 * w0, 0.1 * w0, 0.1 * w0, 0.1], method="lm").x
    if g[3] < g[4]:
        g[3], g[4], g[5] = g[4], g[3], g[5] + 0.5 * np.pi
    g[5] = (g[5] + 0.5 * np.pi) % np.pi - 0.5 * np.pi
    g[3:5] = np.abs(g[3:5])
    return g


def fit_logistic_hexagon(xb, yb, z, peak, g, scale, vertex_deg, b):
    """the logistic hexagon (H, x0, y0, r0, s, theta_deg) fitted by least squares to the values z, the means of b x b pixel blocks
    centered at (xb, yb), lengths in pixels. The model is averaged over the four quarters of each block of more than one pixel. The fit
    starts from the center and the size of the Gaussian g and from the orientations vertex_deg + THETA_STARTS_DEG, and keeps the best.
    Theta is returned within 30 degrees of vertex_deg. Returns the parameters and, for each start, (start, theta, rms of the fit)"""
    q = 0.25 * b
    sub = [(dx, dy) for dx in (-q, q) for dy in (-q, q)] if b > 1 else [(0.0, 0.0)]

    def model(p):
        return np.mean([logistic_hexagon_image(xb + dx, yb + dy, *p) for dx, dy in sub], axis=0)
    w = np.sqrt(g[3] * g[4])
    runs = []
    for start in THETA_STARTS_DEG:
        t0 = vertex_deg + start
        p0 = [0.9 * g[0], g[1], g[2], 0.5 * w, 0.15 * w, t0]
        lo = [0.0, g[1] - 10 * scale, g[2] - 10 * scale, 0.0, 0.02 * scale, t0 - 40.0]
        hi = [5 * peak, g[1] + 10 * scale, g[2] + 10 * scale, 60 * scale, 30 * scale, t0 + 40.0]
        r = optimize.least_squares(lambda p: model(p) - z, p0, bounds=(lo, hi), x_scale=[peak, scale, scale, scale, scale, 1.0])
        p = r.x.copy()
        p[5] = vertex_deg + (p[5] - vertex_deg + 30.0) % 60.0 - 30.0
        runs.append((start, p, float(np.sqrt(np.mean(r.fun ** 2)))))
    best = min(runs, key=lambda run: run[2])[1]
    return best, [(s, float(p[5]), rms) for s, p, rms in runs]


def image_peak(data, valid, center, scale):
    """the maximum, within FIT_RADIUS_UM of center, of data smoothed by a Gaussian of PEAK_SMOOTH_UM over its valid pixels"""
    s = PEAK_SMOOTH_UM * scale
    num = ndimage.gaussian_filter(np.where(valid, data, 0.0), s)
    den = ndimage.gaussian_filter(valid.astype(float), s)
    y, x = np.indices(data.shape)
    inside = (np.hypot(x - center[0], y - center[1]) < FIT_RADIUS_UM * scale) & (den > 0.5)
    return float(np.max(num[inside] / den[inside]))


def fit_models(data, valid, center, scale, vertex_deg):
    """the Gaussian and the logistic hexagon fitted to data (background subtracted) on the blocks within FIT_RADIUS_UM of center that hold
    no pixel left out, lengths in pixels. Returns the Gaussian, the logistic hexagon, the record of its starts, and the peak"""
    b = block(scale)
    mean, ok, xb, yb = binned(data, valid, b)
    region = ok & (np.hypot(xb - center[0], yb - center[1]) < FIT_RADIUS_UM * scale)
    z = mean[region]
    peak = image_peak(data, valid, center, scale)
    g = fit_gaussian(xb[region], yb[region], z, peak, center, scale)
    f, starts = fit_logistic_hexagon(xb[region], yb[region], z, peak, g, scale, vertex_deg, b)
    return g, f, starts, peak


def model_images(shape, g, f):
    """the two fitted models on every pixel of the crop"""
    y, x = np.indices(shape, dtype=float)
    return gaussian_image(x, y, *g), logistic_hexagon_image(x, y, *f)


CUTS = [("V%d" % (k + 1), 60.0 * k) for k in range(3)] + [("S%d" % (k + 1), 30.0 + 60.0 * k) for k in range(3)]


def analyze(name, data_dir=DATA):
    """the fits, the cuts and the widths of the stored photograph NAME"""
    data_dir = Path(data_dir)
    info = json.loads((data_dir / ("%s.json" % name)).read_text())
    counts, valid = decode(Image.open(data_dir / ("%s.png" % name)))
    return analysis(counts - info["background_counts"], valid, info)


def analysis(data, valid, info):
    """the fits, the cuts and the widths of the image data (background subtracted), whose pixels valid are not left out, described by the
    record info (px_per_um, vertex_deg and center_px are read)"""
    scale, vertex = info["px_per_um"], info["vertex_deg"]
    g, f, starts, peak = fit_models(data, valid, info["center_px"], scale, vertex)
    gauss, hexagon = model_images(data.shape, g, f)
    y, x = np.indices(data.shape)
    region = np.hypot(x - info["center_px"][0], y - info["center_px"][1]) < FIT_RADIUS_UM * scale
    rms = {k: float(100.0 * np.sqrt(np.mean((data - m)[region & valid] ** 2)) / peak)
           for k, m in (("gaussian", gauss), ("logistic_hexagon", hexagon))}
    left_out = float(100.0 * np.mean(~valid[region]))
    center, theta = (f[1], f[2]), f[5]
    band = int(round(0.5 * BAND_UM * scale))
    everywhere = np.ones(data.shape, bool)
    cuts = []
    for label, offset in CUTS:
        t = theta + offset
        s, v, good = cut(data, valid, center, t, VIEW_HALF_UM * scale, band)
        s, vg, _ = cut(gauss, everywhere, center, t, VIEW_HALF_UM * scale, band)
        s, vh, _ = cut(hexagon, everywhere, center, t, VIEW_HALF_UM * scale, band)
        v = np.where(good, v, np.nan)
        cuts.append(dict(label=label, theta_deg=float(t), s_um=s / scale, data=v / peak, gaussian=vg / peak, hexagon=vh / peak,
                         h_um=half_width(s, v) / scale, h_gaussian_um=half_width(s, vg) / scale,
                         h_logistic_hexagon_um=half_width(s, vh) / scale))
    return dict(info=info, data=data, valid=valid, scale=scale, vertex=vertex, g=g, f=f, starts=starts, peak=peak, gauss=gauss,
                hexagon=hexagon, rms=rms, left_out=left_out, center=center, cuts=cuts)


def widths_record(name, a):
    """the numbers of the figure of NAME, written beside it"""
    def mean(key, kind):
        return float(np.mean([c[key] for c in a["cuts"] if c["label"][0] == kind]))

    def um(v):
        return None if not np.isfinite(v) else round(float(v) / s, 3)
    g, f, s, info = a["g"], a["f"], a["scale"], a["info"]
    origin = info["crop_origin_px"]
    out = {
        "photograph": info["photograph"],
        "px_per_um": round(s, 4),
        "definitions": {
            "h": "half the distance between the outermost crossings of 1/e^2 of the maximum of a cut, the background subtracted",
            "cuts": "V1 to V3 through opposite vertices of the hexagons of the logistic hexagon, S1 to S3 through the midpoints of "
                    "opposite sides, through its center, theta_deg from the x axis of the photograph toward its y axis (rows, downward)",
            "peak": "maximum of the photograph, background subtracted, smoothed by a Gaussian of %g um" % PEAK_SMOOTH_UM,
            "logistic_hexagon": "intensity H / (1 + exp((d - r0) / s)), d the hexagonal distance from the center, the largest "
                                "projection on the three directions of the midpoints of the sides of a regular hexagon with a vertex "
                                "along theta_deg. Every line of constant intensity is a regular hexagon: of inscribed radius r0 at half "
                                "of H, and r0 - s ln 9 and r0 + s ln 9 at 90 and 10 percent of H (null where the profile never reaches "
                                "90 percent). The side of a regular hexagon is its inscribed radius times 2/sqrt(3)",
            "rms_residual_percent_of_peak": "rms of the photograph minus the model over the pixels within %g um of the center that are "
                                            "not left out" % FIT_RADIUS_UM,
            "scale": "every length carries the relative uncertainty of the scale, %.1f percent"
                     % (100.0 * info["px_per_um_relative_uncertainty"]),
        },
        "cuts": {c["label"]: {"theta_deg": round(c["theta_deg"], 3), "h_um": round(c["h_um"], 3),
                              "h_gaussian_um": round(c["h_gaussian_um"], 3),
                              "h_logistic_hexagon_um": round(c["h_logistic_hexagon_um"], 3)}
                 for c in a["cuts"]},
        "hexagon_ratio": round(2.0 / SQRT3, 4),
    }
    for key, suffix in (("h_um", ""), ("h_gaussian_um", "_gaussian"), ("h_logistic_hexagon_um", "_logistic_hexagon")):
        hv, hs = mean(key, "V"), mean(key, "S")
        out.update({"hV_um" + suffix: round(hv, 3), "hS_um" + suffix: round(hs, 3), "hV_over_hS" + suffix: round(hv / hs, 4)})
    out["gaussian"] = {"amplitude_over_peak": round(g[0] / a["peak"], 4), "w1_um": round(g[3] / s, 3), "w2_um": round(g[4] / s, 3),
                       "w1_direction_deg": round(float(np.degrees(g[5])), 2),
                       "geometric_mean_um": round(float(np.sqrt(g[3] * g[4])) / s, 3),
                       "center_px": [round(g[1] + origin[0], 2), round(g[2] + origin[1], 2)]}
    out["logistic_hexagon"] = {"H_counts": round(f[0], 3), "H_over_peak": round(f[0] / a["peak"], 4),
                               "r0_um": round(f[3] / s, 3), "s_um": round(f[4] / s, 3),
                               "inscribed_radius_90_um": um(level_radius(f[3], f[4], 0.9)),
                               "inscribed_radius_10_um": um(level_radius(f[3], f[4], 0.1)),
                               "theta_deg": round(f[5], 3),
                               "center_px": [round(f[1] + origin[0], 2), round(f[2] + origin[1], 2)],
                               "center_from_gaussian_um": [round((f[1] - g[1]) / s, 3), round((f[2] - g[2]) / s, 3)],
                               "starts": [{"theta_start_deg": round(a["vertex"] + st, 3), "theta_deg": round(t, 3), "rms_percent_of_peak":
                                           round(100.0 * rms / a["peak"], 4)} for st, t, rms in a["starts"]]}
    out["center_meaning"] = "column and row in the photograph"
    out["rms_residual_percent_of_peak"] = {k: round(v, 3) for k, v in a["rms"].items()}
    out["left_out_percent"] = round(a["left_out"], 3)
    out["peak_counts"] = round(a["peak"], 3)
    return out


# drawing ----------------------------------------------------------------------------------------------------------------------------------
def frameless(ax):
    """an axes for a photograph: no frame and no ticks"""
    ax.xaxis.set_visible(False)
    ax.yaxis.set_visible(False)
    for spine in ax.spines.values():
        spine.set_visible(False)


def show(ax, image, center, scale, half, **kw):
    """the photograph image on ax in micrometers from center (column, row), y up, over +-half"""
    h, w = image.shape[:2]
    extent = ((-0.5 - center[0]) / scale, (w - 0.5 - center[0]) / scale, -(h - 0.5 - center[1]) / scale, (0.5 + center[1]) / scale)
    im = ax.imshow(image, extent=extent, origin="upper", interpolation="antialiased", **kw)
    ax.set_xlim(-half, half)
    ax.set_ylim(-half, half)
    ax.set_aspect("equal")
    return im


def scale_bar(ax, image, center, scale, length, x0, y0):
    """a bar of length micrometers from (x0, y0) to the right, its label under it, white on a dark part of the photograph and black on
    a light one"""
    gray = image if image.ndim == 2 else image[..., :3].mean(axis=2)
    cols = np.arange(int(center[0] + x0 * scale), int(center[0] + (x0 + length) * scale) + 1)
    rows = np.arange(int(center[1] - (y0 + 2.0) * scale), int(center[1] - (y0 - 0.25 * length) * scale) + 1)
    color = "black" if np.mean(gray[np.ix_(rows, cols)]) > 128 else "white"
    ax.plot([x0, x0 + length], [y0, y0], color=color, lw=2.0, solid_capstyle="butt")
    ax.annotate("%g µm" % length, (x0 + 0.5 * length, y0), xytext=(0, -2.5), textcoords="offset points", ha="center", va="top",
                color=color, fontsize=style.TICK_PT)


def face():
    """the figure of the face of the fiber"""
    cal = calibration()
    mode_cal, wide_cal, core_cal = cal[MODE_FILE], cal[WIDE_FILE], cal[CORE_FILE]
    mode = np.asarray(Image.open(APPARATUS / MODE_FILE).convert("RGB"))
    wide = np.asarray(Image.open(APPARATUS / WIDE_FILE).convert("L"))
    core = np.asarray(Image.open(APPARATUS / CORE_FILE).convert("L"))
    left, gap_h, gap_v, right, top, bottom = 0.6, 0.55, 0.5, 0.05, 0.4, 0.05
    width = style.WIDTH_CM["two"]
    a = (width - left - gap_h - gap_v - right) / 3.0
    height = top + 2 * a + gap_v + bottom
    fig, ax0 = style.figure("two", height_cm=height)
    ax0.remove()

    def axes(x, y, w, h):
        return fig.add_axes([x / width, y / height, w / width, h / height])
    ax_a = axes(left, bottom + a + gap_v, a, a)
    ax_b = axes(left, bottom, a, a)
    ax_c = axes(left + a + gap_h, bottom, 2 * a + gap_v, 2 * a + gap_v)
    # (a) the whole image, at the scale of the photograph of which it is a crop
    s_mode = mode_cal["px_per_um"]
    c_mode = (0.5 * (mode.shape[1] - 1), 0.5 * (mode.shape[0] - 1))
    half_mode = 0.5 * min(mode.shape[:2]) / s_mode
    s_wide = wide_cal["cladding_radius_px"] / cal["cladding_radius_um"]
    show(ax_a, mode, c_mode, s_mode, half_mode)
    show(ax_b, wide, wide_cal["center_px"], s_wide, WIDE_HALF_UM, cmap="gray", vmin=0, vmax=255)
    show(ax_c, core, core_cal["core_center_px"], core_cal["px_per_um"], CORE_HALF_UM, cmap="gray", vmin=0, vmax=255)
    scale_bar(ax_a, mode, c_mode, s_mode, 50.0, -0.93 * half_mode, 0.9 * half_mode)
    scale_bar(ax_b, wide, wide_cal["center_px"], s_wide, 100.0, -0.954 * WIDE_HALF_UM, 0.92 * WIDE_HALF_UM)
    scale_bar(ax_c, core, core_cal["core_center_px"], core_cal["px_per_um"], 20.0, -0.93 * CORE_HALF_UM, 0.9 * CORE_HALF_UM)
    for ax, letter in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c")):
        frameless(ax)
        style.panel(ax, letter, x=-0.02 if ax is not ax_c else -0.008)
    stem = APPARATUS / "fiber_face"
    style.save(fig, str(stem))
    print("wrote %s.pdf and %s.png" % (stem, stem))


def nice_limit(x):
    """the smallest of 5, 10, 15, 20, 25, 30, 40, 50, 60, 80 and 100 at or above x"""
    return next((v for v in (5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100) if v >= x), 100)


def label_radius(center, scale, shape, direction):
    """the distance from the center, um, at which the label of a cut along direction (a unit vector in the axes, y up) lies wholly on the
    photograph or wholly beyond its frame: 0.915 VIEW_HALF_UM, or the largest distance below it, down to 0.6 VIEW_HALF_UM, at which a
    label does not straddle the edge of the frame. Returns it and whether the label lies on the photograph"""
    half_x, half_y = 3.0 * scale, 2.5 * scale              # about half the size of a label, pixels
    for f in np.arange(0.915, 0.599, -0.005):
        col, row = center[0] + f * VIEW_HALF_UM * direction[0] * scale, center[1] - f * VIEW_HALF_UM * direction[1] * scale
        inside = (half_x <= col <= shape[1] - 1 - half_x) and (half_y <= row <= shape[0] - 1 - half_y)
        outside = col < -half_x or col > shape[1] - 1 + half_x or row < -half_y or row > shape[0] - 1 + half_y
        if inside or outside:
            return f * VIEW_HALF_UM, inside
    return 0.6 * VIEW_HALF_UM, True


def profile(name, data_dir=DATA, out_dir=PROFILES):
    """the two figures of the guided light in the photograph NAME, and its numbers"""
    a = analyze(name, data_dir)
    record = widths_record(name, a)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = out_dir / name
    draw_profile(a, str(stem))
    draw_3d(a, str(stem) + "_3d")
    (out_dir / ("%s_widths.json" % name)).write_text(json.dumps(record, indent=1) + "\n")
    lh = record["logistic_hexagon"]
    print("wrote %s.pdf, %s.png, %s_3d.pdf, %s_3d.png and %s" % (stem, stem, stem, stem, out_dir / ("%s_widths.json" % name)))
    print("hV/hS %.3f (Gaussian %.3f, logistic hexagon %.3f), hV %.2f um, hS %.2f um, Gaussian radii %.2f and %.2f um, rms %.1f %%, "
          "logistic hexagon r0 %.2f um, s %.2f um, inscribed radii %s and %s um at 90 and 10 percent, H %.3f of the peak, theta %.1f deg "
          "(starts %s), rms %.1f %%"
          % (record["hV_over_hS"], record["hV_over_hS_gaussian"], record["hV_over_hS_logistic_hexagon"], record["hV_um"], record["hS_um"],
             record["gaussian"]["w1_um"], record["gaussian"]["w2_um"], record["rms_residual_percent_of_peak"]["gaussian"],
             lh["r0_um"], lh["s_um"], lh["inscribed_radius_90_um"], lh["inscribed_radius_10_um"], lh["H_over_peak"], lh["theta_deg"],
             "/".join("%.1f" % s["theta_deg"] for s in lh["starts"]), record["rms_residual_percent_of_peak"]["logistic_hexagon"]))


def draw_profile(a, stem):
    """the nine-panel figure of the analysis a: the photograph and the residuals of both fits, and the six cuts with their residuals"""
    import matplotlib.colors
    import matplotlib.patheffects as pe
    from matplotlib.lines import Line2D
    scale, center, data, valid, peak = a["scale"], a["center"], a["data"], a["valid"], a["peak"]
    width = style.WIDTH_CM["two"]
    left, p, gap, cbar_gap, cbar_w = 1.55, 4.4, 0.5, 0.25, 0.25
    q = (width - left - 2 * gap - 0.1) / 3.0
    qh, rh, inner = 2.7, 1.35, 0.12                    # the heights of a profile and of its residual, and the gap between them
    bottom, xlab, top, legend_band, letter_band = 0.95, 0.95, 0.75, 0.5, 0.4
    y_s = bottom                                       # the residuals of the side cuts
    y_v = y_s + rh + inner + qh + letter_band + xlab   # the residuals of the vertex cuts
    y1 = y_v + rh + inner + qh + letter_band + legend_band + xlab
    height = y1 + p + top
    fig, ax0 = style.figure("two", height_cm=height)
    ax0.remove()

    def axes(x, y, w, h, **kw):
        return fig.add_axes([x / width, y / height, w / width, h / height], **kw)
    img_axes = [axes(left + k * (p + gap), y1, p, p) for k in range(3)]
    cax = axes(left + 3 * p + 2 * gap + cbar_gap, y1, cbar_w, p)
    cax.set_label("<colorbar>")
    res_axes = [axes(left + k * (q + gap), y, q, rh) for y in (y_v, y_s) for k in range(3)]
    cut_axes = [axes(left + k * (q + gap), y + rh + inner, q, qh, sharex=res_axes[3 * j + k])
                for j, y in enumerate((y_v, y_s)) for k in range(3)]
    for ax in res_axes:
        ax.set_gid("decoration")                       # the residual under each profile shares its letter

    # row 1: the photograph and the residuals
    norm_photo = np.where(valid, data / peak, np.nan)
    gray = matplotlib.colormaps["gray"].with_extremes(bad=LEFT_OUT_COLOR)
    show(img_axes[0], norm_photo, center, scale, VIEW_HALF_UM, cmap=gray, vmin=0.0, vmax=1.0)
    res = [np.where(valid, 100.0 * (data - m) / peak, np.nan) for m in (a["gauss"], a["hexagon"])]
    y, x = np.indices(data.shape)
    view = (np.abs(x - center[0]) < VIEW_HALF_UM * scale) & (np.abs(y - center[1]) < VIEW_HALF_UM * scale) & valid
    lim = nice_limit(max(np.percentile(np.abs(r[view]), 99.5) for r in res))
    div = matplotlib.colormaps["RdBu_r"].with_extremes(bad=LEFT_OUT_COLOR)
    for ax, r in zip(img_axes[1:], res):
        im = show(ax, r, center, scale, VIEW_HALF_UM, cmap=div, vmin=-lim, vmax=lim)
    cb = fig.colorbar(im, cax=cax)
    cb.set_label("residual (% of peak)")
    cb.outline.set_linewidth(style.FRAME_PT)
    cb.outline.set_edgecolor(style.FRAME)
    titles = ("de-fringed photograph", "photograph minus Gaussian", "photograph minus logistic hexagon")
    for k, (ax, title) in enumerate(zip(img_axes, titles)):
        ax.set_title(title, fontsize=style.TICK_PT)
        ax.set_xlabel("x (µm)")
        ax.set_xticks(np.arange(-30, 31, 10))
        ax.set_yticks(np.arange(-30, 31, 10))
        for side in ("top", "right"):
            ax.spines[side].set_visible(True)
        if k == 0:
            ax.set_ylabel("y (µm)")
        else:
            ax.tick_params(labelleft=False)
        style.panel(ax, "abc"[k])
    # the hexagons at 90 and 10 percent of H and the cuts on the photograph: a direction in the photograph, y down, is mirrored in the
    # axes, y up
    f = a["f"]
    halo = [pe.withStroke(linewidth=1.9, foreground="white")]
    for level in (0.9, 0.1):
        r = level_radius(f[3], f[4], level)
        if np.isfinite(r):
            hx, hy = hexagon_vertices(2.0 * r / SQRT3 / scale, f[5])
            img_axes[0].plot(hx, -hy, color=HEXAGON_COLOR, lw=0.8, solid_joinstyle="miter", path_effects=halo)
    outline = [pe.withStroke(linewidth=2.0, foreground="black")]
    # the frame of the photograph in the axes, um, within which the cuts are drawn
    frame = np.array([[(-0.5 - center[0]) / scale, (data.shape[1] - 0.5 - center[0]) / scale],
                      [-(data.shape[0] - 0.5 - center[1]) / scale, (0.5 + center[1]) / scale]])

    def to_frame(v):
        """the distance from the center to the frame along the unit vector v, less 0.4 um so that the outline of a cut stays inside"""
        return min((frame[k, 1] if v[k] > 0 else frame[k, 0]) / v[k] for k in (0, 1) if abs(v[k]) > 1e-12) - 0.4
    for c in a["cuts"]:
        t = np.radians(c["theta_deg"])
        u = np.array([np.cos(t), -np.sin(t)])
        rho, on_photo = label_radius(center, scale, data.shape, u)
        ahead = min(0.8 * VIEW_HALF_UM, rho - 4.0, to_frame(u))
        behind = min(0.8 * VIEW_HALF_UM, to_frame(-u))
        ls = "-" if c["label"][0] == "V" else (0, (3.0, 1.8))
        img_axes[0].plot([-behind * u[0], ahead * u[0]], [-behind * u[1], ahead * u[1]], color="white", lw=0.8, ls=ls,
                         dash_capstyle="butt", path_effects=outline)
        # white with a black edge on the photograph, black on the white beyond the edge of the frame
        img_axes[0].text(*(rho * u), c["label"], color="white" if on_photo else style.INK, fontsize=style.TICK_PT, ha="center",
                         va="center", path_effects=[pe.withStroke(linewidth=1.8, foreground="black")] if on_photo else None)

    # rows 2 and 3: the cuts and, under each, its residuals
    curves = np.concatenate([np.concatenate([c["data"], c["gaussian"], c["hexagon"]]) for c in a["cuts"]])
    y_low = -0.05
    y_high = max(1.3, y_low + (np.nanmax(curves) - y_low) / 0.8)     # the top fifth of each panel stays free for its labels
    residuals = [(100.0 * (c["data"] - c["gaussian"]), 100.0 * (c["data"] - c["hexagon"])) for c in a["cuts"]]
    r_lim = nice_limit(max(np.nanmax(np.abs(r)) for pair in residuals for r in pair))
    for k, (ax, rax, c, (rg, rh_)) in enumerate(zip(cut_axes, res_axes, a["cuts"], residuals)):
        ax.plot(c["s_um"], c["data"], color=style.INK, lw=0.7)
        ax.plot(c["s_um"], c["gaussian"], color=GAUSSIAN_COLOR, ls=GAUSSIAN_STYLE, lw=style.DATA_PT)
        ax.plot(c["s_um"], c["hexagon"], color=HEXAGON_COLOR, ls=HEXAGON_STYLE, lw=style.DATA_PT)
        ax.set_xlim(-VIEW_HALF_UM, VIEW_HALF_UM)
        ax.set_ylim(y_low, y_high)
        ax.set_xticks(np.arange(-30, 31, 10))
        ax.set_yticks([0.0, 0.5, 1.0])
        ax.tick_params(labelbottom=False)
        ax.text(0.03, 0.97, c["label"], transform=ax.transAxes, ha="left", va="top", fontsize=style.LABEL_PT)
        ax.text(0.97, 0.97, "photograph: h = %.1f µm" % c["h_um"], transform=ax.transAxes, ha="right", va="top", fontsize=style.TICK_PT)
        rax.axhline(0.0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
        rax.plot(c["s_um"], rg, color=GAUSSIAN_COLOR, ls=GAUSSIAN_STYLE, lw=0.9)
        rax.plot(c["s_um"], rh_, color=HEXAGON_COLOR, ls=HEXAGON_STYLE, lw=0.9)
        rax.set_ylim(-1.08 * r_lim, 1.08 * r_lim)
        rax.set_yticks([-r_lim, 0, r_lim])
        rax.set_xlabel("position along the cut (µm)")
        if k % 3 == 0:
            ax.set_ylabel("intensity / peak")
            rax.set_ylabel("residual\n(% of peak)")
        else:
            ax.tick_params(labelleft=False)
            rax.tick_params(labelleft=False)
        style.panel(ax, "defghi"[k])
    fig.align_ylabels([cut_axes[0], res_axes[0], cut_axes[3], res_axes[3]])
    handles = [Line2D([], [], color=style.INK, lw=0.7), Line2D([], [], color=GAUSSIAN_COLOR, ls=GAUSSIAN_STYLE, lw=style.DATA_PT),
               Line2D([], [], color=HEXAGON_COLOR, ls=HEXAGON_STYLE, lw=style.DATA_PT)]
    fig.legend(handles, ["photograph, de-fringed", "2D Gaussian fit, its section and residual",
                         "2D logistic-hexagon fit, its section and residual"], ncol=3,
               loc="center", bbox_to_anchor=(0.5, (y_v + rh + inner + qh + letter_band + 0.5 * legend_band) / height),
               handlelength=3.2, columnspacing=2.0)
    clear_of_data(fig, cut_axes)
    style.save(fig, stem)


def block_means(image, valid, b):
    """the image averaged over the valid pixels of b x b blocks (nan where fewer than half are valid), and the coordinates of the block
    centers, pixels"""
    h, w = image.shape[0] // b, image.shape[1] // b
    num = np.where(valid, image, 0.0)[:h * b, :w * b].reshape(h, b, w, b).sum(axis=(1, 3))
    den = valid[:h * b, :w * b].reshape(h, b, w, b).sum(axis=(1, 3))
    mean = np.where(den >= 0.5 * b * b, num / np.maximum(den, 1), np.nan)
    return mean, b * np.arange(w) + 0.5 * (b - 1), b * np.arange(h) + 0.5 * (b - 1)


def cage(ax, model, height, origin, center, scale, peak, rings, theta_deg, color, ls, zorder):
    """a model (a function of the column and row of the photograph) of the given height drawn as a cage: its lines of constant intensity
    rings (a list of columns, rows and heights over the peak) and twelve meridians from center, along theta_deg and every 30 degrees from
    it, from the highest level of CAGE_LEVELS down to CAGE_FLOOR of the height, so that the top inside the highest line stays open. In the
    axes, um from origin with y up and intensity / peak, clipped at SURFACE_HALF_UM"""
    def draw(col, row, z):
        x, y = (col - origin[0]) / scale, -(row - origin[1]) / scale
        out = (np.abs(x) > SURFACE_HALF_UM) | (np.abs(y) > SURFACE_HALF_UM)
        ax.plot(np.where(out, np.nan, x), np.where(out, np.nan, y), z, color=color, ls=ls, lw=0.6, zorder=zorder, dash_capstyle="butt")
    for col, row, level in rings:
        draw(col, row, np.full(len(col), level))
    t = np.linspace(0.0, 1.5 * SURFACE_HALF_UM * scale, 400)
    for k in range(12):
        phi = np.radians(theta_deg + 30.0 * k)
        col, row = center[0] + t * np.cos(phi), center[1] + t * np.sin(phi)
        z = model(col, row)
        keep = (z >= CAGE_FLOOR * height) & (z <= max(CAGE_LEVELS) * height)
        draw(col[keep], row[keep], z[keep] / peak)


def draw_3d(a, stem):
    """the photograph of the analysis a as a surface over the plane of the image, with both fitted models drawn over it as cages"""
    import matplotlib.colors
    from matplotlib.colors import LightSource
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    scale, center, data, valid, peak, g, f = a["scale"], a["center"], a["data"], a["valid"], a["peak"], a["g"], a["f"]
    b = max(1, int(round(SURFACE_BIN_UM * scale)))
    mean, xc, yc = block_means(data, valid, b)
    xu, yu = (xc - center[0]) / scale, -(yc - center[1]) / scale
    cols, rows = np.abs(xu) <= SURFACE_HALF_UM, np.abs(yu) <= SURFACE_HALF_UM
    X, Y = np.meshgrid(xu[cols], yu[rows][::-1])                # y increasing, so that the normals of the surface point up
    Z = mean[np.ix_(rows, cols)][::-1] / peak
    z_top = max(1.0, float(np.nanmax(Z)))
    fig, ax0 = style.figure("one", height_cm=6.6)
    ax0.remove()
    ax = fig.add_axes([-0.06, -0.09, 1.12, 1.0], projection="3d", computed_zorder=False)
    # the gray of the surface darkens with the intensity, and a light shades its slopes, at the vertical exaggeration of the drawing
    ramp = matplotlib.colors.LinearSegmentedColormap.from_list("surface", SURFACE_GRAYS)
    colors = LightSource(azdeg=225.0, altdeg=35.0).shade(np.nan_to_num(Z), cmap=ramp, vmin=0.0, vmax=z_top, blend_mode="soft",
                                                         vert_exag=BOX_ASPECT[2] * 2.0 * SURFACE_HALF_UM / z_top,
                                                         dx=SURFACE_BIN_UM, dy=SURFACE_BIN_UM)
    surf = ax.plot_surface(X, Y, np.ma.masked_invalid(Z), facecolors=colors, shade=False, linewidth=0, antialiased=False, rstride=1,
                           cstride=1, zorder=1)
    surf.set_rasterized(True)
    # the logistic hexagon: regular hexagons at the levels of CAGE_LEVELS, around its center
    rings = []
    for level in CAGE_LEVELS:
        r = level_radius(f[3], f[4], level)
        if np.isfinite(r):
            hx, hy = hexagon_vertices(2.0 * r / SQRT3, f[5])
            rings.append((f[1] + hx, f[2] + hy, level * f[0] / peak))
    cage(ax, lambda x, y: logistic_hexagon_image(x, y, *f), f[0], center, (f[1], f[2]), scale, peak, rings, f[5], HEXAGON_COLOR,
         HEXAGON_STYLE, 3)
    # the Gaussian: ellipses at the same levels, around its own center, and its meridians along the same directions
    t = np.linspace(0.0, 2.0 * np.pi, 181)
    rings = []
    for level in CAGE_LEVELS:
        rho = np.sqrt(0.5 * np.log(1.0 / level))
        u, v = g[3] * rho * np.cos(t), g[4] * rho * np.sin(t)
        rings.append((g[1] + u * np.cos(g[5]) - v * np.sin(g[5]), g[2] + u * np.sin(g[5]) + v * np.cos(g[5]), level * g[0] / peak))
    cage(ax, lambda x, y: gaussian_image(x, y, *g), g[0], center, (g[1], g[2]), scale, peak, rings, f[5], GAUSSIAN_COLOR, GAUSSIAN_STYLE, 2)
    ax.set_xlim(-SURFACE_HALF_UM, SURFACE_HALF_UM)
    ax.set_ylim(-SURFACE_HALF_UM, SURFACE_HALF_UM)
    ax.set_zlim(0.0, z_top)
    ax.set_xticks([-30, -15, 0, 15, 30])
    ax.set_yticks([-30, -15, 0, 15, 30])
    ax.set_zticks([0.0, 0.5, 1.0])
    ax.set_xlabel("x (µm)", labelpad=-4)
    ax.set_ylabel("y (µm)", labelpad=-4)
    ax.set_zlabel("intensity / peak", labelpad=-1)
    ax.tick_params(axis="both", pad=-2)
    ax.tick_params(axis="z", pad=0)
    ax.set_box_aspect(BOX_ASPECT, zoom=1.0)
    ax.view_init(elev=VIEW_DEG[0], azim=VIEW_DEG[1])
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_pane_color((1.0, 1.0, 1.0, 0.0))
        axis.pane.set_edgecolor(style.LIGHT)
        axis._axinfo["grid"].update(color="#E3E3E3", linewidth=0.4)
        axis._axinfo["tick"].update(inward_factor=0.0, outward_factor=0.3)
        axis.line.set_color(style.FRAME)
        axis.line.set_linewidth(style.FRAME_PT)
    handles = [Patch(facecolor=SURFACE_GRAYS[1], edgecolor=style.FRAME, lw=0.4),
               Line2D([], [], color=GAUSSIAN_COLOR, ls=GAUSSIAN_STYLE, lw=style.DATA_PT),
               Line2D([], [], color=HEXAGON_COLOR, ls=HEXAGON_STYLE, lw=style.DATA_PT)]
    fig.legend(handles, ["photograph, de-fringed", "2D Gaussian fit", "2D logistic-hexagon fit"], loc="upper left",
               bbox_to_anchor=(0.0, 1.0), ncol=1, handlelength=3.2)
    style.save(fig, stem)


def clear_of_data(fig, axes):
    """refuse a text inside one of the axes that lies over a plotted curve"""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for ax in axes:
        points = style._data_points(ax)
        for t in ax.texts:
            box = t.get_window_extent(r).padded(1.0)
            if np.any((points[:, 0] > box.x0) & (points[:, 0] < box.x1) & (points[:, 1] > box.y0) & (points[:, 1] < box.y1)):
                raise style.FigureError("the text %r lies over a curve" % t.get_text())


# the self-test ----------------------------------------------------------------------------------------------------------------------------
def self_test():
    """the geometry on synthetic images, the stored format, the fits on synthetic modes, and the calibration of the face"""
    results = []
    cal = calibration()
    vertex, r = 26.4, 80.0
    shape, c = (401, 401), (200.3, 199.7)
    mask = hexagon_mask(shape, c, r, vertex)
    area = mask.sum() / (2.0 * SQRT3 * r ** 2) - 1.0
    tv, ts = np.radians(vertex), np.radians(vertex + 30.0)
    rc = r / np.cos(np.pi / 6)

    def inside(d, t):
        return bool(hexagon_distance(d * np.cos(t), d * np.sin(t), vertex) < r)
    edges = inside(0.99 * rc, tv) and not inside(1.01 * rc, tv) and inside(0.99 * r, ts) and not inside(1.01 * r, ts) \
        and inside(1.1 * r, tv) and not inside(1.1 * r, ts)
    hx, hy = hexagon_vertices(rc, vertex)
    on_edge = np.allclose(hexagon_distance(hx, hy, vertex), r)
    results.append((abs(area) < 0.005 and edges and on_edge, "the regular hexagon of inscribed radius 80 pixels covers %.4f of 2 sqrt(3) "
                    "r^2, its vertices lie at r / cos 30 along %.1f degrees and its sides at r along %.1f degrees" % (1 + area, vertex, vertex + 30)))
    y, x = np.indices((300, 340), dtype=float)
    w1, w2, phi, theta = 60.0, 35.0, 0.4, np.degrees(1.4)
    spot = gaussian_image(x, y, 1.0, 171.2, 148.7, w1, w2, phi)
    s, v, good = cut(spot, np.ones(spot.shape, bool), (171.2, 148.7), theta, 120.0, band=0)
    w_t = 1.0 / np.sqrt(np.cos(np.radians(theta) - phi) ** 2 / w1 ** 2 + np.sin(np.radians(theta) - phi) ** 2 / w2 ** 2)
    err = np.max(np.abs(v - np.exp(-2.0 * s ** 2 / w_t ** 2)))
    hw = half_width(s, v) / w_t - 1.0
    results.append((err < 2e-3 and abs(hw) < 3e-3 and good.all(), "the cut of an elliptical Gaussian at %.1f degrees follows its "
                    "analytic profile to %.1e and its half-width at 1/e^2 is its radius %.2f pixels to %+.2f percent" % (theta, err, w_t, 100 * hw)))
    bad = np.ones(spot.shape, bool)
    bad[148, 171] = False
    _, _, g2 = cut(spot, bad, (171.2, 148.7), theta, 120.0, band=1)
    results.append((0 < np.sum(~g2) < 8, "a pixel left out removes %d points of a cut 3 lines wide around it" % np.sum(~g2)))
    stored = encode(np.array([[-0.3, 12.346], [296.33, 7.0]]), np.array([[True, True], [True, False]]))
    buf = io.BytesIO()
    Image.fromarray(stored).save(buf, format="PNG")
    buf.seek(0)
    back, ok = decode(Image.open(buf))
    results.append((np.allclose(back, [[0.0, 12.35], [296.33, 0.0]]) and ok.tolist() == [[True, True], [True, False]],
                    "the stored image keeps the counts to 0.01, clips them at 0 and marks a pixel left out"))
    # the logistic hexagon, on a noisy synthetic one whose orientation lies 12 degrees from the start
    scale = 3.0
    n = int(2 * CROP_HALF_UM * scale) + 1
    cen = (0.5 * n + 2.3, 0.5 * n - 1.6)
    truth = (150.0, cen[0], cen[1], 14.0 * scale, 1.5 * scale, vertex + 12.0)
    rng = np.random.default_rng(5)
    yy, xx = np.indices((n, n), dtype=float)
    img = logistic_hexagon_image(xx, yy, *truth) + rng.normal(0.0, 3.0, (n, n))
    valid = np.ones((n, n), bool)
    valid[150:154, 160:166] = False
    synthetic = analysis(img, valid, dict(px_per_um=scale, vertex_deg=vertex, center_px=(0.5 * n, 0.5 * n)))
    f, starts = synthetic["f"], synthetic["starts"]
    dc = np.hypot(f[1] - cen[0], f[2] - cen[1]) / scale
    spread = max(t for _, t, _ in starts) - min(t for _, t, _ in starts)
    results.append((abs(f[0] / truth[0] - 1) < 0.01 and dc < 0.05 and abs(f[3] / truth[3] - 1) < 0.01 and abs(f[4] / truth[4] - 1) < 0.03
                    and abs(f[5] - truth[5]) < 0.2 and spread < 0.2,
                    "the logistic hexagon fitted to a noisy synthetic one returns H %.2f (150), r0 %.3f um (14), s %.3f um (1.5), "
                    "orientation %.2f degrees (%.2f), its center within %.3f um, and the same orientation from the three starts to %.2f "
                    "degrees" % (f[0], f[3] / scale, f[4] / scale, f[5], truth[5], dc, spread)))
    side = np.radians(truth[5] + 30.0)
    radii = [level_radius(truth[3], truth[4], q) for q in (0.9, 0.5, 0.1)]
    levels = [logistic_hexagon_image(cen[0] + r * np.cos(side), cen[1] + r * np.sin(side), *truth) / truth[0] for r in radii]
    results.append((np.allclose(levels, (0.9, 0.5, 0.1), atol=1e-9) and np.isnan(level_radius(1.0, 1.0, 0.9)),
                    "the logistic hexagon is at %.3f, %.3f and %.3f of its height on the hexagons of inscribed radii r0 - s ln 9, r0 and "
                    "r0 + s ln 9, and has no hexagon at 90 percent when r0 < s ln 9" % tuple(levels)))
    with tempfile.TemporaryDirectory() as tmp:
        stem = os.path.join(tmp, "synthetic_3d")
        draw_3d(synthetic, stem)
        sizes = [os.path.getsize(stem + ext) for ext in (".pdf", ".png") if os.path.exists(stem + ext)]
    results.append((len(sizes) == 2 and min(sizes) > 10000, "the three-dimensional figure of the synthetic logistic hexagon passes the "
                    "checks of the style and is saved as PDF and PNG (%s kB)" % " and ".join("%.0f" % (s / 1e3) for s in sizes)))
    gtrue = (120.0, cen[0], cen[1], 22.0 * scale, 16.0 * scale, np.radians(35.0))
    gimg = gaussian_image(xx, yy, *gtrue) + rng.normal(0.0, 2.0, (n, n))
    mean, okb, xb, yb = binned(gimg, valid, 1)
    gg = fit_gaussian(xb[okb], yb[okb], mean[okb], 120.0, (0.5 * n, 0.5 * n), scale)
    results.append((abs(gg[3] / gtrue[3] - 1) < 0.003 and abs(gg[4] / gtrue[4] - 1) < 0.003 and abs(np.degrees(gg[5]) - 35.0) < 0.5,
                    "the Gaussian model fitted to a noisy synthetic one returns its radii %.2f and %.2f um (22 and 16) along %.1f degrees "
                    "(35)" % (gg[3] / scale, gg[4] / scale, np.degrees(gg[5]))))
    sharp = ndimage.gaussian_filter(mask.astype(float), 0.5)
    hv, hs = (np.mean([half_width(*cut(sharp, np.ones(shape, bool), c, vertex + o, 130.0)[:2]) for o in offsets])
              for offsets in ((0, 60, 120), (30, 90, 150)))
    results.append((abs(hv / hs / (2 / SQRT3) - 1) < 0.01, "a sharp hexagon gives hV/hS = %.4f (2/sqrt(3) = %.4f)"
                    % (hv / hs, 2 / SQRT3)))
    disk = (np.hypot(*(np.indices((300, 320)) - np.array([151.4, 160.2])[:, None, None])) < 97.0) * 200.0 + 20.0
    edge = steepest_edge(ndimage.gaussian_filter(disk, 1.5), (160.2, 151.4), 30.0)
    results.append((abs(edge / 97.0 - 1) < 0.01, "the steepest radial edge of a synthetic disk of radius 97 pixels is found at %.1f" % edge))
    for label, path in (("the manufacturer's cross section", CROSS_FILE), ("the image of the whole facet", WIDE_FILE)):
        img = np.asarray(Image.open(APPARATUS / path).convert("L"), float)
        center, radius = cal[path]["center_px"], cal[path]["cladding_radius_px"]
        # beyond the kagome region (64 um of 158), whose edge is the steepest in the cross section
        edge = steepest_edge(img, center, 0.6 * radius)
        results.append((abs(edge / radius - 1) < 0.02, "in %s the stated cladding radius %.2f pixels lies on the steepest radial edge "
                        "beyond 0.6 of it, at %.1f pixels (%+.2f percent)" % (label, radius, edge, 100 * (edge / radius - 1))))
    m = cal[MODE_FILE]
    img = Image.open(APPARATUS / MODE_FILE)
    inside_source = all(0 <= m["crop_origin_px"][k] and m["crop_origin_px"][k] + img.size[k] <= m["source_size_px"][k] for k in (0, 1))
    # beyond the guided light, whose edge is the steepest inside the kagome region
    edge = steepest_edge(np.asarray(img.convert("L"), float), m["kagome_center_px"], 0.6 * m["kagome_radius_px"])
    results.append((list(img.size) == m["size_px"] and inside_source and abs(edge / m["kagome_radius_px"] - 1) < 0.02,
                    "%s lies inside its source photograph at the stated offset (%d, %d), and its stated kagome radius %.1f pixels, %.1f um "
                    "at %.3f pixels per um, lies on the steepest radial edge beyond 0.6 of it, at %.1f pixels (%+.2f percent)"
                    % (MODE_FILE, m["crop_origin_px"][0], m["crop_origin_px"][1], m["kagome_radius_px"],
                       m["kagome_radius_px"] / m["px_per_um"], m["px_per_um"], edge, 100 * (edge / m["kagome_radius_px"] - 1))))
    for ok, text in results:
        print(("PASS " if ok else "FAIL ") + text)
    return 0 if all(ok for ok, _ in results) else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", nargs="?", choices=["face", "prepare", "profile"], help="the figure or the data to write")
    parser.add_argument("name", nargs="?", help="the photograph of the guided light, for prepare and profile")
    parser.add_argument("--work", help="for prepare: the folder of the analysis of the photographs")
    parser.add_argument("--data", default=str(DATA), help="the folder of the stored photographs, written by prepare and read by profile "
                                                         "(default %(default)s)")
    parser.add_argument("--out", default=str(PROFILES), help="for profile: the folder of the figure and its numbers (default %(default)s)")
    parser.add_argument("--self-test", action="store_true", help="run the built-in tests and exit")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test()
    if args.command == "face":
        face()
    elif args.command in ("prepare", "profile"):
        if not args.name:
            parser.error("%s needs the name of a photograph" % args.command)
        if args.command == "prepare":
            if not args.work:
                parser.error("prepare needs --work")
            prepare(args.name, args.work, args.data)
        else:
            profile(args.name, args.data, args.out)
    else:
        parser.error("give a command or --self-test")
    return 0


if __name__ == "__main__":
    sys.exit(main())
