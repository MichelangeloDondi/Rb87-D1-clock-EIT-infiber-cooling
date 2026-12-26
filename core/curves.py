"""Smooth curves through computed points, with the shape that the physics predicts.

The model gives a quantity at some settings, and between them the quantity is smooth. draw() plots the points with their errors and one smooth curve, in the scales of the axes. The curve of points without an error passes
through all of them and has no extremum that they lack. That of points with an error is the flattest one that the errors allow. It may be bound to a shape: "falling", "rising", "minimum" (falling, then rising) or "maximum".
A shape is a statement on the physics, and follows() tests it: the smallest chi square of all curves of this shape against the number of the points.

Every figure passes through smooth() when core.style saves it: a line of the results whose corners would show on the page becomes the smooth curve through its points, or with error bars the curve of the simplest shape that
they allow (simplest). A line that is a
sequence of random or separate values keeps its corners when its gid is AS_COMPUTED."""
import numpy as np
from scipy.interpolate import Akima1DInterpolator, CubicSpline, PchipInterpolator, RBFInterpolator
from scipy.optimize import lsq_linear
from scipy.stats import chi2

AS_COMPUTED = "as computed"                                        # the gid of a line that stays as it is
CORNER_DEG, SEGMENT_PT, MOST_POINTS = 3.0, 1.5, 400                # a line of more points is dense enough
SHAPES = ("falling", "rising", "minimum", "maximum")
LEAST_ERROR = 0.01                                                 # the relative error of a point that is given without one, where a curve of a shape is fitted
BEYOND = 0.06                                                      # how far a fitted curve may pass the values at the points between them, over their range
COOLS = 3.0                                                        # a curve of <n> against the time that ends this many times lower is one of cooling, and falls


def _sorted(x, y, err=None):
    x, y = np.asarray(x, float), np.asarray(y, float)
    err = None if err is None else np.broadcast_to(np.asarray(err, float), y.shape)
    ok = np.isfinite(x) & np.isfinite(y)
    order = np.argsort(x[ok], kind="stable")
    return x[ok][order], y[ok][order], None if err is None else err[ok][order]


def _turns(v):
    """the number of extrema of a sequence"""
    d = np.sign(np.diff(v))
    d = d[d != 0]
    return int(np.sum(d[1:] != d[:-1]))


def through(x, y, xlog=False, ylog=False, count=300):
    """(x, y) of a smooth curve through the points without an extremum that they lack"""
    x, y, _ = _sorted(x, y)
    u, v = np.log(x) if xlog else x, np.log(y) if ylog else y
    if len(u) < 3:
        return x, y
    s, best = np.linspace(u[0], u[-1], count), None
    for make in (lambda: CubicSpline(u, v, bc_type="natural"), lambda: Akima1DInterpolator(u, v, method="makima"), lambda: PchipInterpolator(u, v)):
        best = make()(s)
        inside = all(min(a, b) - 0.04 * np.ptp(v) <= w <= max(a, b) + 0.04 * np.ptp(v) for w, a, b in zip(best, *(v[np.clip(np.searchsorted(u, s) + k, 0, len(u) - 1)] for k in (-1, 0))))
        if _turns(best) <= _turns(v) and inside:
            break
    return np.exp(s) if xlog else s, np.exp(best) if ylog else best


def surface(x, y, z, error=None, count=240):
    """a smooth surface of a positive quantity z[j, i] computed on the grid of the positive x[i] and y[j], over their logarithms: x, y and log10 z on a grid count times count. Without an error it passes through every
    value and has no extremum between them that they lack. With a relative error it is the thin plate that leaves deviations of this size"""
    u, v, w = np.log(np.asarray(x, float)), np.log(np.asarray(y, float)), np.log10(np.asarray(z, float))
    U, V = np.linspace(u[0], u[-1], count), np.linspace(v[0], v[-1], count)
    if error is None:
        W = PchipInterpolator(v, PchipInterpolator(u, w, axis=1)(U), axis=0)(V)
    else:
        at, fine = np.stack(np.meshgrid(u, v), -1).reshape(-1, 2), np.stack(np.meshgrid(U, V), -1).reshape(-1, 2)
        for smooth in np.geomspace(1.0, 1e-4, 17):                 # from the stiffest plate to one through every point
            f = RBFInterpolator(at, w.ravel(), kernel="thin_plate_spline", smoothing=smooth)
            if np.sqrt(np.mean((f(at) - w.ravel()) ** 2)) <= error / np.log(10):
                break
        W = f(fine).reshape(count, count)
    return np.exp(U), np.exp(V), W


