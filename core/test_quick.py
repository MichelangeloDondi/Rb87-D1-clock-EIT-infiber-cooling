"""Tests of the quick computations of the searches: the rational approximation of the exponential and the evolution that uses it
(core.lindblad), the relaxation curve from one Krylov space (core.orbits), the search with joint steps (core.search), and the refusal of
values that are not finite, on both lines, and the tables kept between runs (core.keep)."""
import glob
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import cloud, d1, keep, lindblad as LB, manifold as MF, orbits as OB, search as SE, trajectories as TR, trap
from core.checks import report, finish


def refuses(what, act, error):
    """PASS if act raises error"""
    try:
        act()
    except error as exc:
        report(what + " is refused", True, str(exc)[:80])
    else:
        report(what + " is refused", False)


x = -np.logspace(-4, 4, 400)
for order, bound in ((6, 3e-6), (8, 3e-8)):
    z, c = LB.exponential_poles(order)
    err = np.max(np.abs(np.real(sum(ck / (x - zk) for zk, ck in zip(z, c))) - np.exp(x)))
    report("the rational function of order %d approximates the exponential on the negative axis" % order, err < bound, "error %.1e" % err)

BLOCKS = (d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK)
POINTS = {"D1": [1.6575, -1.16175, -17.059, 25.775, -974.984, -0.30103, 0.0587], "D2": [1.4825, -1.38675, -12.059, 85.775, -218.734, -0.45103, 0.0587]}
for line, point in POINTS.items():
    p = d1.FieldProblem(trap.depth_MHz(), blocks=BLOCKS, line=line)
    p.sidebands = True
    s = p.settings(np.array(point))
    L = p.build(s, 8, 4)
    start = p.initial(L, "default")
    full, quick = L.evolve(start, [1e4], gamma=1e3)[0], L.evolve_quick(start, 1e4)
    a, b = MF.occupation(L, full), MF.occupation(L, quick)
    report("%s: the quick evolution gives <n> after 10 ms within 0.5 percent" % line, abs(b / a - 1) < 5e-3, "%.6f against %.6f" % (b, a))
    # an atom at rest on the axis of the cloud is the atom of the chapters on the axis, on both lines
    q = OB.OrbitProblem(trap.depth_MHz(), line=line)
    q.sidebands = True
    site = cloud.Site(q, 0.0)
    G = site.build(q.settings(np.array(point)), 8, 4)
    c = MF.occupation(G, G.evolve_quick(site.initial(G, "default"), 1e4))
    report("%s: an atom at rest on the axis of the cloud has the <n> of the atom on the axis" % line, abs(c / b - 1) < 1e-9, "%.8f, %.8f" % (c, b))
    r = 6.0
    slow, fast = OB.local(q, q.settings(np.array(point)), r, levels=8), OB.local(q.variant(quick=True), q.settings(np.array(point)), r, levels=8)
    k = int(np.argmin(np.abs(OB.CURVE_US - 1e4)))
    report("%s: at %g um the quick curve gives <n> after 10 ms within 2 percent" % (line, r), abs(fast["n_t"][k] / slow["n_t"][k] - 1) < 2e-2,
           "%.5f against %.5f" % (fast["n_t"][k], slow["n_t"][k]))

one, two = (OB.OrbitProblem(trap.depth_MHz(), line=line) for line in ("D1", "D2"))
report("the light of the D2 line has the larger Lamb-Dicke parameter in the cloud", abs(cloud.Site(two, 5.0).eta / cloud.Site(one, 5.0).eta
                                                                                       - d1.KC.D1["wavelength_nm"] / d1.KC.D2["wavelength_nm"]) < 1e-12)
report("and the larger recoil", TR.recoil_uK("D2") > TR.recoil_uK("D1"), "%.4f and %.4f uK" % (TR.recoil_uK("D2"), TR.recoil_uK("D1")))

# the search ------------------------------------------------------------------------------------------------------------------------------
valley = lambda y: float(np.log(1e-3 + (y[0] - 1.3) ** 2 + 2 * (y[1] + 0.7) ** 2 + 0.5 * (y[2] - 0.2) ** 2 + 0.1 * (y[0] - y[1]) ** 2))
lo, hi = [-5.0] * 3, [5.0] * 3
best, f, rec = SE.model_search(valley, [-2.0, 2.0, 1.0], [0.4] * 3, lo, hi, rounds=40, tol=1e-3)
report("the search finds the bottom of a quadratic valley", np.max(np.abs(best - [1.123, -0.612, 0.2])) < 0.03, "%s in %d evaluations" % (np.round(best, 3), rec["evaluations"]))
broken = lambda y: float("nan") if y[0] > 0 else valley(y)
best, f, rec = SE.model_search(broken, [-2.0, 2.0, 1.0], [0.4] * 3, lo, hi, rounds=20)
report("a value that is not finite never wins the search", best[0] <= 0 and np.isfinite(f), "x0 = %.3f" % best[0])
report("the lowest point of a noisy search skips a failed one", TR.lowest([0.2, float("nan"), -0.1]) == 2)
refuses("a noisy search without a finite point", lambda: TR.lowest([float("nan")] * 2), RuntimeError)

# the tables kept between runs --------------------------------------------------------------------------------------------------------------


def refused(*_):
    raise PermissionError("the file is open in another process")


@keep.kept("keep.py")
def doubled(k):
    return [k, 2 * k]


left = lambda: glob.glob(os.path.join(tempfile.gettempdir(), "eit_doubled_*.%d" % os.getpid()))
replace, os.replace = os.replace, refused
try:
    value = doubled(os.getpid())
finally:
    os.replace = replace
report("a kept table whose file another process reads still returns its value and leaves no part of a file", value == [os.getpid(), 2 * os.getpid()] and not left(), str(value))
calls = []
with tempfile.TemporaryDirectory() as folder:
    part = lambda count: keep.unit(folder, "part", dict(count=count), lambda: calls.append(count) or [count])
    values = part(1), part(1), part(2), part(2)
    aside = sorted(os.listdir(folder))
    near = [keep.unit(folder, "near", [x, dict(y=[x, 2])], lambda: calls.append(x) or [x]) for x in (0.1, 0.1 * (1 + 4e-16), 0.1 * (1 + 1e-6))]
report("a part whose inputs differ in the last digits, as between two processors, is read back", near[0] == near[1] == [0.1] and near[2] != [0.1], str(calls[2:]))
calls = calls[:2]
report("a part of a stage is read back for the same inputs and computed again for others", values == ([1], [1], [2], [2]) and calls == [1, 2] and aside == ["part.json", "part.old.json"], str(calls))
refuses("a fraction lost that is not finite", lambda: OB.lost_checked(np.array([0.0, np.nan]), np.zeros(2), 1.0), LB.SolverError)
finish()
