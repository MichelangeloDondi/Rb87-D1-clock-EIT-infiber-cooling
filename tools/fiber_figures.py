#!/usr/bin/env python3
"""Figures of the hollow-core fiber: its face, and the profiles of the 1064 nm light it guides.

    python tools/fiber_figures.py face               images/apparatus/fiber_face.pdf and .png
    python tools/fiber_figures.py test-fiber         images/apparatus/test_fiber_core_flir.png, its record
                                                     unfiltered/test_fiber_core_flir_processing.json and its figure
                                                     test_fiber_core_flir_figure.pdf and .png
    python tools/fiber_figures.py prepare NAME --work DIR [--data DIR]
                                                     images/apparatus/profiles/data/NAME.png and NAME.json
    python tools/fiber_figures.py profile NAME [--data DIR] [--out DIR]
                                                     images/apparatus/profiles/NAME.pdf and .png, NAME_3d.pdf and .png,
                                                     and NAME_widths.json
    python tools/fiber_figures.py --self-test

Every scale of a photograph, in pixels per micrometer, and every center comes from images/apparatus/calibration.json, which states how
each was measured.

The face. Panel (a) is the 1064 nm light guided in the core, with the kagome region lit around it, in the false colors of the camera and
freed of its interference fringes, (b) the core of the test fiber photographed with the FLIR camera, processed as by test-fiber (below)
up to the stretch, over the widest crop centered on the core in x and the full height of the frame, in the perceptually uniform color map
FACE_CMAP through a tone curve of power FACE_TONE_POWER between the FACE_TONE_PERCENTILES of the crop, with its color bar in camera counts,
and (c) a closer image of the core under oblique illumination. The scale of (a) is that of the photograph of which it is a crop, and the
scales of (b) and (c) come from the circle through the six nearest apices of the core contour, 49 um in diameter. Each panel has its own
scale bar, and (c) is as tall as (a) and (b) with its color bar. The camera palette of (a) suits (b) poorly: every level of (b) lies above
its gray part, so that its bands of color would make the dark kagome cells red and yellow and the walls and the guided light green.

The test fiber. test-fiber processes unfiltered/test_fiber_core_flir.png, a photograph of the face of the test fiber taken with the
FLIR camera: the 1064 nm light guided in the core, and the kagome region lit by an LED whose light reaches the face at 20 degrees. Four
steps, each recorded with its numbers in unfiltered/test_fiber_core_flir_processing.json:
  1. The grid of fringes of the camera is removed by the method local of tools/fringe_filter.py within the disk of FLIR_REGION_FRACTION
     times the inscribed radius of the core, where the coherent light is, with the settings of CAMERAS: at the wave vectors that stand out
     of the spectrum of the disk, then in further passes, at most FLIR_PASSES, at whatever still stands out by FLIR_RESIDUAL_SIGNIFICANCE
     within four band widths of a wave vector already removed, the part of a fringe that a drift of its amplitude or phase across the core
     broadened, until nothing does. The record gives the significance of every wave vector in the disk before and after, and away from
     the core and from the edges of the frame, where none stands out of the noise: the light of the LED carries no fringes, so the walls
     and the cells outside the disk are left as they were.
  2. The noise is reduced by a bilateral filter of 2 sqrt(counts), in which the shot noise of the camera is nearly the same at every
     level: each pixel becomes the mean of the pixels within DENOISE_RADIUS_PX, weighted by a Gaussian of DENOISE_SPACE_PX in distance and
     of DENOISE_RANGE times the noise in level, so that it averages the noise where the image is flat and leaves the walls and the rings
     of the dust specks. The record gives the noise before and after and the contrast of four dust rings (DUST_RINGS_PX).
  3. The uneven illumination by the LED is divided out: a plane, a + b x + c y, is fitted by least squares to the logarithm of the
     image smoothed by a Gaussian of ILLUMINATION_SMOOTH_PX pixels, over the pixels beyond ILLUMINATION_OUTSIDE times the inscribed radius,
     lit by the LED alone, and the image is divided by its exponential, which is 1 at the center of the core. The record gives how evenly
     the walls are lit before and after (wall_spread).
  4. A linear contrast stretch maps the STRETCH_PERCENTILES of the result to 0 and 255.
Nothing else changes a pixel: the dust specks and the rings they draw and the scratches stay. The figure shows the photograph as recorded
and as processed, with scale bars.

The guided light. prepare reads the analysis of one photograph from DIR: NAME.npz (the arrays original, defringed and valid, in camera
counts, the image freed of its interference fringes by the method local of tools/fringe_filter.py, and false at saturated or painted
pixels), NAME_mode.json (the scale, the vertex direction of the hexagonal core, the background and the center of the light), NAME.json
(the record of the fringe filter) and calib.json (the calibration of the scale). It writes a crop of +-40 um around the center of the
light as a 16-bit PNG, the counts times 100 clipped at 0, with 65535 at the pixels left out, and a JSON record.

profile reads only these two files. Three models are fitted by least squares to the image, background subtracted, averaged over blocks of
about BIN_UM, on the blocks within FIT_RADIUS_UM of the center that hold no pixel left out:
  - a two-dimensional elliptical Gaussian: amplitude, center, two 1/e^2 radii and the direction of the first,
  - the rounded logistic hexagon, a flat top on a regular hexagon with rounded corners whose edge falls as a logistic function:
    I = H / (1 + exp((d - r0) / s)), d the inscribed radius of the rounded regular hexagon through the point, whose corners are circular
    arcs of kappa times its inscribed radius (rounded_hexagon_distance). Every line of constant intensity is the same rounded hexagon,
    scaled: of inscribed radius r0 and corner radius rho = kappa r0 at half of H, of inscribed radius r0 - s ln 9 at 90 percent and
    r0 + s ln 9 at 10 percent. kappa = 0 gives the regular hexagon with sharp corners and kappa = 1 a disk. Free are the center, H, r0,
    the edge width s, the direction theta of one vertex and kappa. The fit starts from the fit with sharp corners and from the roundings
    KAPPA_STARTS, and keeps the best,
  - the same model with sharp corners, kappa = 0, for comparison. Its fit starts from the vertex direction of the core, and from 20
    degrees on either side of it, and keeps the best of the three.
The uncertainty of every parameter is its jackknife standard error over JACKKNIFE_SECTORS equal sectors of angle around the center, each
left out in turn, which measures how consistently the sides of the photograph determine it; the uncertainty of the scale comes on top. The
correlations of the parameters of the rounded logistic hexagon come from the Jacobian of its fit. The figure shows the photograph with the
rounded hexagons at 90 and 10 percent of H and with six cuts through the center of the rounded logistic hexagon, V1 to V3 through opposite
vertices of its hexagons and S1 to S3 through the midpoints of opposite sides, the residual of the Gaussian and of the rounded logistic
hexagon in percent of the peak, and the data, the sections of both models and both residuals along the six cuts. The half-width h of a cut
is half the distance between its outermost crossings of 1/e^2 of its own maximum. For a hexagon the ratio hV/hS of the mean half-widths
along the two kinds of cut is 2/sqrt(3) = 1.155, and for a circle it is 1. A second figure, NAME_3d, shows the shape at a glance in seven
panels, all centered on the center of the rounded logistic hexagon: (a) the photograph in two dimensions, in the false colors in which
the camera saved it (CAMERA_PALETTE, one color per count, gray to 15 counts and in bands of color above), with its color bar in units of
the peak, (b) the lines of the photograph and of both models at LEVELS of the peak, both maps over +-SURFACE_RADIUS_UM or less, so that
they lie within the photograph (map_half_width), (c) the photograph, its intensity averaged over blocks of SURFACE_BIN_UM, as a surface
over a disk of radius SURFACE_RADIUS_UM, cut where the frame of the photograph is nearer, in the colors of (a), (d) and (e) the Gaussian and the rounded logistic
hexagon as surfaces in the colors of their lines, orange and blue, and (f) and (g) the photograph minus each of them as a surface, both on
one height and color scale, in a diverging color map with its color bar. A light from the front left of the viewer shades every surface: a
face that slopes toward it is lightened toward white and one that slopes away is darkened, by SHADE (RESIDUAL_SHADE for the residuals)
times the change of its Lambertian reflectance from that of a level face, so that a level face keeps its color.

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
import matplotlib.colors                                                                 # noqa: E402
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
    return json.loads(CALIBRATION.read_text(encoding="utf-8"))


# the face ---------------------------------------------------------------------------------------------------------------------------------
MODE_FILE = "guided_mode_in_core.png"            # (a), the guided light with the kagome region lit, de-fringed, in false colors
CORE_FILE = "fiber_facet_core.jpg"               # (c), the core under oblique illumination
WIDE_FILE = "fiber_facet_wide.jpg"               # the whole facet, under my microscope, whose calibration the self-test checks
CORE_HALF_UM = 90.0              # half the field of (c), centered on the core
FACE_CMAP = "inferno"            # (b) in a perceptually uniform color map, dark at zero and bright at the top, with its color bar in counts,
FACE_TONE_POWER = 0.75           # through a tone curve of this power, which lifts the dark kagome cells and keeps the guided light and the walls
FACE_TONE_PERCENTILES = (0.5, 99.9)   # apart, between these percentiles of the crop

# the test fiber, photographed with the FLIR camera ------------------------------------------------------------------------------------------
FLIR_FILE = "test_fiber_core_flir.png"           # the processed photograph, and in unfiltered/ the photograph as recorded
FLIR_REGION_FRACTION = 0.92      # the fringes are sought and removed within this fraction of the inscribed radius of the core
FLIR_PASSES = 6                  # after the first pass of the fringe filter, at most this many passes, each removing what still stands out of
FLIR_RESIDUAL_SIGNIFICANCE = 5.0 # the spectrum by this factor within four band widths of a wave vector already removed, until nothing does.
                                 # Below 5 the passes take the edge of the guided light, along whose normal the spectrum of the ratio of the
                                 # image to its envelope is strong, for a fringe, and darken a band along it
FLIR_EDGE_PX = 50                # the significance of the fringes away from the core is measured this far from the edges of the frame, where
                                 # the walls cut by the frame put power at every frequency
ILLUMINATION_SMOOTH_PX = 12.0    # the image is smoothed by a Gaussian of this many pixels before the illumination is fitted
ILLUMINATION_OUTSIDE = 1.08      # beyond this many inscribed radii of the core the face is lit by the LED alone
STRETCH_PERCENTILES = (0.5, 99.9)   # the levels of the processed image that the contrast stretch maps to 0 and 255
DENOISE_RADIUS_PX = 2            # the noise is reduced by a bilateral filter over the pixels within this distance in x and in y,
DENOISE_SPACE_PX = 0.7           # weighted by a Gaussian of this width in distance
DENOISE_RANGE = 1.5              # and by a Gaussian of this many times the noise in level, in the square root of the counts, where the shot
                                 # noise of the camera is nearly the same at every level
WALL_TILE_PX, WALL_TILE_MIN, WALL_TILES_OUTSIDE = 90, 1500, 1.3   # the squares, the pixels and the radius over which the record measures
                                 # how evenly the walls are lit, before and after the illumination is divided out
DUST_RINGS_PX = ((261, 248), (353, 232), (283, 304), (329, 348))   # four rings of dust specks inside the core (column, row), whose
                                 # contrast the record compares before and after the reduction of the noise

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
KAPPA_STARTS = (0.2, 0.5, 0.8)   # the starts of the rounding of the corners of the rounded logistic hexagon, in units of the inscribed radius
JACKKNIFE_SECTORS = 12           # the uncertainty of each fitted parameter is the jackknife spread over this many equal sectors around the
                                 # center, each left out in turn
SURFACE_BIN_UM = 1.0             # the surfaces of the three-dimensional figure are sampled about this far apart, the photograph averaged
                                 # over square blocks of about this side
SURFACE_RADIUS_UM = 28.0         # and span a disk of this radius around the center of the logistic hexagon, cut by the frame of the
                                 # photograph
LEVELS = (0.1, 0.5, 0.9)         # the lines of constant intensity of panel (b) of the three-dimensional figure, in units of the peak
SQRT3 = np.sqrt(3.0)
# the cameras: their description, and the settings with which their photographs were freed of their fringes by the method local of
# tools/fringe_filter.py (local_filter): the envelope, the significance of a lattice point and of a peak of the second pass, that of a
# free peak, the band width, the floor of the envelope, the protection of the scene, the refinements and the lattice hint, in cycles per
# pixel. The fringes of the FLIR camera are three wave vectors that do not form a lattice of two generators: they are found as free
# peaks within the core, lit by the coherent light (FLIR_REGION_FRACTION)
CAMERAS = {
    "manta": dict(description="Allied Vision Manta G-419 NIR camera, frames of 1280 x 1024 pixels, 8 bits, automatic gain and exposure off",
                     fringe=dict(method="local", envelope_px=15.0, significance=5.0, free_significance=10.0,
                                 band_width_cycles_per_px=0.008, floor=0.02, protect=1.5, refine=2,
                                 lattice_hint_cycles_per_px=[[0.0340, -0.0020], [0.0115, 0.0970]])),
    "flir": dict(description="FLIR Blackfly S camera, 720 x 540 pixels, 8 bits",
                 fringe=dict(method="local", envelope_px=20.0, significance=5.0, free_significance=5.5, band_width_cycles_per_px=0.006,
                             floor=0.02, protect=1.5, refine=2, lattice_hint_cycles_per_px=None)),
}
GAUSSIAN_COLOR, HEXAGON_COLOR = style.OKABE_ITO["orange"], style.OKABE_ITO["blue"]
GAUSSIAN_STYLE, HEXAGON_STYLE = style.DASHED, (0, (5.0, 1.6, 1.0, 1.6))
LEFT_OUT_COLOR = style.OKABE_ITO["yellow"]
CAMERA_PALETTE = ROOT / "tools" / "camera_palette.txt"   # the false colors in which the camera saved the photographs of the guided light,
                                 # one RGB triple per count from 0 to 255, gray to 15 counts and in bands of color above: the colors of
                                 # the photograph in the three-dimensional figure
SHADE = 1.2                      # the shading changes a face by SHADE times the change of its Lambertian reflectance from that of a level
                                 # face: toward white where it grows, toward black where it falls, so that a level face keeps its color
LIGHT_DEG = (45.0, -15.0)        # the elevation and the azimuth of the light, in front of the viewer and to the left
BOX_ASPECT = (1.0, 1.0, 0.8)     # the box of each panel of the three-dimensional figure, x, y and intensity
VIEW_DEG = (32.0, -60.0)         # and the elevation and the azimuth from which it is seen, which show the top and the edges together
RESIDUAL_CMAP = "RdBu_r"         # the diverging color map of the residuals, red where the photograph lies above the model, blue below
LEFT_OUT_COLOR_3D = "white"      # a pixel left out, in the photograph of the three-dimensional figure (none in the two photographs shown)
FIG3D_HEIGHT_CM = 18.6           # the height of the three-dimensional figure, and its layout in cm from its lower left corner: the side of
                                 # the two maps of the first row, their left edges, the gap and the width of the color bar of the first, the
                                 # left edge of the legend, the box of each surface (larger than the surface it holds), its zoom, the left
                                 # edges of the three columns of boxes, the lower edges of the two rows of boxes, and the color bar of the
                                 # residuals (left, bottom, width, height)
FIG3D_LAYOUT = dict(side=4.5, row1_y=13.0, a_x=1.15, cbar_gap=0.15, cbar_w=0.2, b_x=8.45, legend_x=13.2, box_w=7.0, box_h=5.4,
                    zoom=1.15, box_x=(-0.9, 5.0, 10.9), box_y=(6.5, 0.2), res_cbar=(4.4, 1.2, 0.2, 3.6))
RESIDUAL_SHADE = 0.5             # the shading of the surfaces of the residuals, weaker than SHADE so that their colors read on the color bar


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


def rounded_hexagon_distance(dx, dy, vertex_deg, kappa=0.0):
    """the inscribed radius r of the rounded regular hexagon through (dx, dy) whose vertices point along vertex_deg (and every 60 degrees
    from it) and whose corners are circular arcs of radius kappa r: the regular hexagon of inscribed radius (1 - kappa) r widened by
    kappa r, whose sides lie on those of the regular hexagon of inscribed radius r. Every rounded hexagon of the family is the same shape
    scaled, so r is a norm of (dx, dy): kappa = 0 gives hexagon_distance, kappa = 1 the distance from the center. In the sector between a
    vertex direction and the normal of the next side, at (x, y) from the center along and across the vertex direction with
    0 <= y <= x tan 30, the side gives r = x sqrt(3)/2 + y/2 where y >= kappa r/2, and the arc of the corner, centered at beta r along the
    vertex direction, beta = 2 (1 - kappa)/sqrt(3), gives r = (x^2 + y^2) / (beta x + sqrt(kappa^2 (x^2 + y^2) - beta^2 y^2)) elsewhere"""
    t = np.radians(vertex_deg)
    u = dx * np.cos(t) + dy * np.sin(t)
    v = -dx * np.sin(t) + dy * np.cos(t)
    r = np.hypot(u, v)
    a = np.abs((np.arctan2(v, u) + np.pi / 6.0) % (np.pi / 3.0) - np.pi / 6.0)
    x, y = r * np.cos(a), r * np.sin(a)
    side = 0.5 * SQRT3 * x + 0.5 * y
    if kappa <= 0.0:
        return side
    beta = 2.0 * (1.0 - kappa) / SQRT3
    corner = r * r / np.maximum(beta * x + np.sqrt(np.maximum((kappa * r) ** 2 - (beta * y) ** 2, 0.0)), 1e-300)
    return np.where(y < 0.5 * kappa * side, corner, side)


def rounded_hexagon_vertices(r, kappa, theta_deg, n=31):
    """points along the rounded regular hexagon of inscribed radius r and corners of radius kappa r, one vertex along theta_deg, centered
    at the origin, in the photograph's axes, the first point repeated at the end: n points on the arc of each corner, joined by the sides"""
    if kappa <= 0.0:
        return hexagon_vertices(2.0 * r / SQRT3, theta_deg)
    xs, ys = [], []
    for j in range(6):
        t = np.radians(theta_deg + 60.0 * j)
        a = t + np.radians(np.linspace(-30.0, 30.0, n))
        xs.append(2.0 * (1.0 - kappa) * r / SQRT3 * np.cos(t) + kappa * r * np.cos(a))
        ys.append(2.0 * (1.0 - kappa) * r / SQRT3 * np.sin(t) + kappa * r * np.sin(a))
    x, y = np.concatenate(xs), np.concatenate(ys)
    return np.r_[x, x[:1]], np.r_[y, y[:1]]