def _basis(u, knots):
    """the values at u of the integrals from the first knot of the hat functions on the knots, for a function whose slope is linear between the knots"""
    out = np.zeros((len(u), len(knots)))
    for j in range(len(knots)):
        hat = np.zeros(len(knots))
        hat[j] = 1.0
        area = np.concatenate([[0.0], np.cumsum(0.5 * (hat[1:] + hat[:-1]) * np.diff(knots))])
        i = np.clip(np.searchsorted(knots, u, side="right") - 1, 0, len(knots) - 2)
        t = u - knots[i]
        slope = (hat[i + 1] - hat[i]) / (knots[i + 1] - knots[i])
        out[:, j] = area[i] + hat[i] * t + 0.5 * slope * t ** 2
    return out


def fit(x, y, err=None, shape=None, xlog=False, ylog=False, count=300):
    """(x, y, chi square) of the flattest curve of the shape that the errors allow. The chi square is the smallest one of the shape"""
    x, y, err = _sorted(x, y, err)
    u, v = np.log(x) if xlog else x, np.log(y) if ylog else y
    least = LEAST_ERROR * (np.ones(len(y)) if ylog else np.abs(y))
    sigma = least if err is None else np.maximum(err / y if ylog else err, 0.2 * least)
    s, w = (u - u[0]) / np.ptp(u), (v - np.mean(v)) / max(np.ptp(v), 1e-12)
    sigma = sigma / max(np.ptp(v), 1e-12)
    knots = np.linspace(0.0, 1.0, int(np.clip(2 * len(u), 9, 25)))
    A = np.column_stack([np.ones(len(s)), _basis(s, knots)]) / sigma[:, None]
    bend = np.column_stack([np.zeros(len(knots) - 1), np.diff(np.eye(len(knots)), axis=0) / np.sqrt(np.diff(knots))[:, None]])          # its square is the integral of the squared second derivative
    free, n = np.inf * np.ones(len(knots)), len(knots)
    signs = {None: [(-free, free)], "rising": [(np.zeros(n), free)], "falling": [(-free, np.zeros(n))]}
    if shape in ("minimum", "maximum"):
        bounds = [(np.where(np.arange(n) < j, -np.inf, 0.0), np.where(np.arange(n) < j, 0.0, np.inf)) for j in range(1, n)]
        bounds = [(np.where(a == b, a - 1e-12, a), b) for a, b in bounds]
        bounds = bounds if shape == "minimum" else [(-b, -a) for a, b in bounds]
    else:
        bounds = signs[shape]

    def solve(weight, low, high):
        r = lsq_linear(np.vstack([A, np.sqrt(weight) * bend]), np.concatenate([w / sigma, np.zeros(len(bend))]), bounds=(np.concatenate([[-np.inf], low]), np.concatenate([[np.inf], high])))
        return r.x, float(np.sum((A @ r.x - w / sigma) ** 2))
    tight = [solve(1e-6, *b) for b in bounds]
    k = int(np.argmin([q[1] for q in tight]))
    smallest, chosen = tight[k][1], tight[k][0]
    for weight in 10.0 ** np.arange(3.0, -6.1, -0.5):               # the flattest curve whose chi square stays below half of the number of the points, or within one of the smallest
        c, value = solve(weight, *bounds[k])
        if value <= max(0.5 * len(u), smallest + 1.0):
            chosen = c
            break
    t = np.linspace(0.0, 1.0, count)
    out, held = ((np.column_stack([np.ones(len(q)), _basis(q, knots)]) @ chosen) * max(np.ptp(v), 1e-12) + np.mean(v) for q in (t, s))
    beyond = BEYOND * np.ptp(held)
    if len(s) > 2 and (out.min() < held.min() - beyond or out.max() > held.max() + beyond):          # an extremum that no point supports
        t, out = through(s, held, count=count)
    at = u[0] + t * np.ptp(u)
    return np.exp(at) if xlog else at, np.exp(out) if ylog else out, smallest


def follows(x, y, err, shape, xlog=False, ylog=False):
    """(chi square, points, probability that points of this shape scatter more than these)"""
    value = fit(x, y, err, shape, xlog, ylog, count=5)[2]
    return value, len(x), float(chi2.sf(value, max(len(x) - 1, 1)))


