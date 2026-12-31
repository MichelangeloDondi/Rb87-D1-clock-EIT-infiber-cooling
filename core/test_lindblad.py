"""Tests of core/lindblad.py: the stationary state of a driven two-level atom against its closed form, the resolvent and the time evolution
against a dense construction of the same generator, and the population lost by a recoil out of the kept levels."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.linalg import expm, solve
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import lindblad as LB, oscillator as osc
from core.checks import report, finish


def dense(model):
    """the generator as a d^2 x d^2 matrix, built column by column from model.apply"""
    d = model.d
    G = np.zeros((d * d, d * d), complex)
    for j in range(d * d):
        e = np.zeros(d * d, complex)
        e[j] = 1
        G[:, j] = model.apply(e.reshape(d, d)).ravel()
    return G


# a driven two-level atom: P_e = (Omega^2 / 4) / (Delta^2 + Gamma^2 / 4 + Omega^2 / 2)
G, Om, De = 1.0, 0.7, 0.4
H = np.array([[De, Om / 2], [Om / 2, 0]], complex)                      # ground at +Delta in the rotating frame, excited at 0
K = np.diag([0.0, G]).astype(complex)
two = LB.Lindblad(H, K, [([np.sqrt(G) * np.array([[0, 1], [0, 0]])], [(1.0, np.eye(1))])], (2, 1))
ss = two.stationary(np.diag([1.0, 0.0]).astype(complex), gamma=10.0)
pe = (Om ** 2 / 4) / (De ** 2 + G ** 2 / 4 + Om ** 2 / 2)
report("stationary state of a driven two-level atom", abs(ss[1, 1].real - pe) < 1e-12, "P_e %.12f against %.12f" % (ss[1, 1].real, pe))

# a three-level Lambda with motion, six levels: resolvent and evolution against the dense generator
N, eta, nu = 6, 0.3, 0.5
I3 = np.eye(3)
P = lambda i, j: np.outer(I3[i], I3[j])
H = np.kron(P(0, 0) + P(1, 1), 2.0 * np.eye(N)) + np.kron(I3, nu * osc.number(N))
for g, s, Om in ((0, -1, 0.3), (1, 1, 1.2)):
    c = np.kron(P(2, g), Om / 2 * osc.recoil(N, s * eta))
    H = H + c + c.conj().T
K = np.kron(P(2, 2), np.eye(N))
kernel = [(0.5, osc.recoil(N, -eta)), (0.5, osc.recoil(N, eta))]
lam = LB.Lindblad(H, K, [([np.sqrt(0.25) * P(0, 2), np.sqrt(0.75) * P(1, 2)], kernel)], (3, N))
Gd = dense(lam)
rho0 = np.kron(P(0, 0), np.diag(osc.thermal(N, 1.0))).astype(complex)
x = lam.resolvent(rho0, 3.0)
ref = solve(np.eye(N * N * 9) - 3.0 * Gd, rho0.ravel()).reshape(3 * N, 3 * N)
report("resolvent against the dense solve", np.linalg.norm(x - ref) / np.linalg.norm(ref) < 1e-10,
       "relative difference %.1e" % (np.linalg.norm(x - ref) / np.linalg.norm(ref)))
nop = np.kron(I3, osc.number(N))
for t in (0.5, 5.0, 50.0, 500.0):
    st = lam.evolve(rho0, [t], gamma=0.1 * t, m=40, tol=1e-4)[0]
    ref = (expm(t * Gd) @ rho0.ravel()).reshape(3 * N, 3 * N)
    dpop = np.abs(np.diag(st) - np.diag(ref)).max()
    dn = abs(np.trace(nop @ st) / np.trace(st) - np.trace(nop @ ref) / np.trace(ref)) / abs(np.trace(nop @ ref) / np.trace(ref))
    report("Krylov populations against the dense exponential at t = %g / Gamma" % t, dpop < 1e-4 and dn < 1e-4,
           "largest population difference %.1e, <n> relative %.1e" % (dpop, dn))
# the propagation in steps, which evolve_many uses where one Krylov space fails: with 12 vectors one space fails at t = 50 / Gamma, and the
# steps reach the dense result
t = 50.0
try:
    lam.evolve(rho0, [t], gamma=0.1 * t, m=12, tol=1e-6)
    single = "passes"
except LB.SolverError:
    single = "fails"
st = lam.march(rho0, t, m=12, tol=1e-6)
ref = (expm(t * Gd) @ rho0.ravel()).reshape(3 * N, 3 * N)
dpop = np.abs(np.diag(st) - np.diag(ref)).max()
report("propagation in steps against the dense exponential at t = %g / Gamma, where one space of 12 vectors fails" % t,
       single == "fails" and dpop < 1e-6, "one space %s; largest population difference in steps %.1e" % (single, dpop))
lam_s = LB.Lindblad(H, K, [([np.sqrt(0.25) * P(0, 2), np.sqrt(0.75) * P(1, 2)], kernel)], (3, N))
Gd = dense(lam_s)
w, v = np.linalg.eig(Gd)
i = np.argmin(np.abs(w))
ref = v[:, i].reshape(3 * N, 3 * N)
ref = ref / np.trace(ref)
ss = lam_s.stationary(rho0, gamma=1e3)
report("quasi-stationary state against the dense eigenvector, with loss", np.linalg.norm(ss - ref) < 1e-9 and abs(lam_s.loss_rate + w[i].real) < 1e-12, "difference %.1e, loss rate %.3e" % (np.linalg.norm(ss - ref), lam_s.loss_rate))
# a Krylov shift far shorter than the slowest relaxation, as at the edge of the beam with a weak probe: inverse iterations at that shift
# cannot separate the stationary state, and the solver refuses it without the iterations at SLOW_SHIFT_US, which reach it
slow = LB.SLOW_POLISH
LB.SLOW_POLISH = 0
try:
    lam_s.stationary(rho0, gamma=1e-3)
    without = "accepts it"
except LB.SolverError:
    without = "refuses it"
LB.SLOW_POLISH = slow
ss = lam_s.stationary(rho0, gamma=1e-3)
report("quasi-stationary state from a Krylov shift far shorter than the slowest relaxation, against the dense eigenvector",
       without == "refuses it" and np.linalg.norm(ss - ref) < 1e-9, "without the slow iterations the solver %s; difference %.1e"
       % (without, np.linalg.norm(ss - ref)))

# loss: an excited atom in the top kept level decays once; the trace lost is the recoil probability out of the kept levels
N, eta = 8, 0.4
H = np.kron(I3[:2, :2], osc.number(N)).astype(complex)
K = np.kron(np.diag([0.0, 1.0]), np.eye(N)).astype(complex)
kernel = [(0.5, osc.recoil(N, -eta)), (0.5, osc.recoil(N, eta))]
drop = LB.Lindblad(H, K, [([np.array([[0, 1], [0, 0]], complex)], kernel)], (2, N))
start = np.zeros((2 * N, 2 * N), complex)
start[2 * N - 1, 2 * N - 1] = 1
end = drop.evolve(start, [40.0], gamma=4.0, m=30)[0]
big = osc.recoil(60, eta)
p_out = 0.5 * np.sum(np.abs(big[N:, N - 1]) ** 2) + 0.5 * np.sum(np.abs(osc.recoil(60, -eta)[N:, N - 1]) ** 2)
report("a recoil out of the kept levels is loss", abs((1 - np.trace(end).real) - p_out) < 1e-9,
       "lost %.6f, expected %.6f" % (1 - np.trace(end).real, p_out))

# the block-diagonal solver against the full one: a Lambda system with motion whose excited state also decays to a fourth sublevel, from
# which a repumping jump returns the atom to |g2> with a recoil; the fourth sublevel is a block of its own
N, eta = 6, 0.3
I4 = np.eye(4)
P4 = lambda i, j: np.outer(I4[i], I4[j])
wz, D, Om_p, Om_c, G, Rr = 0.7, 6.0, 0.4, 2.0, 1.0, 0.3
probe = np.kron(P4(2, 0), Om_p / 2 * osc.recoil(N, -eta))
control = np.kron(P4(2, 1), Om_c / 2 * osc.recoil(N, eta))
H4 = (np.kron(np.diag([D + wz, D, 0.0, 0.0]), np.eye(N)) + np.kron(I4, wz * osc.number(N)) + probe + probe.conj().T + control
      + control.conj().T).astype(complex)
K4 = np.kron(np.diag([0.0, 0.0, G, Rr]), np.eye(N)).astype(complex)
kern = [(0.5, osc.recoil(N, -eta)), (0.5, osc.recoil(N, eta))]
kern_r = [(0.5, osc.recoil(N, 0.5 * eta)), (0.5, osc.recoil(N, 1.5 * eta))]
full = LB.Lindblad(H4, K4, [([np.sqrt(0.25 * G) * P4(0, 2), np.sqrt(0.5 * G) * P4(1, 2), np.sqrt(0.25 * G) * P4(3, 2)], kern),
                            ([np.sqrt(Rr) * P4(1, 3)], kern_r)], (4, N))
sub = lambda M, idx: M[np.ix_(np.concatenate([np.arange(i * N, (i + 1) * N) for i in idx]),
                              np.concatenate([np.arange(i * N, (i + 1) * N) for i in idx]))]
blocks = LB.BlockLindblad([3, 1], [sub(H4, [0, 1, 2]), sub(H4, [3])], [sub(K4, [0, 1, 2]), sub(K4, [3])],
                          [(0, 0, np.sqrt(0.25 * G) * np.outer(np.eye(3)[0], np.eye(3)[2]), 0),
                           (0, 0, np.sqrt(0.5 * G) * np.outer(np.eye(3)[1], np.eye(3)[2]), 0),
                           (1, 0, np.sqrt(0.25 * G) * np.eye(3)[2][None, :], 0),
                           (0, 1, np.sqrt(Rr) * np.eye(3)[1][:, None], 1)],
                          [([w for w, M in kern], [M for w, M in kern]), ([w for w, M in kern_r], [M for w, M in kern_r])], N)
rho_full = np.zeros((4 * N, 4 * N), complex)
rho_full[:N, :N] = np.diag(osc.thermal(N, 0.8))
x0 = blocks.from_blocks([sub(rho_full, [0, 1, 2]), sub(rho_full, [3])])
for t in (3.0, 30.0, 300.0):
    a_full = full.evolve(rho_full, [t], gamma=0.1 * t, m=40, tol=1e-4)[0]
    a_blk = blocks.evolve(x0, [t], gamma=0.1 * t, m=40, tol=1e-4)[0]
    diff = max(np.abs(sub(a_full, [0, 1, 2]) - blocks.block(a_blk, 0)).max(), np.abs(sub(a_full, [3]) - blocks.block(a_blk, 1)).max())
    off = np.abs(a_full[:3 * N, 3 * N:]).max()
    report("block-diagonal solver against the full solver at t = %g / Gamma, the off-diagonal blocks staying zero" % t, diff < 1e-9 and off < 1e-12,
           "largest difference %.1e, largest off-diagonal element %.1e" % (diff, off))

# a Krylov space that closes before its full size is invariant, and the evolution is then exact: a stationary state, and a coherence
# that only rotates, of a two-level system without decay
L2 = LB.Lindblad(np.diag([0.0, 1.0]).astype(complex), np.zeros((2, 2), complex), [], (2, 1))
still = np.diag([1.0, 0.0]).astype(complex)
report("a stationary state stays where it is when the Krylov space closes after one vector",
       all(np.allclose(x, still, atol=1e-12) for x in L2.evolve(still, [0.5, 1.0, 2.0])))
turn = np.full((2, 2), 0.5, complex)
exact = [np.array([[0.5, 0.5 * np.exp(1j * t)], [0.5 * np.exp(-1j * t), 0.5]]) for t in (0.5, 1.0)]
gap = max(np.abs(x - y).max() for x, y in zip(L2.evolve(turn, [0.5, 1.0]), exact))
report("a rotating coherence agrees with the exact evolution when the Krylov space closes early", gap < 1e-10, "%.1e" % gap)

# states that a matrix does not link are diagonalized apart, wherever they stand
rng = np.random.default_rng(5)
part = lambda n: rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)) - 3j * np.eye(n)
h, places = np.zeros((50, 50), complex), rng.permutation(50)
h[np.ix_(places[:20], places[:20])], h[np.ix_(places[20:], places[20:])] = part(20), part(30)
lam, S, Si = LB.eigen(h + 1e-16 * rng.normal(size=(50, 50)))
whole = np.linalg.eigvals(h)
report("eigen of two parts that are not linked gives the matrix and the eigenvalues of the whole", np.abs((S * lam) @ Si - h).max() < 1e-12 and np.abs(S[np.ix_(places[:20], places[20:])]).max() == 0
       and max(np.abs(whole - v).min() for v in lam) < 1e-11, "largest difference %.1e" % np.abs((S * lam) @ Si - h).max())
report("eigen refuses a matrix without a basis of eigenvectors", LB.eigen(np.array([[0.0, 1.0], [0.0, 0.0]]))[1] is None)
finish()