def logistic_hexagon_image(x, y, height, x0, y0, r0, s, theta_deg, kappa=0.0):
    """the rounded logistic hexagon at the points (x, y): height / (1 + exp((d - r0) / s)), d the inscribed radius of the rounded regular
    hexagon through the point, centered at (x0, y0), with a vertex along theta_deg and corners of kappa times its inscribed radius
    (rounded_hexagon_distance). kappa = 0 is the logistic hexagon with sharp corners"""
    d = rounded_hexagon_distance(x - x0, y - y0, theta_deg, kappa)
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
    mode = json.loads((work / ("%s_mode.json" % name)).read_text(encoding="utf-8"))
    record = json.loads((work / ("%s.json" % name)).read_text(encoding="utf-8"))
    calib = json.loads((work / "calib.json").read_text(encoding="utf-8"))["photos"][name]
    camera = CAMERAS[calib.get("camera", "manta")]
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
        filt["band_width_cycles_per_px"] = fringe["width"]
    for key, out in (("a", "lattice_a_cycles_per_px"), ("b", "lattice_b_cycles_per_px"), ("ks", "removed_wave_vectors_cycles_per_px"),
                     ("snr", "removed_heights_over_local_spectrum"), ("second", "second_pass_wave_vectors_cycles_per_px"),
                     ("gains", "median_gain"), ("gains_second", "median_gain_second_pass")):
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
    (data_dir / ("%s.json" % name)).write_text(json.dumps(info, indent=1) + "\n", encoding="utf-8", newline="\n")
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


def fit_gaussian(xb, yb, z, peak, center, scale, p0=None):
    """the Gaussian (amplitude, x0, y0, w1, w2, phi) fitted by least squares to the values z at the points (xb, yb), lengths in pixels,
    w1 >= w2 and phi in (-90, 90] degrees, from p0 or else from a round Gaussian of radius 20 um at center"""
    w0 = 20.0 * scale
    p0 = [peak, center[0], center[1], w0, 0.8 * w0, 0.3] if p0 is None else list(p0)
    g = optimize.least_squares(lambda p: gaussian_image(xb, yb, *p) - z, p0,
                               x_scale=[peak, 0.1 * w0, 0.1 * w0, 0.1 * w0, 0.1 * w0, 0.1], method="lm").x
    if g[3] < g[4]:
        g[3], g[4], g[5] = g[4], g[3], g[5] + 0.5 * np.pi
    g[5] = (g[5] + 0.5 * np.pi) % np.pi - 0.5 * np.pi
    g[3:5] = np.abs(g[3:5])
    return g


def hexagon_model(xb, yb, b):
    """the rounded logistic hexagon of parameters p = (H, x0, y0, r0, s, theta_deg, kappa) averaged over the four quarters of each of the
    b x b pixel blocks centered at (xb, yb), or at their centers when b = 1"""
    q = 0.25 * b
    sub = [(dx, dy) for dx in (-q, q) for dy in (-q, q)] if b > 1 else [(0.0, 0.0)]

    def model(p):
        return np.mean([logistic_hexagon_image(xb + dx, yb + dy, *p) for dx, dy in sub], axis=0)
    return model


def hexagon_fit(model, z, p0, peak, scale, rounded):
    """least squares of the rounded logistic hexagon model to z from p0 = (H, x0, y0, r0, s, theta_deg, kappa): all seven free when
    rounded, kappa held at 0 otherwise. The center may move 10 um and theta 40 degrees from p0. Returns the seven parameters, the rms of
    the fit and the Jacobian of the free ones"""
    p0 = np.asarray(p0, dtype=float)
    lo = [0.0, p0[1] - 10 * scale, p0[2] - 10 * scale, 0.0, 0.02 * scale, p0[5] - 40.0, 0.0]
    hi = [5 * peak, p0[1] + 10 * scale, p0[2] + 10 * scale, 60 * scale, 30 * scale, p0[5] + 40.0, 1.0]
    k = 7 if rounded else 6
    start = np.clip(p0[:k], np.array(lo[:k]) + 1e-12, np.array(hi[:k]) - 1e-12)
    r = optimize.least_squares(lambda q: model(np.r_[q, [0.0] * (7 - k)]) - z, start, bounds=(lo[:k], hi[:k]),
                               x_scale=[peak, scale, scale, scale, scale, 1.0, 0.1][:k])
    return np.r_[r.x, [0.0] * (7 - k)], float(np.sqrt(np.mean(r.fun ** 2))), r.jac


def turn(p, vertex_deg):
    """the parameters p with theta, p[5], within 30 degrees of vertex_deg, which the hexagonal symmetry allows"""
    p = np.array(p, dtype=float)
    p[5] = vertex_deg + (p[5] - vertex_deg + 30.0) % 60.0 - 30.0
    return p


def fit_logistic_hexagon(xb, yb, z, peak, g, scale, vertex_deg, b):
    """the logistic hexagon with sharp corners (H, x0, y0, r0, s, theta_deg, 0) fitted by least squares to the values z, the means of
    b x b pixel blocks centered at (xb, yb), lengths in pixels. The model is averaged over the four quarters of each block of more than
    one pixel. The fit starts from the center and the size of the Gaussian g and from the orientations vertex_deg + THETA_STARTS_DEG, and
    keeps the best. Theta is returned within 30 degrees of vertex_deg. Returns the parameters and, for each start, (start, theta, rms of
    the fit)"""
    model = hexagon_model(xb, yb, b)
    w = np.sqrt(g[3] * g[4])
    runs = []
    for start in THETA_STARTS_DEG:
        p, rms, _ = hexagon_fit(model, z, [0.9 * g[0], g[1], g[2], 0.5 * w, 0.15 * w, vertex_deg + start, 0.0], peak, scale, False)
        runs.append((start, turn(p, vertex_deg), rms))
    best = min(runs, key=lambda run: run[2])[1]
    return best, [(s, float(p[5]), rms) for s, p, rms in runs]