LEAST_PROBABILITY = 0.02                                           # of the chi square of a shape that simplest() accepts


def simplest(x, y, err, xlog=False, ylog=False, count=300):
    """(x, y) of the curve of the simplest shape that the errors allow: rising or falling, then with one extremum, and otherwise the curve through the points"""
    for shape in SHAPES:
        cx, cy, value = fit(x, y, err, shape, xlog, ylog, count)
        if chi2.sf(value, max(len(np.asarray(x)) - 1, 1)) > LEAST_PROBABILITY:
            return cx, cy
    return through(x, y, xlog, ylog, count)


def draw(ax, x, y, err=None, shape=None, xlog=None, ylog=None, label=None, marker="o", ms=None, ls="-", lw=1.4, color=None, line=True, zorder=3, alpha=1.0, mfc=None, clip_on=True):
    """the points with their errors and a smooth curve in the scales of the axes, whose legend entry holds both. Set the scales first"""
    xlog, ylog = ax.get_xscale() == "log" if xlog is None else xlog, ax.get_yscale() == "log" if ylog is None else ylog
    px, py, pe = _sorted(x, y, err)
    if line and len(px) > 2:
        cx, cy = through(px, py, xlog, ylog) if pe is None and shape is None else simplest(px, py, pe, xlog, ylog) if shape is None else fit(px, py, pe, shape, xlog, ylog)[:2]
        ax.plot(cx, cy, color=color, ls=ls, lw=lw, zorder=zorder, alpha=alpha, clip_on=clip_on)
    elif line:
        ax.plot(px, py, color=color, ls=ls, lw=lw, zorder=zorder, alpha=alpha, clip_on=clip_on)
    if marker:
        style = dict(marker=marker, color=color, ls="none", zorder=zorder + 0.1, alpha=alpha, clip_on=clip_on, **({} if ms is None else dict(ms=ms)), **({} if mfc is None else dict(mfc=mfc)))
        if pe is None:
            ax.plot(px, py, **style)
        else:
            ax.errorbar(px, py, yerr=pe, elinewidth=0.8, capsize=0, **style)
    if label is not None:
        ax.plot([], [], color=color, ls=ls if line else "none", lw=lw, marker=marker, label=label, **({} if ms is None else dict(ms=ms)), **({} if mfc is None else dict(mfc=mfc)))


def corners(line):
    """the largest angle (degrees) between two neighboring segments of the line on the page, both longer than SEGMENT_PT, and the number of its points"""
    ax, scale = line.axes, 72 / line.figure.dpi
    xy = np.column_stack([np.asarray(line.get_xdata(orig=False), float), np.asarray(line.get_ydata(orig=False), float)])
    with np.errstate(all="ignore"):
        p = ax.transData.transform(xy) * scale
    box = ax.get_window_extent().bounds
    low, high = np.array(box[:2]) * scale - 20, (np.array(box[:2]) + np.array(box[2:])) * scale + 20
    p = p[np.all(np.isfinite(p) & (p > low) & (p < high), axis=1)]
    d = np.diff(p, axis=0)
    length = np.hypot(d[:, 0], d[:, 1])
    d, length = d[length > 1e-6], length[length > 1e-6]
    if len(d) < 2:
        return 0.0, len(p)
    u = d / length[:, None]
    angle = np.degrees(np.arccos(np.clip(np.sum(u[1:] * u[:-1], axis=1), -1, 1)))
    seen = np.minimum(length[1:], length[:-1]) > SEGMENT_PT
    return float(np.max(angle[seen])) if seen.any() else 0.0, len(p)


def _label(ax, axis):
    """the label of an axis, or that of a panel which shares it"""
    say, shared = (ax.get_xlabel, ax.get_shared_x_axes()) if axis == "x" else (ax.get_ylabel, ax.get_shared_y_axes())
    return say() or next((q for q in ((b.get_xlabel() if axis == "x" else b.get_ylabel()) for b in shared.get_siblings(ax)) if q), "")


