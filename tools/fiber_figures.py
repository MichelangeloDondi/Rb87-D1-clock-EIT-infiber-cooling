#!/usr/bin/env python3
"""Figures of the hollow-core fiber: its face, and the profiles of the 1064 nm light it guides.

    python tools/fiber_figures.py face               images/apparatus/fiber_face.pdf and .png
    python tools/fiber_figures.py prepare NAME --work DIR
                                                     images/apparatus/profiles/data/NAME.png and NAME.json
    python tools/fiber_figures.py profile NAME       images/apparatus/profiles/NAME.pdf, .png and NAME_widths.json
    python tools/fiber_figures.py --self-test

The face. Panel (a) is the cross section of the fiber published by its manufacturer, (b) a microscope image of the whole facet and
(c) a closer image of the core under oblique illumination. The scale of (a) and (b) comes from the cladding, whose radius is 158 um:
a circle fitted to its edge gives its radius in pixels. Both are shown at the same scale, over the same field, centered on the
cladding. The scale of (c) comes from the circle inscribed in the core, 49 um in diameter, and (c) is as tall as (a) and (b) together.

The guided light. prepare reads the analysis of one photograph from DIR: NAME.npz (the arrays original, defringed and valid, in
camera counts, the image freed of its interference fringes by the method ratio of tools/fringe_filter.py, and false at saturated or
painted pixels), NAME_mode.json (the scale, the vertex direction of the hexagonal core, the background and the center of the light),
NAME.json (the record of the fringe filter) and calib.json (the calibration of the scale). It writes a crop of +-40 um around the
center of the light as a 16-bit PNG, the counts times 100 clipped at 0, with 65535 at the pixels left out, and a JSON record.

profile reads only these two files. Two models are fitted by least squares to the image, background subtracted, on the pixels within
FIT_RADIUS_UM of the center that are not left out: a two-dimensional elliptical Gaussian, and a homogeneous flat mode filling the
hexagonal core, a uniform intensity inside the regular hexagon of inscribed radius R_INSCRIBED_UM whose vertices point along
vertex_deg, with a sharp edge and free center and amplitude. The fits use the image averaged over BIN x BIN pixel blocks. The figure shows the photograph with six cuts through
the center of the Gaussian, V1 to V3 through opposite vertices of the hexagon and S1 to S3 through the midpoints of opposite sides,
the residual of each model in percent of the peak, and the data and both models along the six cuts. The half-width h of a cut is half
the distance between its outermost crossings of 1/e^2 of its own maximum. For a hexagon the ratio hV/hS of the mean half-widths along
the two kinds of cut is 2/sqrt(3) = 1.155, and for a circle it is 1.

Angles are measured in the photograph, from its x axis (the columns, to the right) toward its y axis (the rows, downward). The
figures show the photographs as taken, with y pointing up on their axes.
"""
import argparse
import io
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np                                                                       # noqa: E402
from PIL import Image                                                                    # noqa: E402
from scipy import ndimage, optimize                                                      # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from core import style                                                                   # noqa: E402

APPARATUS = ROOT / "images" / "apparatus"
PROFILES = APPARATUS / "profiles"
DATA = PROFILES / "data"

# the face ---------------------------------------------------------------------------------------------------------------------------------
CLADDING_UM = 158.0              # radius of the cladding, half the 316 um diameter given by the manufacturer
CROSS_FILE = "fiber_cross_section.jpg"          # 561 x 555 pixels, RGB, M. Popenda (GLOphotonics)
CROSS_CENTER_PX = (280.88, 265.55)   # center (column, row) of a least-squares circle through the edge of the cladding, found along rays
CROSS_RADIUS_PX = 225.81             # radius of that circle, the 158 um of the cladding
WIDE_FILE = "fiber_facet_wide.jpg"              # 876 x 910 pixels, gray
WIDE_CENTER_PX = (437.81, 468.85)    # center (column, row) of a least-squares circle through the edge of the cladding, found along rays
WIDE_RADIUS_PX = 397.22              # radius of that circle, the 158 um of the cladding
CORE_FILE = "fiber_facet_core.jpg"              # 1024 x 1024 pixels, gray: the central columns of a 1280 x 1024 frame
CORE_COLUMN_OFFSET = 128             # the frame shifted by 128 columns matches the file to 1.2 counts rms (0.9993 correlation), by 127 or 129 to 3.4
CORE_SCALE_PX_PER_UM = 5.4524        # the circle inscribed in the core, through the six nearest apices of its contour, is 49 um across
CORE_CENTER_PX = (638.88 - CORE_COLUMN_OFFSET, 526.85)   # center of that circle, at (638.88, 526.85) in the frame
FACE_HALF_UM = 174.0             # half the field of (a) and (b): the largest square centered on the cladding inside both images
CORE_HALF_UM = 90.0              # half the field of (c), centered on the core