def fit_rounded_hexagon(xb, yb, z, peak, sharp, scale, vertex_deg, b):
    """the rounded logistic hexagon (H, x0, y0, r0, s, theta_deg, kappa) fitted by least squares as fit_logistic_hexagon, from the fit
    with sharp corners and from the roundings KAPPA_STARTS, keeping the best. Returns the parameters, for each start (start, kappa, rms of
    the fit), and the correlation matrix of (H, x0, y0, r0, s, theta, rho = kappa r0) from the Jacobian at the best fit"""
    model = hexagon_model(xb, yb, b)
    runs = [(k0,) + hexagon_fit(model, z, np.r_[sharp[:6], k0], peak, scale, True) for k0 in KAPPA_STARTS]
    k0, best, rms, jac = min(runs, key=lambda run: run[2])
    cov = np.linalg.pinv(jac.T @ jac)
    # from kappa to rho = kappa r0: d rho = r0 d kappa + kappa d r0
    t = np.eye(7)
    t[6, 3], t[6, 6] = best[6], best[3]
    cov = t @ cov @ t.T
    sd = np.sqrt(np.diag(cov))
    return turn(best, vertex_deg), [(k, float(p[6]), r) for k, p, r, _ in runs], cov / np.outer(sd, sd)


def jackknife(xb, yb, z, peak, center, g, sharp, rounded, scale, vertex_deg, b):
    """the jackknife over JACKKNIFE_SECTORS equal sectors of angle around center: each sector is left out in turn and the three models
    fitted again from their fits to the whole image. Returns, for each model, the parameters of every fit, one row per sector left out"""
    phi = np.degrees(np.arctan2(yb - center[1], xb - center[0])) % 360.0
    sector = np.minimum((phi * JACKKNIFE_SECTORS / 360.0).astype(int), JACKKNIFE_SECTORS - 1)
    out = dict(gaussian=[], sharp=[], rounded=[])
    for k in range(JACKKNIFE_SECTORS):
        keep = sector != k
        model = hexagon_model(xb[keep], yb[keep], b)
        out["gaussian"].append(fit_gaussian(xb[keep], yb[keep], z[keep], peak, center, scale, g))
        out["sharp"].append(turn(hexagon_fit(model, z[keep], sharp, peak, scale, False)[0], vertex_deg))
        out["rounded"].append(turn(hexagon_fit(model, z[keep], rounded, peak, scale, True)[0], vertex_deg))
    return {k: np.array(v) for k, v in out.items()}


def jackknife_error(values):
    """the jackknife standard error of a quantity from its values with one sector left out in turn"""
    v = np.asarray(values, dtype=float)
    return float(np.sqrt((len(v) - 1) / len(v) * np.sum((v - v.mean()) ** 2)))


def image_peak(data, valid, center, scale):
    """the maximum, within FIT_RADIUS_UM of center, of data smoothed by a Gaussian of PEAK_SMOOTH_UM over its valid pixels"""
    s = PEAK_SMOOTH_UM * scale
    num = ndimage.gaussian_filter(np.where(valid, data, 0.0), s)
    den = ndimage.gaussian_filter(valid.astype(float), s)
    y, x = np.indices(data.shape)
    inside = (np.hypot(x - center[0], y - center[1]) < FIT_RADIUS_UM * scale) & (den > 0.5)
    return float(np.max(num[inside] / den[inside]))


def fit_models(data, valid, center, scale, vertex_deg, errors=True):
    """the Gaussian, the logistic hexagon with sharp corners and the rounded logistic hexagon fitted to data (background subtracted) on
    the blocks within FIT_RADIUS_UM of center that hold no pixel left out, lengths in pixels, and with errors their jackknife. Returns a
    dict: g, sharp, f (the rounded one), the records of the starts of both hexagons, the correlation matrix of the rounded one, the peak
    and the jackknife (None without errors)"""
    b = block(scale)
    mean, ok, xb, yb = binned(data, valid, b)
    region = ok & (np.hypot(xb - center[0], yb - center[1]) < FIT_RADIUS_UM * scale)
    xb, yb, z = xb[region], yb[region], mean[region]
    peak = image_peak(data, valid, center, scale)
    g = fit_gaussian(xb, yb, z, peak, center, scale)
    sharp, starts_sharp = fit_logistic_hexagon(xb, yb, z, peak, g, scale, vertex_deg, b)
    f, starts, corr = fit_rounded_hexagon(xb, yb, z, peak, sharp, scale, vertex_deg, b)
    jack = jackknife(xb, yb, z, peak, center, g, sharp, f, scale, vertex_deg, b) if errors else None
    return dict(g=g, sharp=sharp, f=f, starts_sharp=starts_sharp, starts=starts, corr=corr, peak=peak, jack=jack)


def model_images(shape, g, f):
    """the Gaussian g and the rounded logistic hexagon f on every pixel of the crop"""
    y, x = np.indices(shape, dtype=float)
    return gaussian_image(x, y, *g), logistic_hexagon_image(x, y, *f)


CUTS = [("V%d" % (k + 1), 60.0 * k) for k in range(3)] + [("S%d" % (k + 1), 30.0 + 60.0 * k) for k in range(3)]


def analyze(name, data_dir=DATA):
    """the fits, the cuts and the widths of the stored photograph NAME"""
    data_dir = Path(data_dir)
    info = json.loads((data_dir / ("%s.json" % name)).read_text(encoding="utf-8"))
    counts, valid = decode(Image.open(data_dir / ("%s.png" % name)))
    return analysis(counts - info["background_counts"], valid, info)


def analysis(data, valid, info, errors=True):
    """the fits, the cuts and the widths of the image data (background subtracted), whose pixels valid are not left out, described by the
    record info (px_per_um, vertex_deg and center_px are read). The hexagonal model of the figures and of the cuts is the rounded logistic
    hexagon. With errors, the jackknife of every fit"""
    scale, vertex = info["px_per_um"], info["vertex_deg"]
    fits = fit_models(data, valid, info["center_px"], scale, vertex, errors)
    g, f, peak = fits["g"], fits["f"], fits["peak"]
    gauss, hexagon = model_images(data.shape, g, f)
    sharp = model_images(data.shape, g, fits["sharp"])[1]
    y, x = np.indices(data.shape)
    region = np.hypot(x - info["center_px"][0], y - info["center_px"][1]) < FIT_RADIUS_UM * scale
    rms = {k: float(100.0 * np.sqrt(np.mean((data - m)[region & valid] ** 2)) / peak)
           for k, m in (("gaussian", gauss), ("logistic_hexagon", hexagon), ("logistic_hexagon_sharp", sharp))}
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
    return dict(info=info, data=data, valid=valid, scale=scale, vertex=vertex, g=g, f=f, sharp=fits["sharp"], starts=fits["starts"],
                starts_sharp=fits["starts_sharp"], corr=fits["corr"], jack=fits["jack"], peak=peak, gauss=gauss, hexagon=hexagon, rms=rms,
                left_out=left_out, center=center, cuts=cuts)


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
            "logistic_hexagon": "the rounded logistic hexagon: intensity H / (1 + exp((d - r0) / s)), d the inscribed radius of the "
                                "rounded regular hexagon through the point, centered at the center, with a vertex along theta_deg and "
                                "corners that are circular arcs of kappa times its inscribed radius: the regular hexagon of inscribed "
                                "radius (1 - kappa) d widened by kappa d. Every line of constant intensity is this rounded hexagon, "
                                "scaled: of inscribed radius r0 and corner radius rho = kappa r0 at half of H, and of inscribed radii "
                                "r0 - s ln 9 and r0 + s ln 9 at 90 and 10 percent of H (null where the profile never reaches 90 "
                                "percent). kappa = 0 gives the regular hexagon with sharp corners, kappa = 1 a disk. The side of a "
                                "regular hexagon is its inscribed radius times 2/sqrt(3)",
            "logistic_hexagon_sharp": "the same model with sharp corners, kappa = 0, fitted on its own",
            "rms_residual_percent_of_peak": "rms of the photograph minus the model over the pixels within %g um of the center that are "
                                            "not left out" % FIT_RADIUS_UM,
            "err": "the jackknife standard error of the fit: the models are fitted again with each of %d equal sectors of angle around "
                   "the center left out in turn, so that it measures how consistently the sides of the photograph determine the "
                   "parameter. It leaves out the uncertainty of the scale" % JACKKNIFE_SECTORS,
            "correlation": "correlation of the parameters of the rounded logistic hexagon from the Jacobian of its fit, (J^T J)^-1 "
                           "normalized, with rho = kappa r0 in place of kappa",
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
    jack = a["jack"]

    def err(values, digits=3):
        return None if jack is None else round(jackknife_error(values), digits)

    def hexagon(p, rows, rounded):
        """the record of a fitted logistic hexagon p and of its jackknife rows"""
        rows = np.zeros((2, 7)) if rows is None else rows
        rec = {"H_counts": round(p[0], 3), "H_over_peak": round(p[0] / a["peak"], 4),
               "r0_um": round(p[3] / s, 3), "r0_um_err": err(rows[:, 3] / s),
               "s_um": round(p[4] / s, 3), "s_um_err": err(rows[:, 4] / s)}
        if rounded:
            rec.update({"rho_um": round(p[6] * p[3] / s, 3), "rho_um_err": err(rows[:, 6] * rows[:, 3] / s),
                        "kappa": round(p[6], 4), "kappa_err": err(rows[:, 6], 4)})
        r90, r10 = ([level_radius(q[3], q[4], v) for q in rows] for v in (0.9, 0.1))
        rec.update({"inscribed_radius_90_um": um(level_radius(p[3], p[4], 0.9)),
                    "inscribed_radius_90_um_err": err(np.array(r90) / s) if np.all(np.isfinite(r90)) else None,
                    "inscribed_radius_10_um": um(level_radius(p[3], p[4], 0.1)), "inscribed_radius_10_um_err": err(np.array(r10) / s),
                    "theta_deg": round(p[5], 3), "theta_deg_err": err(rows[:, 5], 2),
                    "center_px": [round(p[1] + origin[0], 2), round(p[2] + origin[1], 2)],
                    "center_from_gaussian_um": [round((p[1] - g[1]) / s, 3), round((p[2] - g[2]) / s, 3)]})
        return rec
    gj = None if jack is None else jack["gaussian"]
    out["gaussian"] = {"amplitude_over_peak": round(g[0] / a["peak"], 4), "w1_um": round(g[3] / s, 3),
                       "w1_um_err": None if gj is None else err(gj[:, 3] / s), "w2_um": round(g[4] / s, 3),
                       "w2_um_err": None if gj is None else err(gj[:, 4] / s), "w1_direction_deg": round(float(np.degrees(g[5])), 2),
                       "geometric_mean_um": round(float(np.sqrt(g[3] * g[4])) / s, 3),
                       "center_px": [round(g[1] + origin[0], 2), round(g[2] + origin[1], 2)]}
    out["logistic_hexagon"] = dict(hexagon(f, None if jack is None else jack["rounded"], True),
                                   starts=[{"kappa_start": k0, "kappa": round(k, 4), "rms_percent_of_peak": round(100.0 * rms / a["peak"], 4)}
                                           for k0, k, rms in a["starts"]],
                                   correlation={"parameters": ["H", "x0", "y0", "r0", "s", "theta", "rho"],
                                                "matrix": [[round(float(v), 3) + 0.0 for v in row] for row in a["corr"]]})
    if jack is not None:
        rows = jack["rounded"]
        jc = np.corrcoef(np.column_stack([rows[:, 6] * rows[:, 3], rows[:, 3], rows[:, 4], rows[:, 0]]), rowvar=False)
        out["logistic_hexagon"]["jackknife_correlation_of_rho"] = {"r0": round(float(jc[0, 1]), 3), "s": round(float(jc[0, 2]), 3),
                                                                   "H": round(float(jc[0, 3]), 3)}
    out["logistic_hexagon_sharp"] = dict(hexagon(a["sharp"], None if jack is None else jack["sharp"], False),
                                         starts=[{"theta_start_deg": round(a["vertex"] + st, 3), "theta_deg": round(t, 3),
                                                  "rms_percent_of_peak": round(100.0 * rms / a["peak"], 4)}
                                                 for st, t, rms in a["starts_sharp"]])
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