def smooth(fig):
    """makes every line of the results in the figure smooth, and leaves drawings, dense lines and those with the gid AS_COMPUTED. <n> against the time of the cooling falls, whatever the scatter of the last points"""
    from matplotlib.container import ErrorbarContainer
    from matplotlib.lines import Line2D
    fig.canvas.draw()
    for ax in fig.axes:
        if ax.get_gid() == "decoration" or not ax.axison:
            continue
        bars = {id(c.lines[0]): c.lines[2] for c in ax.containers if isinstance(c, ErrorbarContainer) and c.lines[0] is not None and c.has_yerr and not c.has_xerr}
        for line in list(ax.get_lines()):
            if line.get_linestyle() in ("None", "none", "", " ") or not line.get_visible() or line.get_gid() == AS_COMPUTED or line.get_drawstyle() != "default" or line.get_transform() != ax.transData:
                continue
            x, y = np.asarray(line.get_xdata(orig=False), float), np.asarray(line.get_ydata(orig=False), float)
            angle, count = corners(line)
            if angle < CORNER_DEG or not 3 <= count <= MOST_POINTS or not (np.all(np.diff(x) > 0) or np.all(np.diff(x) < 0)):
                continue
            X, Y = ax.xaxis.get_transform(), ax.yaxis.get_transform()
            with np.errstate(all="ignore"):
                u, v = X.transform(x), Y.transform(y)
            ok = np.isfinite(u) & np.isfinite(v)
            if ok.sum() < 3:
                continue
            cools = "time" in _label(ax, "x") and "⟨n⟩" in _label(ax, "y") and x[ok][np.argmin(x[ok])] < x[ok].max() and y[ok][np.argmin(x[ok])] > COOLS * y[ok][np.argmax(x[ok])] > 0
            if id(line) in bars and bars[id(line)]:
                parts = bars[id(line)][0].get_segments()
                err = np.array([0.5 * (Y.transform(np.array([q[-1][1]]))[0] - Y.transform(np.array([max(q[0][1], 1e-3 * abs(q[-1][1]))]))[0]) if len(q) else np.nan for q in parts])
                keep = ok & np.isfinite(err) & (err > 0) if len(err) == len(ok) else ok
                bounded = len(err) == len(ok) and keep.sum() > 2
                cu, cv = fit(u[keep], v[keep], err[keep], "falling")[:2] if bounded and cools else simplest(u[keep], v[keep], err[keep]) if bounded else through(u[ok], v[ok])
            else:
                cu, cv = fit(u[ok], v[ok], None, "falling")[:2] if cools else through(u[ok], v[ok])
            new = Line2D(X.inverted().transform(cu), Y.inverted().transform(cv), color=line.get_color(), lw=line.get_linewidth(), alpha=line.get_alpha(), zorder=line.get_zorder(), clip_on=line.get_clip_on())
            new.set_linestyle(line.get_linestyle() if not getattr(line, "_unscaled_dash_pattern", None) or line._unscaled_dash_pattern[1] is None else line._unscaled_dash_pattern)
            new.set_solid_capstyle(line.get_solid_capstyle())
            ax.add_line(new)
            if line.get_marker() in ("None", "none", "", " ", None):
                line.set_visible(False)
            else:
                line.set_linestyle("none")
                line.set_zorder(line.get_zorder() + 0.01)
        for band in ax.collections:                                 # the bands of fill_between, with both edges
            paths = band.get_paths() if type(band).__name__ in ("PolyCollection", "FillBetweenPolyCollection") else []
            if len(paths) != 1 or band.get_gid() == AS_COMPUTED or band.get_transform() != ax.transData:
                continue
            V, X, Y = paths[0].vertices, ax.xaxis.get_transform(), ax.yaxis.get_transform()
            n = (len(V) - 3) // 2
            if len(V) != 2 * n + 3 or not 4 <= n <= 40:
                continue
            x, first, second = V[1:n + 1, 0], V[1:n + 1, 1], V[n + 2:2 * n + 2, 1][::-1]
            if not (np.all(np.diff(x) > 0) and np.allclose(V[n + 2:2 * n + 2, 0][::-1], x)):
                continue
            with np.errstate(all="ignore"):
                u, a, b = X.transform(x), Y.transform(first), Y.transform(second)
            if not (np.all(np.isfinite(u)) and np.all(np.isfinite(a)) and np.all(np.isfinite(b))):
                continue
            (cu, ca), (_, cb) = through(u, a), through(u, b)
            back = lambda v: np.column_stack([X.inverted().transform(cu), Y.inverted().transform(v)])
            band.set_verts([np.concatenate([back(ca), back(cb)[::-1]])])
