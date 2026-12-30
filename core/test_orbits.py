"""Tests of core/orbits.py: the orbits against the harmonic limit and the uniform filling of an energy shell, the thermal weights, the rates
of Eq. (1) against a relaxation curve they must reproduce, the relaxation curve marched in time against the exact master equation of a small
system, the axial populations of the closure, and the integration of Eq. (1) along the orbits against the atoms at rest when every distance
from the axis has the same site."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import scipy.linalg as sla                                           # noqa: E402
from core import lindblad as LB, orbits as OB, parameters as par, trap   # noqa: E402
from core.checks import report, finish                                # noqa: E402

V, dV, curv, r_cut, a = OB.potential()
T_uK = par.STARTS["default"][0]

# the orbits: an orbit of small energy is harmonic, with the distance from the axis oscillating at twice the radial frequency
period, _ = OB.orbit(0.01, 0.0)
harmonic = np.pi / np.sqrt(OB.ACC * curv)
report("an orbit of small energy has the harmonic radial period pi/omega_r", abs(period / harmonic - 1) < 1e-4,
       "%.3f against %.3f us" % (period, harmonic))
# at one energy, the orbits of all angular momenta, each weighted by its radial period, fill the area V(r) < E uniformly: <r^2> = r_E^2/2
E = 0.6 * V(r_cut)
r_E = brentq(lambda r: V(r) - E, 0.0, a)
u, wu = np.polynomial.legendre.leggauss(12)
r_c = brentq(lambda r: V(r) + 0.5 * r * dV(r) - E, 1e-9, r_E)
ell_max = r_c * np.sqrt(r_c * dV(r_c) / OB.KIN)
shell = [OB.orbit(E, 0.5 * (x + 1) * ell_max) for x in u]
mean_r2 = sum(w * T * np.mean(r ** 2) for w, (T, r) in zip(wu, shell)) / sum(w * T for w, (T, _) in zip(wu, shell))
report("the orbits of one energy fill the area that the energy reaches uniformly, <r^2> = r_E^2 / 2 within 0.5 percent",
       abs(mean_r2 / (0.5 * r_E ** 2) - 1) < 5e-3, "%.3f against %.3f um^2" % (mean_r2, 0.5 * r_E ** 2))
# the thermal weights: positive, normalized, and below V(r_cut), where every orbit stays inside the cut, with the mean energy of the thermal
# distribution there (core/test_population.py tests the orbits above it)
rows, left = OB.thermal_orbits(T_uK)
w = np.array([q["weight"] for q in rows])
E = np.array([q["E_uK"] for q in rows])
below = E < V(r_cut)
dens = lambda e: brentq(lambda r: V(r) - e, 0.0, a) ** 2 * np.exp(-e / T_uK)
mean_E = quad(lambda e: e * dens(e), 0, V(r_cut), limit=200)[0] / quad(dens, 0, V(r_cut), limit=200)[0]
report("the orbit weights are positive and sum to one, and those below V(r_cut) give the mean thermal energy there within 0.1 percent",
       np.all(w > 0) and abs(w.sum() - 1) < 1e-12 and abs(w[below] @ E[below] / w[below].sum() / mean_E - 1) < 1e-3,
       "%.2f against %.2f uK" % (w[below] @ E[below] / w[below].sum(), mean_E))
report("the fractions left out lie between zero and one half", 0 < left["beyond"] < 0.5 and 0 < left["unbound"] < 0.5, str(left))

# the rates of Eq. (1): a relaxation curve with two exponentials and a loss, as local() tabulates it, is reproduced step by step
t = OB.CURVE_US
n_s, A1, A2, k1, k2, g = 0.05, 1.5, 0.6, 2e-3, 2e-2, 3e-6
n_t = n_s + A1 * np.exp(-k1 * t) + A2 * np.exp(-k2 * t)
dn = -k1 * A1 * np.exp(-k1 * t) - k2 * A2 * np.exp(-k2 * t)
rows_k = OB._monotone(n_t - n_s, dn, OB.FLOOR * (A1 + A2))
ek = (n_t - n_s)[rows_k]
q = dict(rows=rows_k, n_t=n_t, n_s=n_s, lost_t=1 - np.exp(-g * t), loss_per_us=g,
         w=np.interp(np.log(OB.EXCESS), np.log(ek), -dn[rows_k] / ek))
dt = 2.5
W, G = OB.step_rates(q, dt)
steps = np.arange(4000)
n, kept, worst = n_t[0], np.exp(-g * t[0]), 0.0
for i in steps:
    u_ = np.clip((np.log(max(n - n_s, OB.EXCESS[0])) - np.log(OB.EXCESS[0])) / np.log(OB.EXCESS[1] / OB.EXCESS[0]), 0, len(OB.EXCESS) - 1.000001)
    k_, h = int(u_), u_ - int(u_)
    n = n_s + (n - n_s) * np.exp(-((1 - h) * W[k_] + h * W[k_ + 1]) * dt)
    kept *= np.exp(-((1 - h) * G[k_] + h * G[k_ + 1]) * dt)
    tt = t[0] + (i + 1) * dt
    exact = n_s + A1 * np.exp(-k1 * tt) + A2 * np.exp(-k2 * tt)
    worst = max(worst, abs(n - exact) / exact)
report("Eq. (1) with the rates over a step reproduces a relaxation curve of two exponentials over 10 ms within 1e-4", worst < 1e-4,
       "largest relative difference %.1e" % worst)
report("and its fraction still trapped within 1e-6", abs(kept / np.exp(-g * (t[0] + len(steps) * dt)) - 1) < 1e-6)

report("and its loss rates are not negative, so that no atom is gained", G.min() >= 0, "smallest %.1e per us" % G.min())

# the relaxation curve marched in time (relaxation), against the exact master equation of a small system: g and e of one block, driven, with
# an axial frequency and a sideband coupling, and f in a block of its own; e decays to g and to f, and f is pumped back to g. A share leak of
# the decay of e from the top motional level goes to levels that are not kept, so that the system is closed for leak = 0
def small_system(leak, N=4):
    a_ = np.diag(np.sqrt(np.arange(1, N)), 1)
    wz, Om, De, eps, Gam, kap = 2.0, 0.3, 0.2, 0.05, 1.0, 0.1
    sx = np.array([[0.0, 1.0], [1.0, 0.0]])
    Hge = np.kron(np.array([[0, Om / 2], [Om / 2, De]]), np.eye(N)) + np.kron(np.eye(2), wz * a_.T @ a_) + eps * np.kron(sx, a_ + a_.T)
    Hf, Kge, Kf = wz * a_.T @ a_, np.kron(np.diag([0.0, Gam]), np.eye(N)), kap * np.eye(N)
    M = np.eye(N)
    M[-1, -1] = np.sqrt(1 - leak)
    kernels = [(np.array([1.0]), np.array([M])), (np.array([1.0]), np.array([np.eye(N)]))]
    jumps = [(0, 0, np.sqrt(0.7 * Gam) * np.array([[0, 1], [0, 0]]), 0), (1, 0, np.sqrt(0.3 * Gam) * np.array([[0, 1]]), 0),
             (0, 1, np.sqrt(kap) * np.array([[1], [0]]), 1)]
    L = LB.BlockLindblad([2, 1], [Hge, Hf], [Kge, Kf], jumps, kernels, N)
    E = lambda i, j: np.outer(np.eye(3)[i], np.eye(3)[j])
    Ls = [np.sqrt(0.7 * Gam) * np.kron(E(0, 1), M), np.sqrt(0.3 * Gam) * np.kron(E(2, 1), M), np.sqrt(kap) * np.kron(E(0, 2), np.eye(N))]
    Heff = sla.block_diag(Hge, Hf) - 0.5j * sla.block_diag(Kge, Kf)
    I = np.eye(3 * N)
    full = -1j * (np.kron(I, Heff) - np.kron(Heff.conj(), I)) + sum(np.kron(m.conj(), m) for m in Ls)   # on the columns of rho, stacked
    p0 = np.exp(-np.arange(N))
    rho_ge = np.zeros((2 * N, 2 * N), complex)
    rho_ge[:N, :N] = np.diag(p0 / p0.sum())
    rho0 = L.from_blocks([rho_ge, np.zeros((N, N))])
    exact = [(sla.expm(full * t) @ sla.block_diag(rho_ge, np.zeros((N, N))).ravel(order="F")).reshape(3 * N, 3 * N, order="F") for t in OB.CURVE_US]
    return OB.relaxation(L, rho0), np.array([np.real(np.diag(r)) for r in exact]), L, rho0


c, pops, _, _ = small_system(0.0)
report("a closed system loses no atom along its marched relaxation curve, to 1e-11 over 100 ms", np.max(np.abs(c["lost_t"])) < 1e-11,
       "largest fraction lost %.1e" % np.max(np.abs(c["lost_t"])))
for leak in (1e-3, 0.3):
    c, pops, _, _ = small_system(leak)
    lost = 1 - pops.sum(axis=1)
    report("with a leak of %g, the fraction lost rises monotonically and agrees with the exact one within 1e-4 of itself, and the populations "
           "within 1e-5" % leak, np.diff(c["lost_t"]).min() >= 0 and np.max(np.abs(c["lost_t"] / lost - 1)) < 1e-4
           and np.max(np.abs(c["pops"] - pops)) < 1e-5,
           "smallest step %.1e, differences %.1e and %.1e" % (np.diff(c["lost_t"]).min(), np.max(np.abs(c["lost_t"] / lost - 1)),
                                                              np.max(np.abs(c["pops"] - pops))))

# the curve of a small site in the whole space of its density matrices (exact_curve), against the same exact master equation; a generator
# that gains atoms, or that has an entry that is not finite, raises
class Changed:
    def __init__(self, L, change):
        self.L, self.change = L, change

    def __getattr__(self, name):
        return getattr(self.L, name)

    def apply(self, x):
        return self.change(self.L.apply(x), x)


def raises_exact(L, rho0):
    try:
        OB.exact_curve(L, rho0)
    except OB.LB.SolverError:
        return True
    return False


for leak in (0.0, 0.3):
    _, pops, L_, r_ = small_system(leak)
    e = OB.exact_curve(L_, r_)
    lost = 1 - pops.sum(axis=1)
    report("with a leak of %g, the curve in the whole space agrees with the exact master equation within 1e-10 in the populations and the "
           "fraction lost, at every time" % leak, np.max(np.abs(e["pops"] - pops)) < 1e-10 and np.max(np.abs(e["lost_t"] - lost)) < 1e-10
           and e["method"] == "exact", "differences %.1e and %.1e" % (np.max(np.abs(e["pops"] - pops)), np.max(np.abs(e["lost_t"] - lost))))


def nan_entry(y, x):
    y = y.copy()
    y[3] = np.nan
    return y


report("a generator that gains 1e-5 of the trace per unit time, or one with an entry that is not finite, raises",
       raises_exact(Changed(L_, lambda y, x: y + 1e-5 * x), r_) and raises_exact(Changed(L_, nan_entry), r_))

# the propagation of a Krylov space (propagate): each time on its own, the integral identity G I(t) = C(t) - C(0), and no filter, so that
# a projected generator that grows returns a huge or non-finite result for relaxation() to reject (the wall of the core at the corner
# (6, 5) of chapter 9's map, where the space of 90 vectors has a Ritz value of +51/us)
rng = np.random.default_rng(7)
W_ = rng.normal(size=(10, 10)) + 1j * rng.normal(size=(10, 10))
lam_ = -np.concatenate([[1e-9, 1e-5, 2e-3], np.geomspace(0.01, 40.0, 7)]) + 1j * rng.normal(scale=0.05, size=10)
G_ = W_ @ np.diag(lam_) @ np.linalg.inv(W_)
C1, _ = OB.propagate(G_, 0.7, [0.0, 1.0])
C2, I2 = OB.propagate(G_, 0.7, [0.0, 1.0, 105.87])
ident = max(np.max(np.abs(G_ @ I2[j] - (C2[j] - C2[0]))) for j in range(3)) / 0.7
lam_g = lam_.copy()
lam_g[5] = 51.0
G_g = W_ @ np.diag(lam_g) @ np.linalg.inv(W_)
Cg1, _ = OB.propagate(G_g, 0.7, [0.0, 1.0])
Cg2, _ = OB.propagate(G_g, 0.7, [0.0, 106.0])
report("a Krylov space propagates each time on its own, with G I(t) = C(t) - C(0), and a growing projection is returned as it is: "
       "huge at 1 us, not finite at 106 us", np.array_equal(C1[1], C2[1]) and ident < 1e-9 and np.linalg.norm(Cg1[1]) / 0.7 > 1e10
       and not np.all(np.isfinite(Cg2[1])), "identity %.1e, norm at 1 us %.1e" % (ident, np.linalg.norm(Cg1[1]) / 0.7))

# a time of the curve that no space keeps is reached through internal times: with every step longer than 300 us made to fail, the
# small system's curve still agrees with the exact one
_propagate = OB.propagate


def failing(G, beta, times):
    C, I = _propagate(G, beta, times)
    if max(times) > 300.0:
        C, I = np.full_like(C, np.nan), np.full_like(I, np.nan)
    return C, I


OB.propagate = failing
try:
    c, pops, _, _ = small_system(0.3)
finally:
    OB.propagate = _propagate
lost = 1 - pops.sum(axis=1)
inner = [sp for sp in c["spans"] if sp["internal"]]
report("with every step longer than 300 us failing, the curve is marched through internal times and agrees with the exact one within "
       "1e-4 in the fraction lost and 1e-5 in the populations", len(inner) > 0 and np.max(np.abs(c["lost_t"] / lost - 1)) < 1e-4
       and np.max(np.abs(c["pops"] - pops)) < 1e-5, "%d internal times, differences %.1e and %.1e"
       % (len(inner), np.max(np.abs(c["lost_t"] / lost - 1)), np.max(np.abs(c["pops"] - pops))))


def growing(G, beta, times):
    """finite but huge where a step is longer than 300 us, and by a factor that depends on the size of the space, as a spurious growing
    mode does"""
    C, I = _propagate(G, beta, times)
    if max(times) > 300.0:
        C, I = C * (1 + 1e9 * len(G)), I * (1 + 1e9 * len(G))
    return C, I


OB.propagate = growing
try:
    c, pops, _, _ = small_system(0.3)
finally:
    OB.propagate = _propagate
inner = [sp for sp in c["spans"] if sp["internal"]]
report("with every step longer than 300 us finite but huge, also in a closed space, no such step is kept and the curve agrees with "
       "the exact one as above",
       len(inner) > 0 and np.max(np.abs(c["lost_t"] / lost - 1)) < 1e-4 and np.max(np.abs(c["pops"] - pops)) < 1e-5,
       "%d internal times, differences %.1e and %.1e" % (len(inner), np.max(np.abs(c["lost_t"] / lost - 1)), np.max(np.abs(c["pops"] - pops))))

# the axial populations of the closure: normalized, and with the <n> of the atom, below, along and above the relaxation curve
N = 12
E_kHz = 300.0 * np.arange(N)
temps = lambda nbar: np.exp(-E_kHz / (300.0 / np.log(1 + 1 / nbar)))
thermal = lambda nbar: temps(nbar) / temps(nbar).sum()
n_curve = np.geomspace(1.2, 0.06, 30)
q = dict(N=N, n_s=0.05, rows=np.arange(30)[::-1], n_t=n_curve, P_s=thermal(0.05), P_t=np.array([thermal(v) for v in n_curve]),
         energies_kHz=E_kHz)
q["n_t"] = np.array([P @ np.arange(N) for P in q["P_t"]])
q["n_s"] = float(q["P_s"] @ np.arange(N))
P = OB.occupation_table(q, 14)
occ = OB.OCCUPATIONS[OB.OCCUPATIONS < 4.0]
P = P[:len(occ)]
report("the axial populations of the closure sum to one and give the <n> of the atom, from zero to four quanta",
       np.max(np.abs(P.sum(axis=1) - 1)) < 1e-9 and np.max(np.abs(P @ np.arange(14) - occ)) < 1e-6 * max(1.0, occ.max()),
       "largest differences %.1e and %.1e" % (np.max(np.abs(P.sum(axis=1) - 1)), np.max(np.abs(P @ np.arange(14) - occ))))

# the fraction lost of a relaxation curve may fall within its own error and no further (lost_checked), checked on a passing and a failing case at
# the instance that raised at the lower corner of chapter 9's map: 1.7e-5 after 40 us, 4.2e-6 at 51 us, an accumulated error of 1.1e-5
t_lost = np.array([1.0, 10.0, 40.0, 51.0, 100.0, 1.0e3, 1.0e5])
f_lost = np.array([1.9e-7, 1.9e-6, 1.706e-5, 4.19e-6, 3.72e-5, 8.86e-4, 0.1031])
e_lost = np.array([0.0, 1.0e-8, 6.0e-6, 1.06e-5, 1.06e-5, 2.9e-5, 3.2e-5])
kept_curve = OB.lost_checked(f_lost, e_lost, 21.78)[0]
def raises(f, e):
    try:
        OB.lost_checked(f, e, 21.78)
    except OB.LB.SolverError:
        return True
    return False
report("a fall of the fraction lost within its accumulated error passes and is removed; without the error it raises, as does a fall "
       "three times larger", np.allclose(kept_curve, np.maximum.accumulate(f_lost)) and raises(f_lost, 0 * e_lost)
       and raises(np.where(t_lost == 51.0, 1.706e-5 - 3 * 1.287e-5, f_lost), e_lost),
       "curve kept %s" % (np.allclose(kept_curve, np.maximum.accumulate(f_lost)),))

# the integration along the orbits: when every distance has the same site, a moving atom relaxes as the atom at rest, whatever its orbit
# (here those of V alone; core/test_force.py tests the force of Eq. (2))
problem = OB.OrbitProblem(trap.depth_MHz(), levels=8, force=None)
x = np.array([1.70, -1.15, 1.0, -8.0, -990.0, -0.301, 0.05])
s = problem.settings(x)
local = OB.local(problem, s, 0.0, "default", 8)
problem.tables = lambda s, start="default": [local] * len(problem.radii)
times = [100.0, 1000.0, 10000.0]
res = problem.integrate(s, "default", times)
worst = max(np.max(np.abs(m - f) / f) for m, f in zip(res["n"], res["frozen_n"]))
report("with the same site at every distance, Eq. (1) along the orbits reproduces the atoms at rest within 2e-3 from 0.1 ms on",
       worst < 2e-3, "largest relative difference %.1e" % worst)
# the fraction still trapped is compared absolutely at every time, and the fraction lost after 10 ms relatively
trapped = max(np.max(np.abs(m - f)) for m, f in zip(res["kept"], res["frozen_kept"]))
lost = np.max(np.abs(res["kept"][-1] - res["frozen_kept"][-1]) / (1 - res["frozen_kept"][-1]))
report("and the fraction of atoms still trapped within 5e-6 at every time, the fraction lost after 10 ms within 0.2 percent of itself",
       trapped < 5e-6 and lost < 2e-3, "largest differences %.1e and %.1e" % (trapped, lost))
finish()