def test_fiber_panel(cal, even):
    """panel (b) of the figure of the face: the crop of the processed photograph of the test fiber even (camera counts, its illumination
    divided out, before the stretch), the widest centered on the core in x over the full height of the frame, and the levels and the
    power of its tone curve (FACE_TONE_POWER). Returns the center of the crop (column, row), its half width and half height in um, the
    levels and a record"""
    scale, cx = cal["px_per_um"], cal["core_center_px"][0]
    h, w = even.shape
    half_px = min(cx + 0.5, w - 0.5 - cx)
    c0, c1 = int(np.ceil(cx - half_px)), int(np.floor(cx + half_px)) + 1
    low, high = np.percentile(even[:, c0:c1], FACE_TONE_PERCENTILES)
    record = {"crop_px": {"columns": [c0, c1 - 1], "rows": [0, h - 1]},
              "crop_um": [round((c1 - c0) / scale, 2), round(h / scale, 2)],
              "crop_meaning": "the widest crop centered on the core in x, over the full height of the frame, which places the center of "
                              "the core %.1f um below the middle of the panel" % ((cal["core_center_px"][1] - 0.5 * (h - 1)) / scale),
              "colormap": FACE_CMAP, "tone_curve": "((I - low) / (high - low))^%g, clipped to 0 and 1" % FACE_TONE_POWER,
              "low_and_high_counts": [round(float(low), 2), round(float(high), 2)], "low_and_high_percentiles": list(FACE_TONE_PERCENTILES)}
    return (cx, 0.5 * (h - 1)), half_px / scale, 0.5 * h / scale, (low, high), record


def face():
    """the figure of the face of the fiber. Panel (b) is the photograph of the test fiber processed as by test-fiber, in FACE_CMAP"""
    import matplotlib
    from matplotlib.ticker import MultipleLocator
    cal = calibration()
    mode_cal, flir_cal, core_cal = cal[MODE_FILE], cal[FLIR_FILE], cal[CORE_FILE]
    mode = np.asarray(Image.open(APPARATUS / MODE_FILE).convert("RGB"))
    core = np.asarray(Image.open(APPARATUS / CORE_FILE).convert("L"))
    raw = np.asarray(Image.open(APPARATUS / "unfiltered" / FLIR_FILE).convert("L"), dtype=float)
    even = test_fiber_processing(raw, flir_cal)[1]["even"]
    c_flir, half_x, half_y, (low, high), _ = test_fiber_panel(flir_cal, even)
    left, gap_h, gap_v, right, top, bottom, bar, under, gap_bar = 0.6, 0.55, 0.5, 0.05, 0.4, 0.05, 0.2, 1.0, 0.15
    width = style.WIDTH_CM["two"]
    # the left column holds (a), square, and (b) with its color bar under it, and (c) is a square as tall as the column
    aspect = half_y / half_x
    a = (width - left - gap_h - right - gap_v - gap_bar - bar - under) / (2.0 + aspect)
    side = a + gap_v + aspect * a + gap_bar + bar + under
    height = top + side + bottom
    fig, ax0 = style.figure("two", height_cm=height)
    ax0.remove()

    def axes(x, y, w, h):
        return fig.add_axes([x / width, y / height, w / width, h / height])
    ax_a = axes(left, bottom + side - a, a, a)
    ax_b = axes(left, bottom + under + bar + gap_bar, a, aspect * a)
    cax = axes(left, bottom + under, a, bar)
    ax_c = axes(left + a + gap_h, bottom, side, side)
    # (a) the whole image, at the scale of the photograph of which it is a crop
    s_mode = mode_cal["px_per_um"]
    c_mode = (0.5 * (mode.shape[1] - 1), 0.5 * (mode.shape[0] - 1))
    half_mode = 0.5 * min(mode.shape[:2]) / s_mode
    norm = matplotlib.colors.PowerNorm(FACE_TONE_POWER, low, high)
    show(ax_a, mode, c_mode, s_mode, half_mode)
    im = show(ax_b, even, c_flir, flir_cal["px_per_um"], half_x, cmap=FACE_CMAP, norm=norm)
    ax_b.set_ylim(-half_y, half_y)
    show(ax_c, core, core_cal["core_center_px"], core_cal["px_per_um"], CORE_HALF_UM, cmap="gray", vmin=0, vmax=255)
    scale_bar(ax_a, mode, c_mode, s_mode, 50.0, -0.93 * half_mode, 0.9 * half_mode)
    scale_bar(ax_b, 255.0 * norm(even).filled(0.0), c_flir, flir_cal["px_per_um"], 20.0, -0.94 * half_x, 0.88 * half_y)
    scale_bar(ax_c, core, core_cal["core_center_px"], core_cal["px_per_um"], 20.0, -0.93 * CORE_HALF_UM, 0.9 * CORE_HALF_UM)
    cax.set_label("<colorbar>")
    cb = fig.colorbar(im, cax=cax, orientation="horizontal")
    cb.set_label("intensity (camera counts)")
    cb.locator = MultipleLocator(20)
    cb.update_ticks()
    cb.outline.set_linewidth(style.FRAME_PT)
    cb.outline.set_edgecolor(style.FRAME)
    for ax, letter in ((ax_a, "a"), (ax_b, "b"), (ax_c, "c")):
        frameless(ax)
        style.panel(ax, letter, x=-0.02 if ax is not ax_c else -0.008)
    stem = APPARATUS / "fiber_face"
    style.save(fig, str(stem))
    print("wrote %s.pdf and %s.png: panel (b) %.1f x %.1f um, %s with the tone curve of power %g between %.1f and %.1f counts"
          % (stem, stem, 2 * half_x, 2 * half_y, FACE_CMAP, FACE_TONE_POWER, low, high))


def compact_json(obj):
    """JSON with an indentation of one space and every list of numbers, or of such lists, on one line"""
    import re
    text = json.dumps(obj, indent=1, ensure_ascii=False)
    text = re.sub(r"\[\s*(-?[\d.e+-]+(?:,\s*-?[\d.e+-]+)*)\s*\]", lambda m: "[" + ", ".join(v.strip() for v in m.group(1).split(",")) + "]", text)
    return re.sub(r"\[\s*((?:\[[^\[\]]*\],?\s*)+)\]", lambda m: "[" + ", ".join(re.findall(r"\[[^\[\]]*\]", m.group(1))) + "]", text)


def noise_level(image, select=None):
    """the standard deviation of the white noise of image, from the mean absolute value of its second differences along both axes
    (J. Immerkaer, Comput. Vis. Image Underst. 64, 300 (1996)), over the pixels where select is true"""
    kernel = np.array([[1.0, -2.0, 1.0], [-2.0, 4.0, -2.0], [1.0, -2.0, 1.0]])
    conv = ndimage.convolve(np.asarray(image, dtype=float), kernel)[1:-1, 1:-1]
    if select is not None:
        conv = conv[np.asarray(select)[1:-1, 1:-1]]
    return float(np.sqrt(0.5 * np.pi) * np.mean(np.abs(conv)) / 6.0)


def bilateral(image, space_px, range_level, radius_px):
    """the bilateral filter of image: each pixel the mean of the pixels within radius_px of it in x and in y, weighted by
    exp(-r^2 / (2 space_px^2) - (difference of level)^2 / (2 range_level^2)), so that it averages the noise where the image is flat and
    leaves an edge, whose two sides differ by many range_level, as it was"""
    padded = np.pad(image, radius_px, mode="reflect")
    h, w = image.shape
    num, den = np.zeros_like(image), np.zeros_like(image)
    for dy in range(-radius_px, radius_px + 1):
        for dx in range(-radius_px, radius_px + 1):
            other = padded[radius_px + dy:radius_px + dy + h, radius_px + dx:radius_px + dx + w]
            weight = np.exp(-(dx * dx + dy * dy) / (2.0 * space_px ** 2) - (other - image) ** 2 / (2.0 * range_level ** 2))
            num += weight * other
            den += weight
    return num / den


def denoise(counts):
    """the noise of the camera counts reduced by the bilateral filter of DENOISE_SPACE_PX and DENOISE_RANGE times the noise, applied to
    2 sqrt(counts), in which shot noise is the same at every level, and the result squared back. Returns it and the noise in that domain"""
    root = 2.0 * np.sqrt(np.maximum(counts, 0.0))
    sigma = noise_level(root)
    return (0.5 * bilateral(root, DENOISE_SPACE_PX, DENOISE_RANGE * sigma, DENOISE_RADIUS_PX)) ** 2, sigma


def ring_contrast(image, center, r_max=40.0):
    """the contrast of the rings around center (column, row): the standard deviation of the mean of image over rings half a pixel wide,
    from 3 to r_max pixels, about its running mean over 7.5 pixels, over the rings that hold a pixel"""
    y, x = np.indices(image.shape)
    r = np.hypot(x - center[0], y - center[1])
    inside = (r >= 3.0) & (r < r_max)
    k = (2.0 * (r[inside] - 3.0)).astype(int)
    count = np.bincount(k)
    mean = (np.bincount(k, image[inside]) / np.maximum(count, 1))[count > 0]
    trend = ndimage.uniform_filter1d(mean, 15, mode="nearest")
    return float(np.std((mean - trend)[7:-7]))


def wall_spread(image, walls):
    """the relative standard deviation of the 95th percentile of image over the squares of WALL_TILE_PX pixels that hold at least
    WALL_TILE_MIN pixels where walls is true"""
    values = []
    for r0 in range(0, image.shape[0], WALL_TILE_PX):
        for c0 in range(0, image.shape[1], WALL_TILE_PX):
            sel = walls[r0:r0 + WALL_TILE_PX, c0:c0 + WALL_TILE_PX]
            if sel.sum() >= WALL_TILE_MIN:
                values.append(np.percentile(image[r0:r0 + WALL_TILE_PX, c0:c0 + WALL_TILE_PX][sel], 95))
    return float(np.std(values) / np.mean(values))


def fringe_significance(image, valid, select, peaks, sigma):
    """the height of the spectrum of the ratio of image to its envelope at each wave vector of peaks over its local level, the spectrum
    taken over the valid pixels where select is true (tools/fringe_filter.py, RatioSpectrum): about 1 to 3 where nothing stands out"""
    import fringe_filter
    spectrum = fringe_filter.RatioSpectrum(image, valid & select, sigma)
    return [round(spectrum.peak(k, 0.0015)[1] / max(spectrum.level(k), 1e-300), 2) for k in peaks]