# the guided light -------------------------------------------------------------------------------------------------------------------------
CROP_HALF_UM = 40.0              # half the side of the stored crop, limited by the frame
COUNT_SCALE = 100.0              # the stored image is the counts times COUNT_SCALE
LEFT_OUT = 65535                 # the stored value of a pixel left out of every estimate: saturated, or painted by the camera software
R_INSCRIBED_UM = 24.5            # radius of the circle inscribed in the hexagonal core, (49 +- 1) um / 2 (manufacturer)
FIT_RADIUS_UM = 32.0             # the models are fitted, and their residuals measured, within this distance of the stored center
VIEW_HALF_UM = 36.0              # half the range of the axes of the images and of the cuts
BIN = 4                          # the fits use the image averaged over BIN x BIN pixel blocks
PEAK_SMOOTH_UM = 0.5             # the peak is the maximum of the image smoothed by a Gaussian of this width
BAND_UM = 0.5                    # each cut is the mean of parallel lines one pixel apart across this width
CAMERA = "Thorlabs CCD camera, 1280 x 1024 pixels, 8 bits (model not recorded)"
# the settings with which the photographs of this camera were freed of their fringes (tools/fringe_filter.py, find_lattice and
# ratio_notch): the envelope, the significance of a lattice point, the notch width, the floor of the envelope and the lattice hint
FRINGE_SETTINGS = dict(method="ratio", envelope_px=15.0, significance=5.0, notch_width_cycles_per_px=0.006, floor=0.02,
                       lattice_hint_cycles_per_px=[[0.0340, -0.0020], [0.0115, 0.0970]])
GAUSSIAN_COLOR, FLAT_COLOR = style.OKABE_ITO["orange"], style.OKABE_ITO["blue"]
GAUSSIAN_STYLE, FLAT_STYLE = style.DASHED, (0, (5.0, 1.6, 1.0, 1.6))
LEFT_OUT_COLOR = style.OKABE_ITO["yellow"]


# geometry ---------------------------------------------------------------------------------------------------------------------------------
def hexagon_distance(dx, dy, vertex_deg):
    """the largest projection of (dx, dy) on the three directions of the midpoints of the sides of a regular hexagon whose vertices point
    along vertex_deg (and every 60 degrees from it): a point lies inside the hexagon of inscribed radius r when this is below r"""
    t = np.radians(vertex_deg + 30.0 + 60.0 * np.arange(3))
    return np.max([np.abs(dx * np.cos(a) + dy * np.sin(a)) for a in t], axis=0)


def hexagon_mask(shape, center, r, vertex_deg):
    """the pixels whose centers lie inside the regular hexagon of inscribed radius r (pixels) centered at center (column, row)"""
    y, x = np.indices(shape, dtype=float)
    return hexagon_distance(x - center[0], y - center[1], vertex_deg) < r


def flat_image(shape, center, r, sigma, vertex_deg, amplitude=1.0, origin=(0.0, 0.0), step=1.0):
    """amplitude times a regular hexagon of inscribed radius r centered at center, its edge blurred by a Gaussian of width sigma, on a grid
    of shape pixels of the size step whose first pixel is centered at origin (all lengths in the same pixels). The hexagon is drawn with
    its edge pixels partly covered, then convolved with the Gaussian"""
    y, x = np.indices(shape, dtype=float)
    d = (hexagon_distance(origin[0] + step * x - center[0], origin[1] + step * y - center[1], vertex_deg) - r) / step
    cover = np.clip(0.5 - d, 0.0, 1.0)
    if sigma <= 0:
        return amplitude * cover
    return amplitude * ndimage.gaussian_filter(cover, sigma / step, mode="constant", truncate=5.0)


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


