"""Tests of core/lindblad.py: the stationary state of a driven two-level atom against its closed form, the resolvent and the time evolution
against a dense construction of the same generator, and the population lost by a recoil out of the kept levels."""
import os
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
lam_s = LB.Lindblad(H, K, [([np.sqrt(0.25) * P(0, 2), np.sqrt(0.75) * P(1, 2)], kernel)], (3, N))
Gd = dense(lam_s)
w, v = np.linalg.eig(Gd)
i = np.argmin(np.abs(w))
ref = v[:, i].reshape(3 * N, 3 * N)
ref = ref / np.trace(ref)
ss = lam_s.stationary(rho0, gamma=1e3)
report("quasi-stationary state against the dense eigenvector, with loss", np.linalg.norm(ss - ref) < 1e-9 and abs(lam_s.loss_rate + w[i].real) < 1e-12, "difference %.1e, loss rate %.3e" % (np.linalg.norm(ss - ref), lam_s.loss_rate))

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
finish()