def test_fiber_processing(raw, cal):
    """the three steps of the processing of the photograph raw of the test fiber (module docstring), with the calibration cal of
    calibration.json. Returns the processed image (0 to 255), the image after each step and a record of every step"""
    if str(Path(__file__).resolve().parent) not in sys.path:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
    import fringe_filter
    settings = CAMERAS["flir"]["fringe"]
    c, r_in = cal["core_center_px"], cal["core_inscribed_radius_px"]
    region = fringe_filter.region_disk(raw.shape, c[0], c[1], FLIR_REGION_FRACTION * r_in)
    valid = raw < 254.5
    sigma, width = settings["envelope_px"], settings["band_width_cycles_per_px"]
    common = dict(width=width, sigma=sigma, floor=settings["floor"], protect=settings["protect"], region=region, refine=settings["refine"])
    # the first pass at the wave vectors found in the disk, then the passes at what still stands out of the spectrum beside them
    peaks, found = fringe_filter.find_fringes(raw, valid, sigma, None, significance=settings["significance"],
                                              free_significance=settings["free_significance"], region=region, width=width, lattice=False)
    defringed, bands = fringe_filter.local_notch(raw, valid, peaks, **common)
    passes, gains = [list(peaks)], [b["gain"] for b in bands]
    for _ in range(FLIR_PASSES):
        more = fringe_filter.residual_peaks(defringed, valid, [k for p in passes for k in p], sigma, width, FLIR_RESIDUAL_SIGNIFICANCE,
                                            region)
        if not more:
            break
        defringed, bands = fringe_filter.local_notch(defringed, valid, more, **common)
        passes.append(list(more))
        gains += [b["gain"] for b in bands]
    every = [k for p in passes for k in p]
    rows_, cols_ = np.indices(raw.shape)
    radius = np.hypot(cols_ - c[0], rows_ - c[1])
    disk = radius < FLIR_REGION_FRACTION * r_in
    away = (radius > ILLUMINATION_OUTSIDE * r_in) & (rows_ >= FLIR_EDGE_PX) & (rows_ < raw.shape[0] - FLIR_EDGE_PX) \
        & (cols_ >= FLIR_EDGE_PX) & (cols_ < raw.shape[1] - FLIR_EDGE_PX)
    significance = dict(disk_before=fringe_significance(raw, valid, disk, every, sigma),
                        disk_after=fringe_significance(defringed, valid, disk, every, sigma),
                        away_from_the_core=fringe_significance(raw, valid, away, every, sigma))
    smooth, sigma_root = denoise(defringed)
    rows, cols = np.indices(raw.shape, dtype=float)
    x, y = (cols - c[0]) / r_in, (rows - c[1]) / r_in
    outside = np.hypot(x, y) > ILLUMINATION_OUTSIDE
    log = np.log(np.maximum(ndimage.gaussian_filter(smooth, ILLUMINATION_SMOOTH_PX), 1e-6))
    design = np.stack([np.ones_like(x), x, y], axis=-1)
    coef = np.linalg.lstsq(design[outside], log[outside], rcond=None)[0]
    illumination = np.exp(design[..., 1:] @ coef[1:])            # 1 at the center of the core
    even = smooth / illumination
    low, high = np.percentile(even, STRETCH_PERCENTILES)
    processed = np.clip((even - low) / (high - low), 0.0, 1.0) * 255.0
    removed = raw - defringed
    walls = radius > WALL_TILES_OUTSIDE * r_in
    spread_before, spread_after = (wall_spread(img, walls) for img in (smooth, even))
    record = {
        "photograph": "unfiltered/%s, the photograph as recorded: 720 x 540 pixels, 8 bits" % FLIR_FILE,
        "camera": CAMERAS["flir"]["description"],
        "processed": "%s, 8 bits" % FLIR_FILE,
        "step_1_fringes": dict(settings, program="tools/fringe_filter.py, method local (find_fringes, local_notch, residual_peaks)",
                               lattice="none: free peaks only", further_passes_at_most=FLIR_PASSES,
                               further_passes_significance=FLIR_RESIDUAL_SIGNIFICANCE,
                               region_disk_px=[round(c[0], 2), round(c[1], 2), round(FLIR_REGION_FRACTION * r_in, 2)],
                               region_meaning="center (column, row) and radius of the disk where the fringes are sought and removed",
                               passes_wave_vectors_cycles_per_px=[[[round(u, 5), round(v, 5)] for u, v in p] for p in passes],
                               passes_periods_px=[[round(1.0 / np.hypot(u, v), 2) for u, v in p] for p in passes],
                               first_pass_heights_over_local_spectrum=[round(h, 2) for h in found["heights"]],
                               median_gain=[round(g, 3) for g in gains],
                               significance_meaning="height of the spectrum of the ratio of the image to its envelope at each wave "
                                                    "vector, in the order of the passes, over its local level (1 to 3 where nothing "
                                                    "stands out): in the disk before and after the removal, and in the photograph as "
                                                    "recorded beyond %g inscribed radii of the core and %d pixels from the edges of "
                                                    "the frame" % (ILLUMINATION_OUTSIDE, FLIR_EDGE_PX),
                               significance_in_the_disk_before=significance["disk_before"],
                               significance_in_the_disk_after=significance["disk_after"],
                               significance_away_from_the_core=significance["away_from_the_core"],
                               rms_change_in_the_region_counts=round(float(np.sqrt(np.mean(removed[region > 0.5] ** 2))), 3),
                               largest_change_outside_the_region_counts=round(float(np.abs(removed[region == 0]).max()), 4),
                               frequency_convention="cycles per pixel, fx along the columns and fy along the rows"),
        "step_2_noise": {
            "method": "bilateral filter of 2 sqrt(counts), in which the shot noise of the camera is nearly the same at every level, the "
                      "result squared back (bilateral, denoise)",
            "radius_px": DENOISE_RADIUS_PX, "space_sigma_px": DENOISE_SPACE_PX, "range_sigma_in_units_of_the_noise": DENOISE_RANGE,
            "noise_in_2_sqrt_counts": round(sigma_root, 4),
            "noise_counts_before_and_after": [round(noise_level(defringed), 3), round(noise_level(smooth), 3)],
            "noise_meaning": "standard deviation of the white noise, from the mean absolute second difference of the image "
                             "(J. Immerkaer, Comput. Vis. Image Underst. 64, 300 (1996))",
            "rms_change_counts": round(float(np.std(smooth - defringed)), 3),
            "dust_rings_px": [list(q) for q in DUST_RINGS_PX],
            "dust_ring_contrast_counts_before_and_after": [[round(ring_contrast(defringed, q), 3), round(ring_contrast(smooth, q), 3)]
                                                           for q in DUST_RINGS_PX],
            "dust_ring_contrast_meaning": "standard deviation of the mean over rings half a pixel wide around each dust speck, 3 to 40 "
                                          "pixels from it, about its running mean over 7.5 pixels",
        },
        "step_3_illumination": {
            "model": "exp(a + b x + c y), x and y from the center of the core in units of its inscribed radius, x along the columns and y "
                     "along the rows",
            "fitted_to": "the logarithm of the image after step 2, smoothed by a Gaussian of %g pixels, beyond %g inscribed radii of the "
                         "core" % (ILLUMINATION_SMOOTH_PX, ILLUMINATION_OUTSIDE),
            "a_b_c": [round(float(v), 4) for v in coef],
            "divided_by": "exp(b x + c y), 1 at the center of the core",
            "factor_range_over_the_frame": [round(float(illumination.min()), 3), round(float(illumination.max()), 3)],
            "wall_brightness_spread_before_and_after": [round(spread_before, 3), round(spread_after, 3)],
            "wall_brightness_spread_meaning": "relative standard deviation, over the squares of %d pixels that hold at least %d pixels "
                                              "beyond %g inscribed radii of the core, of the 95th percentile of the image there: the "
                                              "brightness of the walls lit by the LED" % (WALL_TILE_PX, WALL_TILE_MIN, WALL_TILES_OUTSIDE),
        },
        "step_4_stretch": {"percentiles": list(STRETCH_PERCENTILES), "levels_mapped_to_0_and_255": [round(float(low), 2), round(float(high), 2)]},
        "unchanged": "the dust specks and their rings and the scratches stay: step 1 changes the image only in the bands of the fringes "
                     "and only inside the disk, step 2 averages the noise where the image is flat and keeps the contrast of the rings of "
                     "the dust specks, step 3 divides it by a smooth factor and step 4 maps its levels linearly",
    }
    return processed, dict(defringed=defringed, smooth=smooth, even=even, illumination=illumination, region=region,
                           levels=(low, high)), record


def test_fiber():
    """the processed photograph of the test fiber, its record and its figure"""
    cal = calibration()[FLIR_FILE]
    raw = np.asarray(Image.open(APPARATUS / "unfiltered" / FLIR_FILE).convert("L"), dtype=float)
    processed, steps, record = test_fiber_processing(raw, cal)
    record["display_in_the_figure_of_the_face"] = test_fiber_panel(cal, steps["even"])[4]
    Image.fromarray(np.rint(processed).astype(np.uint8)).save(APPARATUS / FLIR_FILE, optimize=True)
    (APPARATUS / "unfiltered" / FLIR_FILE.replace(".png", "_processing.json")).write_text(compact_json(record) + "\n", encoding="utf-8",
                                                                                         newline="\n")
    width = style.WIDTH_CM["two"]
    left, gap = 0.7, 0.6                                # space for the panel letters
    w = 0.5 * (width - left - gap)
    h = w * raw.shape[0] / raw.shape[1]
    fig, ax0 = style.figure("two", height_cm=h + 0.75)
    ax0.remove()
    scale = cal["px_per_um"]
    half_x, half_y = 0.5 * raw.shape[1] / scale, 0.5 * raw.shape[0] / scale
    middle = (0.5 * (raw.shape[1] - 1), 0.5 * (raw.shape[0] - 1))
    for k, (image, title) in enumerate(((raw, "as recorded"),
                                        (processed, "fringes removed, noise reduced,\nillumination flattened, contrast stretched"))):
        ax = fig.add_axes([(left + k * (w + gap)) / width, 0.0, w / width, h / (h + 0.75)])
        extent = (-0.5 / scale - half_x, half_x + 0.5 / scale, -half_y - 0.5 / scale, half_y + 0.5 / scale)
        ax.imshow(image, cmap="gray", vmin=0, vmax=255, extent=extent, interpolation="antialiased")
        ax.set_xlim(-half_x, half_x)
        ax.set_ylim(-half_y, half_y)
        frameless(ax)
        ax.set_title(title, fontsize=style.TICK_PT)
        scale_bar(ax, image, middle, scale, 20.0, -0.92 * half_x, -0.76 * half_y)
        style.panel(ax, "ab"[k])
    stem = APPARATUS / FLIR_FILE.replace(".png", "_figure")
    style.save(fig, str(stem))
    st = record["step_1_fringes"]
    print("wrote %s, %s and %s.pdf and .png: wave vectors removed in %d passes, %s (periods %s pixels), significance in the disk "
          "from %s to %s, away from the core %s, illumination factor %.2f to %.2f, levels %.1f and %.1f stretched to 0 and 255"
          % (APPARATUS / FLIR_FILE, FLIR_FILE.replace(".png", "_processing.json"), stem, len(st["passes_wave_vectors_cycles_per_px"]),
             " + ".join(str(len(q)) for q in st["passes_wave_vectors_cycles_per_px"]),
             " / ".join(", ".join("%.1f" % v for v in q) for q in st["passes_periods_px"]), st["significance_in_the_disk_before"],
             st["significance_in_the_disk_after"], st["significance_away_from_the_core"],
             *record["step_3_illumination"]["factor_range_over_the_frame"], *record["step_4_stretch"]["levels_mapped_to_0_and_255"]))
    print("noise %.2f to %.2f counts, contrast of the dust rings kept %s, spread of the brightness of the walls %.3f to %.3f"
          % (*record["step_2_noise"]["noise_counts_before_and_after"],
             ", ".join("%.2f" % (b / a) for a, b in record["step_2_noise"]["dust_ring_contrast_counts_before_and_after"]),
             *record["step_3_illumination"]["wall_brightness_spread_before_and_after"]))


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
    (out_dir / ("%s_widths.json" % name)).write_text(compact_json(record) + "\n", encoding="utf-8", newline="\n")
    lh, sh, rms = record["logistic_hexagon"], record["logistic_hexagon_sharp"], record["rms_residual_percent_of_peak"]
    print("wrote %s.pdf, %s.png, %s_3d.pdf, %s_3d.png and %s" % (stem, stem, stem, stem, out_dir / ("%s_widths.json" % name)))
    print("hV/hS %.3f (Gaussian %.3f, rounded hexagon %.3f), hV %.2f um, hS %.2f um, Gaussian radii %.2f and %.2f um, rms %.2f %%"
          % (record["hV_over_hS"], record["hV_over_hS_gaussian"], record["hV_over_hS_logistic_hexagon"], record["hV_um"], record["hS_um"],
             record["gaussian"]["w1_um"], record["gaussian"]["w2_um"], rms["gaussian"]))
    print("rounded logistic hexagon: r0 %.3f +- %s um, s %.3f +- %s um, rho %.3f +- %s um (kappa %.4f +- %s), inscribed radii %s and "
          "%s um at 90 and 10 percent, H %.3f of the peak, theta %.2f deg (kappa from the starts %s), rms %.2f %%"
          % (lh["r0_um"], lh["r0_um_err"], lh["s_um"], lh["s_um_err"], lh["rho_um"], lh["rho_um_err"], lh["kappa"], lh["kappa_err"],
             lh["inscribed_radius_90_um"], lh["inscribed_radius_10_um"], lh["H_over_peak"], lh["theta_deg"],
             "/".join("%.3f" % s["kappa"] for s in lh["starts"]), rms["logistic_hexagon"]))
    c = lh["correlation"]["matrix"][6]
    print("   correlation of rho with H %.2f, x0 %.2f, y0 %.2f, r0 %.2f, s %.2f, theta %.2f; jackknife correlation of rho with %s"
          % (c[0], c[1], c[2], c[3], c[4], c[5], lh.get("jackknife_correlation_of_rho")))
    print("sharp logistic hexagon: r0 %.3f +- %s um, s %.3f +- %s um, inscribed radii %s and %s um, theta %.2f deg, rms %.2f %%"
          % (sh["r0_um"], sh["r0_um_err"], sh["s_um"], sh["s_um_err"], sh["inscribed_radius_90_um"], sh["inscribed_radius_10_um"],
             sh["theta_deg"], rms["logistic_hexagon_sharp"]))