def prepare(name, work):
    """write the crop of the de-fringed photograph NAME and its record into DATA, from the analysis in the folder work"""
    work = Path(work)
    arrays = np.load(work / ("%s.npz" % name))
    mode = json.loads((work / ("%s_mode.json" % name)).read_text())
    record = json.loads((work / ("%s.json" % name)).read_text())
    calib = json.loads((work / "calib.json").read_text())["photos"][name]
    counts, valid = arrays["defringed"].astype(float), arrays["valid"].astype(bool)
    scale = float(mode["scale"])
    cx, cy = mode["center"]
    half = CROP_HALF_UM * scale
    c0, c1 = max(0, int(round(cx - half))), min(counts.shape[1], int(round(cx + half)) + 1)
    r0, r1 = max(0, int(round(cy - half))), min(counts.shape[0], int(round(cy + half)) + 1)
    DATA.mkdir(parents=True, exist_ok=True)
    Image.fromarray(encode(counts[r0:r1, c0:c1], valid[r0:r1, c0:c1])).save(DATA / ("%s.png" % name), optimize=True, compress_level=9)
    fringe = {k: v for k, v in record.get("fringe", {}).items() if v is not None}
    filt = dict(FRINGE_SETTINGS, program="tools/fringe_filter.py",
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
        "camera": CAMERA,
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
    (DATA / ("%s.json" % name)).write_text(json.dumps(info, indent=1) + "\n")
    print("wrote %s and %s: %d x %d pixels, %.4f pixels per um" % (DATA / ("%s.png" % name), DATA / ("%s.json" % name),
                                                                   c1 - c0, r1 - r0, scale))


# the fits ---------------------------------------------------------------------------------------------------------------------------------
def binned(image, valid, b):
    """the image averaged over b x b blocks, a block valid when all its pixels are, and the coordinates of the block centers (pixels)"""
    h, w = image.shape[0] // b, image.shape[1] // b
    mean = image[:h * b, :w * b].reshape(h, b, w, b).mean(axis=(1, 3))
    ok = valid[:h * b, :w * b].reshape(h, b, w, b).all(axis=(1, 3))
    y, x = np.indices((h, w), dtype=float)
    return mean, ok, b * x + 0.5 * (b - 1), b * y + 0.5 * (b - 1)


def fit_models(data, valid, center, scale, vertex_deg, b=BIN):
    """the Gaussian (amplitude, x0, y0, w1, w2, phi) and the flat mode filling the hexagonal core (amplitude, x0, y0, r, sigma, of which
    r = R_INSCRIBED_UM and sigma = 0, a sharp edge, are fixed) fitted by least squares to data
    (background subtracted) on the valid pixels within FIT_RADIUS_UM of center, lengths in pixels, w1 >= w2 and phi in (-90, 90]
    degrees, together with the peak"""
    mean, ok, xb, yb = binned(data, valid, b)
    region = ok & (np.hypot(xb - center[0], yb - center[1]) < FIT_RADIUS_UM * scale)
    z = mean[region]
    peak = image_peak(data, valid, center, scale)
    w0 = 20.0 * scale
    p0 = [peak, center[0], center[1], w0, 0.8 * w0, 0.3]
    g = optimize.least_squares(lambda p: gaussian_image(xb[region], yb[region], *p) - z, p0,
                               x_scale=[peak, 0.1 * w0, 0.1 * w0, 0.1 * w0, 0.1 * w0, 0.1], method="lm").x
    if g[3] < g[4]:
        g[3], g[4], g[5] = g[4], g[3], g[5] + 0.5 * np.pi
    g[5] = (g[5] + 0.5 * np.pi) % np.pi - 0.5 * np.pi
    g[3:5] = np.abs(g[3:5])
    origin = (xb[0, 0], yb[0, 0])

    r_core = R_INSCRIBED_UM * scale

    def flat(p):
        return flat_image(mean.shape, p[1:3], r_core, 0.0, vertex_deg, p[0], origin, b)[region] - z
    inner = np.hypot(xb - g[1], yb - g[2]) < 10.0 * scale
    q0 = [float(np.median(mean[inner & ok])), g[1], g[2]]
    lo = [0.0, g[1] - 10 * scale, g[2] - 10 * scale]
    hi = [10 * peak, g[1] + 10 * scale, g[2] + 10 * scale]
    f = optimize.least_squares(flat, q0, bounds=(lo, hi), x_scale=[peak, scale, scale], diff_step=1e-3).x
    return g, np.array([f[0], f[1], f[2], r_core, 0.0]), peak


def image_peak(data, valid, center, scale):
    """the maximum, within FIT_RADIUS_UM of center, of data smoothed by a Gaussian of PEAK_SMOOTH_UM over its valid pixels"""
    s = PEAK_SMOOTH_UM * scale
    num = ndimage.gaussian_filter(np.where(valid, data, 0.0), s)
    den = ndimage.gaussian_filter(valid.astype(float), s)
    y, x = np.indices(data.shape)
    inside = (np.hypot(x - center[0], y - center[1]) < FIT_RADIUS_UM * scale) & (den > 0.5)
    return float(np.max(num[inside] / den[inside]))


def model_images(shape, g, f, vertex_deg):
    """the two fitted models on every pixel of the crop"""
    y, x = np.indices(shape, dtype=float)
    return gaussian_image(x, y, *g), flat_image(shape, f[1:3], f[3], f[4], vertex_deg, f[0])


CUTS = [("V%d" % (k + 1), 60.0 * k) for k in range(3)] + [("S%d" % (k + 1), 30.0 + 60.0 * k) for k in range(3)]


def analyze(name):
    """the fits, the cuts and the widths of the stored photograph NAME"""
    info = json.loads((DATA / ("%s.json" % name)).read_text())
    counts, valid = decode(Image.open(DATA / ("%s.png" % name)))
    data = counts - info["background_counts"]
    scale, vertex = info["px_per_um"], info["vertex_deg"]
    g, f, peak = fit_models(data, valid, info["center_px"], scale, vertex)
    gauss, flat = model_images(data.shape, g, f, vertex)
    y, x = np.indices(data.shape)
    region = valid & (np.hypot(x - info["center_px"][0], y - info["center_px"][1]) < FIT_RADIUS_UM * scale)
    rms = {k: float(100.0 * np.sqrt(np.mean((data - m)[region] ** 2)) / peak) for k, m in (("gaussian", gauss), ("flat", flat))}
    center = (g[1], g[2])
    band = int(round(0.5 * BAND_UM * scale))
    cuts = []
    for label, offset in CUTS:
        theta = vertex + offset
        s, v, good = cut(data, valid, center, theta, VIEW_HALF_UM * scale, band)
        s, vg, _ = cut(gauss, np.ones(data.shape, bool), center, theta, VIEW_HALF_UM * scale, band)
        s, vf, _ = cut(flat, np.ones(data.shape, bool), center, theta, VIEW_HALF_UM * scale, band)
        v = np.where(good, v, np.nan)
        cuts.append(dict(label=label, theta_deg=float(theta), s_um=s / scale, data=v / peak, gaussian=vg / peak, flat=vf / peak,
                         h_um=half_width(s, v) / scale, h_gaussian_um=half_width(s, vg) / scale, h_flat_um=half_width(s, vf) / scale))
    return dict(info=info, data=data, valid=valid, scale=scale, vertex=vertex, g=g, f=f, peak=peak, gauss=gauss, flat=flat, rms=rms,
                center=center, cuts=cuts)


def widths_record(name, a):
    """the numbers of the figure of NAME, written beside it"""
    def mean(key, kind):
        return float(np.mean([c[key] for c in a["cuts"] if c["label"][0] == kind]))
    hv, hs = mean("h_um", "V"), mean("h_um", "S")
    g, f, s = a["g"], a["f"], a["scale"]
    return {
        "photograph": a["info"]["photograph"],
        "definitions": {
            "h": "half the distance between the outermost crossings of 1/e^2 of the maximum of a cut, the background subtracted",
            "cuts": "V1 to V3 through opposite vertices of the hexagon, S1 to S3 through the midpoints of opposite sides, through the "
                    "center of the Gaussian model, theta_deg from the x axis of the photograph toward its y axis (rows, downward)",
            "peak": "maximum of the photograph, background subtracted, smoothed by a Gaussian of %g um" % PEAK_SMOOTH_UM,
            "rms_residual_percent_of_peak": "rms of the photograph minus the model over the pixels within %g um of the center that are "
                                            "not left out" % FIT_RADIUS_UM,
            "scale": "every length carries the relative uncertainty of the scale, %.1f percent"
                     % (100.0 * a["info"]["px_per_um_relative_uncertainty"]),
        },
        "cuts": {c["label"]: {"theta_deg": round(c["theta_deg"], 3), "h_um": round(c["h_um"], 3),
                              "h_gaussian_um": round(c["h_gaussian_um"], 3), "h_flat_um": round(c["h_flat_um"], 3)} for c in a["cuts"]},
        "hV_um": round(hv, 3),
        "hS_um": round(hs, 3),
        "hV_over_hS": round(hv / hs, 4),
        "hV_over_hS_gaussian": round(mean("h_gaussian_um", "V") / mean("h_gaussian_um", "S"), 4),
        "hV_over_hS_flat": round(mean("h_flat_um", "V") / mean("h_flat_um", "S"), 4),
        "hexagon_ratio": round(2.0 / np.sqrt(3.0), 4),
        "gaussian": {"w1_um": round(g[3] / s, 3), "w2_um": round(g[4] / s, 3), "w1_direction_deg": round(float(np.degrees(g[5])), 2),
                     "geometric_mean_um": round(float(np.sqrt(g[3] * g[4])) / s, 3)},
        "flat": {"inscribed_radius_um": round(f[3] / s, 3), "sigma_um": round(f[4] / s, 3),
                 "center_from_gaussian_um": [round((f[1] - g[1]) / s, 3), round((f[2] - g[2]) / s, 3)]},
        "rms_residual_percent_of_peak": {k: round(v, 3) for k, v in a["rms"].items()},
        "peak_counts": round(a["peak"], 3),
    }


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
    cross = np.asarray(Image.open(APPARATUS / CROSS_FILE).convert("RGB"))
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
    s_cross, s_wide = CROSS_RADIUS_PX / CLADDING_UM, WIDE_RADIUS_PX / CLADDING_UM
    show(ax_a, cross, CROSS_CENTER_PX, s_cross, FACE_HALF_UM)
    show(ax_b, wide, WIDE_CENTER_PX, s_wide, FACE_HALF_UM, cmap="gray", vmin=0, vmax=255)
    show(ax_c, core, CORE_CENTER_PX, CORE_SCALE_PX_PER_UM, CORE_HALF_UM, cmap="gray", vmin=0, vmax=255)
    bar = (-0.954 * FACE_HALF_UM, 0.92 * FACE_HALF_UM)
    scale_bar(ax_a, cross, CROSS_CENTER_PX, s_cross, 100.0, *bar)
    scale_bar(ax_b, wide, WIDE_CENTER_PX, s_wide, 100.0, *bar)
    scale_bar(ax_c, core, CORE_CENTER_PX, CORE_SCALE_PX_PER_UM, 20.0, -0.93 * CORE_HALF_UM, 0.9 * CORE_HALF_UM)
    ax_a.text(1.0, -0.012, "M. Popenda, GLOphotonics", transform=ax_a.transAxes, ha="right", va="top", fontsize=style.TEXT_MIN_PT,
              color=style.MUTED)
    for ax, letter in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c")):
        frameless(ax)
        style.panel(ax, letter, x=-0.02 if ax is not ax_c else -0.008)
    stem = APPARATUS / "fiber_face"
    style.save(fig, str(stem))
    print("wrote %s.pdf and %s.png" % (stem, stem))


def nice_limit(x):
    """the smallest of 5, 10, 15, 20, 25, 30, 40, 50, 60, 80 and 100 at or above x"""
    return next((v for v in (5, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100) if v >= x), 100)


def profile(name):
    """the figure of the guided light in the photograph NAME, and its numbers"""
    import matplotlib.colors
    import matplotlib.patheffects as pe
    from matplotlib.lines import Line2D
    a = analyze(name)
    scale, center, data, valid, peak = a["scale"], a["center"], a["data"], a["valid"], a["peak"]
    record = widths_record(name, a)
    width = style.WIDTH_CM["two"]
    left, p, gap, cbar_gap, cbar_w = 1.25, 4.6, 0.5, 0.25, 0.25
    q, qh, row_gap = (width - left - 2 * gap - 0.1) / 3.0, 3.3, 0.5
    bottom, xlab, top, legend_band, letter_band = 0.95, 0.95, 0.75, 0.5, 0.4
    y3 = bottom
    y2 = y3 + qh + row_gap
    y1 = y2 + qh + letter_band + legend_band + xlab
    height = y1 + p + top
    fig, ax0 = style.figure("two", height_cm=height)
    ax0.remove()

    def axes(x, y, w, h, **kw):
        return fig.add_axes([x / width, y / height, w / width, h / height], **kw)
    img_axes = [axes(left + k * (p + gap), y1, p, p) for k in range(3)]
    cax = axes(left + 3 * p + 2 * gap + cbar_gap, y1, cbar_w, p)
    cax.set_label("<colorbar>")
    cut_axes = [axes(left + k * (q + gap), y, q, qh) for y in (y2, y3) for k in range(3)]

    # row 1: the photograph and the residuals
    norm_photo = np.where(valid, data / peak, np.nan)
    gray = matplotlib.colormaps["gray"].with_extremes(bad=LEFT_OUT_COLOR)
    show(img_axes[0], norm_photo, center, scale, VIEW_HALF_UM, cmap=gray, vmin=0.0, vmax=1.0)
    res = [np.where(valid, 100.0 * (data - m) / peak, np.nan) for m in (a["gauss"], a["flat"])]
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
    titles = ("de-fringed photograph", "residual of the Gaussian model", "residual of the flat mode")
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
    # the cuts on the photograph: their direction in the axes, y up, is the angle in the photograph mirrored
    outline = [pe.withStroke(linewidth=2.0, foreground="black")]
    reach = 0.8 * VIEW_HALF_UM                    # the lines reach past the vertices of the core, 28.3 um from its center
    for c in a["cuts"]:
        t = np.radians(c["theta_deg"])
        u = np.array([np.cos(t), -np.sin(t)])
        ls = "-" if c["label"][0] == "V" else (0, (3.0, 1.8))
        img_axes[0].plot([-reach * u[0], reach * u[0]], [-reach * u[1], reach * u[1]], color="white", lw=0.8, ls=ls,
                         dash_capstyle="butt", path_effects=outline)
        img_axes[0].text(*(0.915 * VIEW_HALF_UM * u), c["label"], color="white", fontsize=style.TICK_PT, ha="center", va="center",
                         path_effects=[pe.withStroke(linewidth=1.8, foreground="black")])

    # rows 2 and 3: the cuts
    for k, (ax, c) in enumerate(zip(cut_axes, a["cuts"])):
        ax.plot(c["s_um"], c["data"], color=style.INK, lw=0.7, label="photograph")
        ax.plot(c["s_um"], c["gaussian"], color=GAUSSIAN_COLOR, ls=GAUSSIAN_STYLE, lw=style.DATA_PT, label="Gaussian model")
        ax.plot(c["s_um"], c["flat"], color=FLAT_COLOR, ls=FLAT_STYLE, lw=style.DATA_PT, label="flat mode filling the core")
        ax.set_xlim(-VIEW_HALF_UM, VIEW_HALF_UM)
        ax.set_ylim(-0.05, 1.36)
        ax.set_xticks(np.arange(-30, 31, 10))
        ax.set_yticks([0.0, 0.5, 1.0])
        ax.text(0.03, 0.97, c["label"], transform=ax.transAxes, ha="left", va="top", fontsize=style.LABEL_PT)
        ax.text(0.97, 0.97, "h = %.1f µm" % c["h_um"], transform=ax.transAxes, ha="right", va="top", fontsize=style.TICK_PT)
        if k % 3 == 0:
            ax.set_ylabel("intensity / peak")
        else:
            ax.tick_params(labelleft=False)
        if k < 3:
            ax.tick_params(labelbottom=False)
        else:
            ax.set_xlabel("position along the cut (µm)")
        style.panel(ax, "defghi"[k])
    handles = [Line2D([], [], color=style.INK, lw=0.7), Line2D([], [], color=GAUSSIAN_COLOR, ls=GAUSSIAN_STYLE, lw=style.DATA_PT),
               Line2D([], [], color=FLAT_COLOR, ls=FLAT_STYLE, lw=style.DATA_PT)]
    fig.legend(handles, ["photograph, de-fringed", "Gaussian model", "flat mode filling the core"], ncol=3, loc="center",
               bbox_to_anchor=(0.5, (y2 + qh + letter_band + 0.5 * legend_band) / height), handlelength=3.2, columnspacing=2.5)
    clear_of_data(fig, cut_axes)
    PROFILES.mkdir(parents=True, exist_ok=True)
    stem = PROFILES / name
    style.save(fig, str(stem))
    (PROFILES / ("%s_widths.json" % name)).write_text(json.dumps(record, indent=1) + "\n")
    print("wrote %s.pdf, %s.png and %s" % (stem, stem, PROFILES / ("%s_widths.json" % name)))
    print("hV/hS %.3f (Gaussian %.3f, flat %.3f), hV %.2f um, hS %.2f um, Gaussian radii %.2f and %.2f um with rms %.1f %%, flat r %.2f um, "
          "sigma %.2f um, rms %.1f %%" % (record["hV_over_hS"], record["hV_over_hS_gaussian"], record["hV_over_hS_flat"], record["hV_um"],
                                          record["hS_um"], record["gaussian"]["w1_um"], record["gaussian"]["w2_um"],
                                          record["rms_residual_percent_of_peak"]["gaussian"], record["flat"]["inscribed_radius_um"],
                                          record["flat"]["sigma_um"], record["rms_residual_percent_of_peak"]["flat"]))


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
    """the geometry on synthetic images, the stored format, the fits on synthetic modes, and the cladding radii of the face"""
    results = []
    vertex, r = 26.4, 80.0
    shape, c = (401, 401), (200.3, 199.7)
    mask = hexagon_mask(shape, c, r, vertex)
    area = mask.sum() / (2.0 * np.sqrt(3.0) * r ** 2) - 1.0
    tv, ts = np.radians(vertex), np.radians(vertex + 30.0)
    rc = r / np.cos(np.pi / 6)

    def inside(d, t):
        return bool(hexagon_distance(d * np.cos(t), d * np.sin(t), vertex) < r)
    edges = inside(0.99 * rc, tv) and not inside(1.01 * rc, tv) and inside(0.99 * r, ts) and not inside(1.01 * r, ts) \
        and inside(1.1 * r, tv) and not inside(1.1 * r, ts)
    results.append((abs(area) < 0.005 and edges, "the regular hexagon of inscribed radius 80 pixels covers %.4f of 2 sqrt(3) r^2, its "
                    "vertices lie at r / cos 30 along %.1f degrees and its sides at r along %.1f degrees" % (1 + area, vertex, vertex + 30)))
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
    scale = 4.0
    n = int(2 * CROP_HALF_UM * scale) + 1
    cen = (0.5 * n + 0.7, 0.5 * n - 1.3)
    truth = dict(amplitude=150.0, r=R_INSCRIBED_UM * scale, sigma=0.0)
    rng = np.random.default_rng(5)
    flat = flat_image((n, n), cen, truth["r"], truth["sigma"], vertex, truth["amplitude"]) + rng.normal(0.0, 2.0, (n, n))
    valid = np.ones((n, n), bool)
    valid[150:154, 160:166] = False
    gf, ff, _ = fit_models(flat, valid, (0.5 * n, 0.5 * n), scale, vertex)
    results.append((np.hypot(ff[1] - cen[0], ff[2] - cen[1]) < 0.5 and abs(ff[0] / truth["amplitude"] - 1) < 0.01,
                    "the flat mode filling the hexagonal core, fitted to a noisy synthetic one, returns its amplitude %.1f (150) and its "
                    "center within %.2f pixels" % (ff[0], np.hypot(ff[1] - cen[0], ff[2] - cen[1]))))
    yy, xx = np.indices((n, n), dtype=float)
    gtrue = (120.0, cen[0], cen[1], 22.0 * scale, 16.0 * scale, np.radians(35.0))
    gimg = gaussian_image(xx, yy, *gtrue) + rng.normal(0.0, 2.0, (n, n))
    gg, _, _ = fit_models(gimg, valid, (0.5 * n, 0.5 * n), scale, vertex)
    results.append((abs(gg[3] / gtrue[3] - 1) < 0.003 and abs(gg[4] / gtrue[4] - 1) < 0.003 and abs(np.degrees(gg[5]) - 35.0) < 0.5,
                    "the Gaussian model fitted to a noisy synthetic one returns its radii %.2f and %.2f um (22 and 16) along %.1f degrees "
                    "(35)" % (gg[3] / scale, gg[4] / scale, np.degrees(gg[5]))))
    sharp = ndimage.gaussian_filter(mask.astype(float), 0.5)
    hv, hs = (np.mean([half_width(*cut(sharp, np.ones(shape, bool), c, vertex + o, 130.0)[:2]) for o in offsets])
              for offsets in ((0, 60, 120), (30, 90, 150)))
    results.append((abs(hv / hs / (2 / np.sqrt(3)) - 1) < 0.01, "a sharp hexagon gives hV/hS = %.4f (2/sqrt(3) = %.4f)"
                    % (hv / hs, 2 / np.sqrt(3))))
    disk = (np.hypot(*(np.indices((300, 320)) - np.array([151.4, 160.2])[:, None, None])) < 97.0) * 200.0 + 20.0
    edge = steepest_edge(ndimage.gaussian_filter(disk, 1.5), (160.2, 151.4), 30.0)
    results.append((abs(edge / 97.0 - 1) < 0.01, "the steepest radial edge of a synthetic disk of radius 97 pixels is found at %.1f" % edge))
    for label, path, center, radius, rgb in (("the manufacturer's cross section", CROSS_FILE, CROSS_CENTER_PX, CROSS_RADIUS_PX, True),
                                             ("the image of the whole facet", WIDE_FILE, WIDE_CENTER_PX, WIDE_RADIUS_PX, False)):
        img = np.asarray(Image.open(APPARATUS / path).convert("L"), float)
        # beyond the kagome region (64 um of 158), whose edge is the steepest in the cross section
        edge = steepest_edge(img, center, 0.6 * radius)
        results.append((abs(edge / radius - 1) < 0.02, "in %s the stated cladding radius %.2f pixels lies on the steepest radial edge "
                        "beyond 0.6 of it, at %.1f pixels (%+.2f percent)" % (label, radius, edge, 100 * (edge / radius - 1))))
    for ok, text in results:
        print(("PASS " if ok else "FAIL ") + text)
    return 0 if all(ok for ok, _ in results) else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", nargs="?", choices=["face", "prepare", "profile"], help="the figure or the data to write")
    parser.add_argument("name", nargs="?", help="the photograph of the guided light, for prepare and profile")
    parser.add_argument("--work", help="for prepare: the folder of the analysis of the photographs")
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
            prepare(args.name, args.work)
        else:
            profile(args.name)
    else:
        parser.error("give a command or --self-test")
    return 0


if __name__ == "__main__":
    sys.exit(main())