def draw_profile(a, stem):
    """the nine-panel figure of the analysis a: the photograph and the residuals of both fits, and the six cuts with their residuals"""
    import matplotlib.colors
    import matplotlib.patheffects as pe
    from matplotlib.lines import Line2D
    scale, center, data, valid, peak = a["scale"], a["center"], a["data"], a["valid"], a["peak"]
    width = style.WIDTH_CM["two"]
    left, p, gap, cbar_gap, cbar_w = 1.55, 4.3, 0.65, 0.25, 0.25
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
    titles = ("de-fringed photograph", "photograph minus Gaussian", "photograph minus rounded hexagon")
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
        style.panel(ax, "abc"[k], x=-0.07)
    # the rounded hexagons at 90 and 10 percent of H and the cuts on the photograph: a direction in the photograph, y down, is mirrored in
    # the axes, y up
    f = a["f"]
    halo = [pe.withStroke(linewidth=1.9, foreground="white")]
    for level in (0.9, 0.1):
        r = level_radius(f[3], f[4], level)
        if np.isfinite(r):
            hx, hy = rounded_hexagon_vertices(r / scale, f[6], f[5])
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
                         "2D rounded-hexagon fit, its section and residual"], ncol=3,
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


def plate(center, shape, scale, radius=SURFACE_RADIUS_UM, step=SURFACE_BIN_UM):
    """the polar grid on which the three-dimensional figure draws its surfaces: rays from center (column, row) about step um apart at the
    rim, each sampled about step um apart out to radius or to the frame of a photograph of the given shape, whichever is nearer. Returns X
    and Y, um from the center with y up, and the column and row of each point in the photograph"""
    phi = np.linspace(0.0, 2.0 * np.pi, int(np.ceil(2.0 * np.pi * radius / step)) + 1)
    c, s = np.cos(phi), np.sin(phi)
    with np.errstate(divide="ignore", invalid="ignore"):
        # along a ray the column grows by c scale per um and the row by -s scale (y up, rows down)
        to_col = np.where(c > 1e-12, (shape[1] - 1 - center[0]) / (c * scale), np.where(c < -1e-12, -center[0] / (c * scale), np.inf))
        to_row = np.where(s > 1e-12, center[1] / (s * scale), np.where(s < -1e-12, (center[1] - shape[0] + 1) / (s * scale), np.inf))
    reach = np.clip(np.minimum(radius, np.minimum(to_col, to_row)), 0.0, None)
    r = np.linspace(0.0, 1.0, int(np.ceil(radius / step)) + 1)[:, None] * reach[None, :]
    x, y = r * c, r * s
    return x, y, center[0] + x * scale, center[1] - y * scale


def surfaces(a):
    """the three surfaces of the three-dimensional figure of the analysis a, on the plate around its center: the photograph averaged over
    square blocks of about SURFACE_BIN_UM (nan where fewer than half of the pixels of a block are valid), the Gaussian and the logistic
    hexagon, in units of the peak. Returns X and Y (um, y up) and the three heights"""
    scale, data, valid, peak = a["scale"], a["data"], a["valid"], a["peak"]
    b = max(1, int(round(SURFACE_BIN_UM * scale)))
    x, y, col, row = plate(a["center"], data.shape, scale)
    num = ndimage.uniform_filter(np.where(valid, data, 0.0), b, mode="constant")
    den = ndimage.uniform_filter(valid.astype(float), b, mode="constant")
    # the mean over a block of an even side b is stored half a pixel past its center (scipy.ndimage.uniform_filter)
    shift = 0.5 * (1 - b % 2)
    n, d = (ndimage.map_coordinates(m, [row + shift, col + shift], order=1, mode="nearest") for m in (num, den))
    photo = np.where(d >= 0.5, n / np.maximum(d, 1e-12), np.nan) / peak
    return x, y, (photo, gaussian_image(col, row, *a["g"]) / peak, logistic_hexagon_image(col, row, *a["f"]) / peak)


def floor_maps(a):
    """the maps whose lines of constant intensity panel (b) of the three-dimensional figure of the analysis a shows: the photograph averaged
    over square blocks of about SURFACE_BIN_UM, and the two models at the centers of the blocks, in units of the peak, on the blocks within
    SURFACE_RADIUS_UM of the center in x and in y. Returns X and Y (um, y up) and the three maps"""
    scale, center, peak = a["scale"], a["center"], a["peak"]
    mean, xc, yc = block_means(a["data"], a["valid"], max(1, int(round(SURFACE_BIN_UM * scale))))
    xu, yu = (xc - center[0]) / scale, -(yc - center[1]) / scale
    cols, rows = np.abs(xu) <= SURFACE_RADIUS_UM, np.abs(yu) <= SURFACE_RADIUS_UM
    x, y = np.meshgrid(xu[cols], yu[rows])
    col, row = np.meshgrid(xc[cols], yc[rows])
    models = (gaussian_image(col, row, *a["g"]) / peak, logistic_hexagon_image(col, row, *a["f"]) / peak)
    return x, y, (mean[np.ix_(rows, cols)] / peak,) + models


def light_vector():
    """the unit vector toward the light of the three-dimensional figure, at LIGHT_DEG"""
    e, z = np.radians(LIGHT_DEG)
    return np.array([np.cos(e) * np.cos(z), np.cos(e) * np.sin(z), np.sin(e)])


def face_colors(x, y, z, z_top, cmap=None, tint=None, shade=SHADE):
    """the colors of the faces of the surface of heights z over the grid (x, y) (um), in the box of the three-dimensional figure, whose
    height spans 0 to z_top, or z_top[0] to z_top[1] when z_top is a pair: the color map at the mean height of the four corners of a face
    over that span, or the one color tint, shaded by d = SHADE times the change of the Lambertian reflectance of the face, under the light
    of light_vector(), from that of a level face: the color map multiplied by 1 + d, the tint lightened toward white by the fraction d
    where d > 0 and multiplied by 1 + d where d < 0, so that a level face keeps the color of the color bar. A face with a corner left out
    is transparent. Face (i, j), between corners (i, j) and (i + 1, j + 1), is at [i, j] of the returned array, the shape of z, as
    plot_surface reads it"""
    z_low, z_high = (0.0, float(z_top)) if np.isscalar(z_top) else (float(z_top[0]), float(z_top[1]))
    p = np.stack([x * BOX_ASPECT[0] / (2.0 * SURFACE_RADIUS_UM), y * BOX_ASPECT[1] / (2.0 * SURFACE_RADIUS_UM),
                  np.nan_to_num(z) * BOX_ASPECT[2] / (z_high - z_low)], axis=-1)
    normal = np.cross(p[1:, 1:] - p[:-1, :-1], p[:-1, 1:] - p[1:, :-1])          # across the two diagonals of each face
    normal /= np.maximum(np.linalg.norm(normal, axis=-1, keepdims=True), 1e-15)
    normal *= np.where(normal[..., 2:] < 0.0, -1.0, 1.0)
    light = light_vector()
    d = np.clip(shade * (np.clip(normal @ light, 0.0, 1.0) - light[2]), -1.0, 1.0)[..., None]
    mean = 0.25 * (z[1:, 1:] + z[:-1, :-1] + z[1:, :-1] + z[:-1, 1:])
    if tint is None:
        rgba = cmap(np.clip((np.nan_to_num(mean) - z_low) / (z_high - z_low), 0.0, 1.0))
    else:
        rgba = np.broadcast_to(matplotlib.colors.to_rgba(tint), mean.shape + (4,)).copy()
    if tint is None:                                  # a dark face of the color map stays dark, so that noise on the floor is not lit up
        rgba[..., :3] = np.clip(rgba[..., :3] * (1.0 + d), 0.0, 1.0)
    else:
        rgba[..., :3] = np.where(d > 0.0, rgba[..., :3] + (1.0 - rgba[..., :3]) * d, rgba[..., :3] * (1.0 + d))
    rgba[~np.isfinite(mean), 3] = 0.0
    out = np.zeros(z.shape + (4,))
    out[:-1, :-1] = rgba
    return out


def surface_panel(fig, rect, x, y, z, z_top, title, letter, cmap=None, tint=None, zoom=1.2, shade=SHADE):
    """an axes of the three-dimensional figure at rect (figure fraction) with the surface z over (x, y) and its title, panel letter and
    axes in micrometers, its height from 0 to z_top, or from z_top[0] to z_top[1] when z_top is a pair. The vertical axis carries no
    scale: a color bar gives the heights of the surfaces colored by a color map, the lines of constant intensity those of the models. The
    axes have no background, so that a neighbor overlapping their box hides nothing"""
    z_low, z_high = (0.0, float(z_top)) if np.isscalar(z_top) else (float(z_top[0]), float(z_top[1]))
    ax = fig.add_axes(rect, projection="3d", computed_zorder=False)
    ax.patch.set_alpha(0.0)
    surf = ax.plot_surface(x, y, z, facecolors=face_colors(x, y, z, z_top, cmap, tint, shade), shade=False, rstride=1, cstride=1, linewidth=0,
                           antialiased=False)
    surf.set_rasterized(True)
    ax.set_xlim(-SURFACE_RADIUS_UM, SURFACE_RADIUS_UM)
    ax.set_ylim(-SURFACE_RADIUS_UM, SURFACE_RADIUS_UM)
    ax.set_zlim(z_low, z_high)
    ax.set_xticks([-20, 0, 20])
    ax.set_yticks([-20, 0, 20])
    ax.set_zticks([0.0, 1.0] if z_low == 0.0 else [z_low, 0.0, z_high])
    ax.zaxis.set_ticklabels([])
    ax.set_xlabel("x (µm)", labelpad=-5)
    ax.set_ylabel("y (µm)", labelpad=-5)
    ax.tick_params(axis="both", pad=-2, labelsize=style.LABEL_PT)
    ax.set_box_aspect(BOX_ASPECT, zoom=zoom)
    ax.view_init(elev=VIEW_DEG[0], azim=VIEW_DEG[1])
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_pane_color((1.0, 1.0, 1.0, 0.0))
        axis.pane.set_edgecolor((1.0, 1.0, 1.0, 0.0))
        axis._axinfo["grid"].update(color="#E3E3E3", linewidth=0.4)
        axis._axinfo["tick"].update(inward_factor=0.0, outward_factor=0.3)
        axis.line.set_color(style.FRAME)
        axis.line.set_linewidth(style.FRAME_PT)
    ax.zaxis._axinfo["tick"].update(outward_factor=0.0)
    ax.zaxis.line.set_visible(False)
    ax.set_title(title, y=0.97)
    label = ax.text2D(0.07, 0.97, "(%s)" % letter, transform=ax.transAxes, fontsize=style.LABEL_PT, fontweight="bold", va="bottom",
                      ha="right")
    label.set_gid("panel")
    return ax


def camera_colormap(peak, background, top):
    """the false colors in which the camera saved the photographs of the guided light (CAMERA_PALETTE), one color per count, as a color
    map of the intensity over the peak from 0 to z_top: the count of an intensity v is v peak + background. Returns the color map and
    z_top, top or just above it, a whole number of counts over the peak"""
    import matplotlib.colors
    palette = np.loadtxt(CAMERA_PALETTE) / 255.0
    n = int(min(np.ceil(top * peak), len(palette) - np.ceil(background)))
    first = int(round(background))
    return matplotlib.colors.ListedColormap(palette[first:first + n], name="camera"), n / peak


def map_half_width(a):
    """the half width, um, of the two maps of the three-dimensional figure of the analysis a, centered on the center of the rounded
    logistic hexagon: SURFACE_RADIUS_UM, or the distance from that center to the nearest edge of the stored photograph when it is nearer,
    rounded down to half a micrometer, so that the maps hold no point beyond the photograph"""
    (cx, cy), (h, w) = a["center"], a["data"].shape
    edge = min(cx + 0.5, w - 0.5 - cx, cy + 0.5, h - 0.5 - cy) / a["scale"]
    return min(SURFACE_RADIUS_UM, 0.5 * np.floor(2.0 * edge))


def residual_surfaces(tops):
    """the residuals of the two models on the plate of the three-dimensional figure, the photograph minus each, in percent of the peak,
    from the surfaces tops of the photograph and of the models in units of the peak (surfaces), and the half span of their common height
    and color scale: the smallest of nice_limit's values at or above the largest of them"""
    res = tuple(100.0 * (tops[0] - m) for m in tops[1:])
    lim = nice_limit(max(float(np.nanmax(np.abs(r))) for r in res))
    return res, lim


def draw_3d(a, stem):
    """the photograph of the analysis a in two dimensions and as a surface colored by its intensity, the lines of constant intensity of
    the photograph and of its two fitted models seen from above, the two models as surfaces in the colors of their lines, and the
    photograph minus each model as a surface on one common height and color scale"""
    import matplotlib
    from matplotlib.lines import Line2D
    from matplotlib.ticker import FormatStrFormatter, MultipleLocator
    x, y, tops = surfaces(a)
    xf, yf, maps = floor_maps(a)
    cmap, z_top = camera_colormap(a["peak"], a["info"].get("background_counts", 0.0), max(1.0, *(float(np.nanmax(z)) for z in tops)))
    res, r_lim = residual_surfaces(tops)
    div = matplotlib.colormaps[RESIDUAL_CMAP]
    width, height = style.WIDTH_CM["two"], FIG3D_HEIGHT_CM
    fig, ax0 = style.figure("two", height_cm=height)
    ax0.remove()

    def rect(x0, y0, w, h):
        return [x0 / width, y0 / height, w / width, h / height]
    lay = FIG3D_LAYOUT
    # row 1: the photograph in two dimensions, its color bar, the lines of constant intensity and the legend
    side, y_top = lay["side"], lay["row1_y"]
    ax_a = fig.add_axes(rect(lay["a_x"], y_top, side, side))
    scale, center, peak = a["scale"], a["center"], a["peak"]
    photo = np.where(a["valid"], a["data"] / peak, np.nan)
    half = map_half_width(a)
    im = show(ax_a, photo, center, scale, half, cmap=cmap.with_extremes(bad=LEFT_OUT_COLOR_3D), vmin=0.0, vmax=z_top)
    ax_b = fig.add_axes(rect(lay["b_x"], y_top, side, side))
    lines = ((style.INK, "-", 1.0), (GAUSSIAN_COLOR, GAUSSIAN_STYLE, style.DATA_PT), (HEXAGON_COLOR, HEXAGON_STYLE, style.DATA_PT))
    for m, (color, ls, lw) in zip(maps, lines):
        ax_b.contour(xf, yf, np.ma.masked_invalid(m), levels=LEVELS, colors=[color], linewidths=lw, linestyles=[ls])
    for ax, title in ((ax_a, "de-fringed photograph"),
                      (ax_b, "lines of constant intensity\nat %s and %g of the peak" % (", ".join("%g" % v for v in LEVELS[:-1]),
                                                                                       LEVELS[-1]))):
        ax.set(xlim=(-half, half), ylim=(-half, half), aspect="equal", xlabel="x (µm)", ylabel="y (µm)")
        ax.set_xticks([-20, 0, 20])
        ax.set_yticks([-20, 0, 20])
        for edge in ("top", "right"):
            ax.spines[edge].set_visible(True)
        ax.set_title(title)
    style.panel(ax_a, "a")
    style.panel(ax_b, "b")
    cax = fig.add_axes(rect(lay["a_x"] + side + lay["cbar_gap"], y_top, lay["cbar_w"], side))
    cax.set_label("<colorbar>")
    cb = fig.colorbar(im, cax=cax)
    cb.set_label("intensity / peak")
    cb.locator, cb.formatter = MultipleLocator(0.2), FormatStrFormatter("%.1f")
    cb.update_ticks()
    cb.outline.set_linewidth(style.FRAME_PT)
    cb.outline.set_edgecolor(style.FRAME)
    handles = [Line2D([], [], color=c, ls=ls, lw=lw) for c, ls, lw in lines]
    fig.legend(handles, ["photograph, de-fringed", "2D Gaussian fit", "2D rounded-hexagon fit"], loc="center left",
               bbox_to_anchor=(lay["legend_x"] / width, (y_top + 0.5 * side) / height), ncol=1, handlelength=3.2)
    # rows 2 and 3: the surfaces, and under each model the photograph minus it
    pw, ph, zoom = lay["box_w"], lay["box_h"], lay["zoom"]
    cols, (y2, y3) = lay["box_x"], lay["box_y"]
    surface_panel(fig, rect(cols[0], y2, pw, ph), x, y, tops[0], z_top, "de-fringed photograph", "c", cmap=cmap, zoom=zoom)
    surface_panel(fig, rect(cols[1], y2, pw, ph), x, y, tops[1], z_top, "2D Gaussian fit", "d", tint=GAUSSIAN_COLOR, zoom=zoom)
    surface_panel(fig, rect(cols[2], y2, pw, ph), x, y, tops[2], z_top, "2D rounded-hexagon fit", "e", tint=HEXAGON_COLOR, zoom=zoom)
    surface_panel(fig, rect(cols[1], y3, pw, ph), x, y, res[0], (-r_lim, r_lim), "photograph minus Gaussian", "f", cmap=div, zoom=zoom,
                  shade=RESIDUAL_SHADE)
    surface_panel(fig, rect(cols[2], y3, pw, ph), x, y, res[1], (-r_lim, r_lim), "photograph minus rounded hexagon", "g", cmap=div,
                  zoom=zoom, shade=RESIDUAL_SHADE)
    rax = fig.add_axes(rect(*lay["res_cbar"]))
    rax.set_label("<colorbar>")
    rb = fig.colorbar(matplotlib.cm.ScalarMappable(matplotlib.colors.Normalize(-r_lim, r_lim), div), cax=rax)
    rb.set_label("photograph minus fit (% of peak)")
    rb.set_ticks([-r_lim, -0.5 * r_lim, 0.0, 0.5 * r_lim, r_lim])
    rb.outline.set_linewidth(style.FRAME_PT)
    rb.outline.set_edgecolor(style.FRAME)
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
    # the rounded hexagon: kappa = 0 is the regular hexagon and kappa = 1 the circle, the norm is continuous and scales with the point, and
    # its outline lies on it, with its corners at (1 - kappa) r 2/sqrt(3) + kappa r along the vertex directions
    gx, gy = np.meshgrid(np.linspace(-40.0, 40.0, 801), np.linspace(-40.0, 40.0, 801))
    ends = [abs(rounded_hexagon_distance(gx, gy, vertex, 0.0) - hexagon_distance(gx, gy, vertex)).max(),
            abs(rounded_hexagon_distance(gx, gy, vertex, 1.0) - np.hypot(gx, gy)).max()]
    step = gx[0, 1] - gx[0, 0]
    jumps, homogeneous, on_outline, corner = [], [], [], []
    for k in (0.2, 0.536, 0.8):
        d = rounded_hexagon_distance(gx, gy, vertex, k)
        jumps.append(max(np.abs(np.diff(d, axis=0)).max(), np.abs(np.diff(d, axis=1)).max()) / step)
        homogeneous.append(abs(rounded_hexagon_distance(2.5 * gx, 2.5 * gy, vertex, k) - 2.5 * d).max())
        ox, oy = rounded_hexagon_vertices(17.0, k, vertex)
        on_outline.append(abs(rounded_hexagon_distance(ox, oy, vertex, k) - 17.0).max())
        reach = 17.0 * (2.0 * (1.0 - k) / SQRT3 + k)
        corner.append(abs(rounded_hexagon_distance(reach * np.cos(np.radians(vertex)), reach * np.sin(np.radians(vertex)), vertex, k) - 17.0))
    results.append((max(ends + homogeneous + on_outline + corner) < 1e-9 and max(jumps) < 1.0 + 1e-9,
                    "the rounded hexagon gives the regular hexagon at kappa = 0 and the circle at kappa = 1 to %.0e, changes by at most %.3f "
                    "of the step between neighboring points, scales with the point and lies on its outline and its corners to %.0e"
                    % (max(ends), max(jumps), max(homogeneous + on_outline + corner))))
    # the logistic hexagon, on a noisy synthetic one with rounded corners whose orientation lies 12 degrees from the start
    scale = 3.0
    n = int(2 * CROP_HALF_UM * scale) + 1
    cen = (0.5 * n + 2.3, 0.5 * n - 1.6)
    truth = (150.0, cen[0], cen[1], 14.0 * scale, 1.5 * scale, vertex + 12.0, 0.4)
    rng = np.random.default_rng(5)
    yy, xx = np.indices((n, n), dtype=float)
    img = logistic_hexagon_image(xx, yy, *truth) + rng.normal(0.0, 3.0, (n, n))
    valid = np.ones((n, n), bool)
    valid[150:154, 160:166] = False
    synthetic = analysis(img, valid, dict(px_per_um=scale, vertex_deg=vertex, center_px=(0.5 * n, 0.5 * n)))
    f, starts, jack = synthetic["f"], synthetic["starts_sharp"], synthetic["jack"]
    dc = np.hypot(f[1] - cen[0], f[2] - cen[1]) / scale
    spread = max(t for _, t, _ in starts) - min(t for _, t, _ in starts)
    rho_err = jackknife_error(jack["rounded"][:, 6] * jack["rounded"][:, 3]) / scale
    rms = synthetic["rms"]
    results.append((abs(f[0] / truth[0] - 1) < 0.01 and dc < 0.05 and abs(f[3] / truth[3] - 1) < 0.01 and abs(f[4] / truth[4] - 1) < 0.03
                    and abs(f[5] - truth[5]) < 0.2 and abs(f[6] - truth[6]) < 0.03 and spread < 0.2 and rho_err < 0.3
                    and rms["logistic_hexagon"] < 1.02 * 100.0 * 3.0 / 150.0 < rms["logistic_hexagon_sharp"] - 0.2,
                    "the rounded logistic hexagon fitted to a noisy synthetic one returns H %.2f (150), r0 %.3f um (14), s %.3f um (1.5), "
                    "kappa %.3f (0.4), rho %.2f +- %.2f um (5.6), orientation %.2f degrees (%.2f), its center within %.3f um; the sharp "
                    "one finds the same orientation from the three starts to %.2f degrees and leaves %.2f percent of the peak against %.2f, "
                    "the noise being 2 percent"
                    % (f[0], f[3] / scale, f[4] / scale, f[6], f[6] * f[3] / scale, rho_err, f[5], truth[5], dc, spread,
                       rms["logistic_hexagon_sharp"], rms["logistic_hexagon"])))
    side = np.radians(truth[5] + 30.0)
    radii = [level_radius(truth[3], truth[4], q) for q in (0.9, 0.5, 0.1)]
    levels = [logistic_hexagon_image(cen[0] + r * np.cos(side), cen[1] + r * np.sin(side), *truth) / truth[0] for r in radii]
    tip = np.radians(truth[5])
    tips = [logistic_hexagon_image(cen[0] + r * (2.0 * (1.0 - truth[6]) / SQRT3 + truth[6]) * np.cos(tip),
                                   cen[1] + r * (2.0 * (1.0 - truth[6]) / SQRT3 + truth[6]) * np.sin(tip), *truth) / truth[0] for r in radii]
    results.append((np.allclose(levels, (0.9, 0.5, 0.1), atol=1e-9) and np.allclose(tips, (0.9, 0.5, 0.1), atol=1e-9)
                    and np.isnan(level_radius(1.0, 1.0, 0.9)),
                    "the rounded logistic hexagon is at %.3f, %.3f and %.3f of its height on the rounded hexagons of inscribed radii "
                    "r0 - s ln 9, r0 and r0 + s ln 9, along the midpoints of their sides and through their corners, and has no hexagon at 90 "
                    "percent when r0 < s ln 9" % tuple(levels)))
    # the three-dimensional figure: its plate, cut by a frame nearer than its radius above and below the center
    fshape, fc = (90, 260), (131.0, 30.0)
    px, py, pc, pr = plate(fc, fshape, scale)
    rim, rim_c, rim_r = np.hypot(px[-1], py[-1]), pc[-1], pr[-1]
    in_frame = np.all((pc > -1e-9) & (pc < fshape[1] - 1 + 1e-9) & (pr > -1e-9) & (pr < fshape[0] - 1 + 1e-9))
    to_edge = np.min([np.abs(rim_c), np.abs(rim_c - fshape[1] + 1), np.abs(rim_r), np.abs(rim_r - fshape[0] + 1)], axis=0)
    on_rim = np.all((np.abs(rim - SURFACE_RADIUS_UM) < 1e-9) | (to_edge < 1e-9))
    up = np.allclose(pc, fc[0] + px * scale) and np.allclose(pr, fc[1] - py * scale)
    cut_share = np.mean(rim < SURFACE_RADIUS_UM - 1e-9)
    results.append((in_frame and on_rim and up and np.hypot(px, py).max() < SURFACE_RADIUS_UM + 1e-9 and 0.2 < cut_share < 0.8,
                    "the plate of the three-dimensional figure stays within %g um of its center and within the frame, its rim lies on its "
                    "circle or on the frame, which cuts %.0f percent of it, and its y axis points up the photograph"
                    % (SURFACE_RADIUS_UM, 100 * cut_share)))
    # its surfaces and floor maps, on the noiseless synthetic logistic hexagon: the photograph shown as taken (y up) puts the vertices of
    # the hexagons along -theta in the axes, and the photograph averaged over blocks lies on the model
    clean = dict(synthetic, data=logistic_hexagon_image(xx, yy, *truth), valid=np.ones((n, n), bool), f=np.array(truth),
                 center=(truth[1], truth[2]), peak=truth[0])
    sx, sy, (s_photo, _, s_hex) = surfaces(clean)
    fx, fy, (f_photo, _, f_hex) = floor_maps(clean)

    def in_axes(x, y, mirror=1.0):
        return special.expit((truth[3] - rounded_hexagon_distance(x, mirror * y, -truth[5], truth[6]) * scale) / truth[4])
    orient = max(np.max(np.abs(s_hex - in_axes(sx, sy))), np.max(np.abs(f_hex - in_axes(fx, fy))))
    mirrored = np.max(np.abs(s_hex - in_axes(sx, sy, -1.0)))
    s_rms, f_rms = (float(np.sqrt(np.nanmean((p - m) ** 2))) for p, m in ((s_photo, s_hex), (f_photo, f_hex)))
    results.append((orient < 1e-9 and mirrored > 0.1 and s_rms < 3e-3 and f_rms < 3e-3,
                    "the surface and the floor map of a logistic hexagon have its vertices along -theta in the axes, y up, to %.0e (the "
                    "mirror image differs by %.2f), and the photograph averaged over blocks of %d pixels lies on the model within %.1e and "
                    "%.1e of the peak" % (orient, mirrored, max(1, int(round(SURFACE_BIN_UM * scale))), s_rms, f_rms)))
    # the shading, on a flat top on a cone: a level face keeps the color of the color bar, a face that slopes toward the light is lighter
    # and one that slopes away darker, in the color map and in one color alike, and a face with a corner left out is transparent
    import matplotlib
    cmap = camera_colormap(150.0, 0.0, 1.0)[0]
    holed = 0.8 * np.clip((20.0 - np.hypot(sx, sy)) / 6.0, 0.0, 1.0)           # a flat top on a cone, on a flat floor
    holed[12, 40] = np.nan
    corners = np.stack([holed[1:, 1:], holed[:-1, :-1], holed[1:, :-1], holed[:-1, 1:]])
    level = (np.ptp(corners, axis=0) < 1e-12) & np.isfinite(corners).all(axis=0)
    gap = np.isfinite(corners).all(axis=0)
    slope = gap & ~level
    light = light_vector()
    # the slope of the cone faces the light where the face lies, seen from the center, within 25 degrees of the azimuth of the light, and
    # faces away from it where it lies more than 120 degrees from it
    phi = np.arctan2(sy[:-1, :-1] + sy[1:, 1:], sx[:-1, :-1] + sx[1:, 1:])
    side = (np.cos(phi) * light[0] + np.sin(phi) * light[1]) / np.hypot(light[0], light[1])
    toward, away = slope & (side > np.cos(np.radians(25.0))), slope & (side < np.cos(np.radians(120.0)))
    checks = []
    for tint in (None, HEXAGON_COLOR):
        colors = face_colors(sx, sy, holed, 1.0, cmap, tint)[:-1, :-1]
        bar = cmap(np.clip(np.nan_to_num(corners.mean(axis=0)), 0.0, 1.0)) if tint is None else \
            np.broadcast_to(matplotlib.colors.to_rgba(tint), colors.shape)
        brightness = colors[..., :3].sum(axis=-1) - bar[..., :3].sum(axis=-1)
        checks.append(level.sum() > 100 and np.allclose(colors[level], bar[level], atol=1e-12) and np.all(brightness[toward] > 0)
                      and np.all(brightness[away] < 0) and np.all((colors[gap][:, :3] >= 0) & (colors[gap][:, :3] <= 1))
                      and np.all(colors[~gap][:, 3] == 0.0))
    results.append((all(checks) and toward.sum() > 50 and away.sum() > 50,
                    "the shading keeps the color of the color bar on %d level faces, lightens the %d faces of a cone that slope toward the "
                    "light and darkens the %d that slope away, in the color map and in one color, and leaves transparent the %d faces "
                    "around a point left out" % (level.sum(), toward.sum(), away.sum(), np.sum(~gap))))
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
    for label, path in (("the image of the whole facet", WIDE_FILE),):
        img = np.asarray(Image.open(APPARATUS / path).convert("L"), float)
        center, radius = cal[path]["center_px"], cal[path]["cladding_radius_px"]
        # beyond the kagome region (64 um of 158), whose edge is the steepest in the image of the end face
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
    # the photograph of the test fiber: its stated apices on the walls of the core, and a processing that changes nothing outside the disk
    # of the fringes but by the illumination factor and the stretch, and inside it only in the bands of the fringes it removes
    f = cal[FLIR_FILE]
    raw = np.asarray(Image.open(APPARATUS / "unfiltered" / FLIR_FILE).convert("L"), float)
    high = ndimage.gaussian_filter(raw, 2.0) - ndimage.gaussian_filter(raw, 30.0)
    c, r_in = f["core_center_px"], f["core_inscribed_radius_px"]
    off = []
    for ax_, ay_ in f["core_apices_px"]:
        t = np.arctan2(ay_ - c[1], ax_ - c[0])
        rr = np.arange(0.8 * r_in, 1.2 * r_in, 0.25)
        prof = ndimage.map_coordinates(high, [c[1] + rr * np.sin(t), c[0] + rr * np.cos(t)], order=1)
        off.append(rr[np.argmax(prof)] / r_in - 1.0)
    results.append((list(Image.open(APPARATUS / "unfiltered" / FLIR_FILE).size) == f["size_px"] and np.max(np.abs(off)) < 0.03,
                    "in %s the bright wall of the core crosses the ray through each of the six stated apices within %.1f percent of the "
                    "stated inscribed radius, %.1f pixels or %.2f um at %.4f pixels per um"
                    % (FLIR_FILE, 100 * np.max(np.abs(off)), r_in, r_in / f["px_per_um"], f["px_per_um"])))
    processed, steps, record = test_fiber_processing(raw, f)
    low, top = steps["levels"]
    expected = np.clip((steps["smooth"] / steps["illumination"] - low) / (top - low), 0.0, 1.0) * 255.0
    outside = steps["region"] == 0.0
    change = steps["defringed"] - raw
    spectrum = np.abs(np.fft.fft2(np.where(steps["region"] > 0, change, 0.0))) ** 2
    fy, fx = np.meshgrid(np.fft.fftfreq(raw.shape[0]), np.fft.fftfreq(raw.shape[1]), indexing="ij")
    bands = np.zeros(raw.shape, bool)
    width = CAMERAS["flir"]["fringe"]["band_width_cycles_per_px"]
    every = [k for q in record["step_1_fringes"]["passes_wave_vectors_cycles_per_px"] for k in q]
    for k in every:
        s_k = min(width, np.hypot(*k) / 6.0)
        for sign in (1, -1):
            bands |= np.hypot(fx - sign * k[0], fy - sign * k[1]) < 3.0 * s_k
    share = spectrum[bands].sum() / spectrum.sum()
    results.append((np.abs(change)[outside].max() < 1e-9 and np.abs(processed - expected).max() < 1e-9 and share > 0.9,
                    "the fringe filter leaves every pixel of %s outside the disk of the fringes as recorded, and inside it puts %.0f percent "
                    "of the power of its change within three band widths of the %d fringes it removes" % (FLIR_FILE, 100 * share, len(every))))
    # the reduction of the noise, on rings of 2 counts like those of the dust specks over a level of 100 counts with the shot noise of the
    # camera: it keeps their contrast and lowers the noise
    yy, xx = np.indices((201, 201), dtype=float)
    rings = 100.0 + 2.0 * np.cos(2.0 * np.pi * np.hypot(xx - 100.3, yy - 99.6) / 6.0) * np.exp(-np.hypot(xx - 100.3, yy - 99.6) / 40.0)
    noisy = rings + np.random.default_rng(7).normal(0.0, np.sqrt(0.018 * rings))
    clean, _ = denoise(noisy)
    kept = ring_contrast(clean, (100.3, 99.6)) / ring_contrast(rings, (100.3, 99.6))
    before, after = noise_level(noisy - rings), noise_level(clean - rings)
    results.append((0.85 < kept < 1.02 and after < 0.7 * before,
                    "the reduction of the noise keeps %.3f of the contrast of synthetic rings of 2 counts and 6 pixels over a level of 100 "
                    "counts, and lowers their noise from %.2f to %.2f counts" % (kept, before, after)))
    # the stored photographs of the guided light: no pixel saturated, so that the flat top of the light is not a clipping by the camera
    for path in sorted(DATA.glob("*.json")):
        record = json.loads(path.read_text(encoding="utf-8"))
        counts, valid = decode(Image.open(DATA / record["photograph"]))
        results.append((valid.all() and counts.max() < 255.0,
                        "the stored photograph %s of the guided light has no saturated pixel, and its brightest pixel after the "
                        "fringe filter reads %.1f of 255 counts" % (record["photograph"], counts.max())))
    for ok, text in results:
        print(("PASS " if ok else "FAIL ") + text)
    return 0 if all(ok for ok, _ in results) else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", nargs="?", choices=["face", "test-fiber", "prepare", "profile"], help="the figure or the data to write")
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
    elif args.command == "test-fiber":
        test_fiber()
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
