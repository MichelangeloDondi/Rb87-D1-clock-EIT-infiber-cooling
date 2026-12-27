"""An atom with three ground sublevels |1>, |2>, |3> and one excited sublevel |e>: a weak probe from |1> and two controls from |2> and |3>, the tripod. The closed forms of its excitation spectrum, and the whole density matrix with
and without the motion along the fiber. Chapter 44 compares both, and with them the atom with all its sublevels.

    D(x) = Delta + x + i Gamma / 2 - Omega_2^2 / 4x - Omega_3^2 / 4(x - s),     excitation = (Omega_1 / 2)^2 / |D(x)|^2                (1)

x is the two-photon detuning of the probe from the resonance with |2>, Delta the detuning of the first control above its transition, and s how far the two-photon resonance with |3> lies above that with |2>. The excitation
vanishes at x = 0 and at x = s. All frequencies are in MHz (over 2 pi)."""
import numpy as np
import scipy.linalg as sl

GAMMA = 5.75                                                       # the natural width of the D1 line


def amplitude(x, Delta, O2, O3=0.0, s=0.0, gamma=GAMMA):
    """D(x) of Eq. (1)"""
    x = np.asarray(x, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return Delta + x + 0.5j * gamma - O2 ** 2 / (4 * x) - (O3 ** 2 / (4 * (x - s)) if O3 else 0.0)


def excitation(x, Delta, O2, O3=0.0, s=0.0, gamma=GAMMA):
    """the excitation by a weak probe over that of a two-level atom on resonance"""
    return (0.5 * gamma) ** 2 / np.abs(amplitude(x, Delta, O2, O3, s, gamma)) ** 2


def rabi(Delta, shift):
    """the Rabi frequency of a control that shifts its sublevel by shift"""
    return 2 * np.sqrt(Delta * shift)


def resonances(Delta, d2, d3, s):
    """the two narrow resonances for the light shifts d2 and d3 of the controls, where the real part of D vanishes for |x| far below Delta, and their full widths over Gamma"""
    b = s + d2 + d3
    root = np.sqrt(b ** 2 - 4 * s * d2)
    x = np.array([(b - root) / 2, (b + root) / 2])
    return x, 1 / (Delta * (d2 / x ** 2 + (d3 / (x - s) ** 2 if d3 else 0.0)))


def recoil(eta, N, big=60):
    """<n| exp(i eta (a + a^+)) |m> for the N lowest levels of a harmonic site"""
    a = np.diag(np.sqrt(np.arange(1, big)), 1)
    return sl.expm(1j * eta * (a + a.T))[:N, :N]


def stationary(Delta, d2, d3=0.0, s=0.0, x=0.0, ratio=0.03, N=7, share=(0.4, 0.3, 0.3), eta=0.11, axial=0.30124, gamma=GAMMA, nodes=5):
    """the stationary density matrix with N axial levels of a harmonic site, for a probe along -z and controls along +z: dict(n, last, excited, ground), <n>, the population of the last level, that of the excited sublevel and those of
    the ground sublevels. d2 and d3 are the light shifts by the controls, ratio the Rabi frequency of the probe over that of the first control and share the branching of the decay. eta = 0 leaves the motion out"""
    tones = [(ratio * rabi(Delta, d2), -1), (rabi(Delta, d2), 1)] + ([(rabi(Delta, d3), 1)] if d3 else [])
    share = np.array(share[:len(tones)]) / sum(share[:len(tones)])
    N = N if eta else 1
    g, n, one = len(tones), (len(tones) + 1) * N, np.eye(N)        # the excited sublevel is the last one
    unit = lambda i, j: np.outer(np.eye(g + 1)[i], np.eye(g + 1)[j])
    H = np.kron(np.diag([Delta + x, Delta, Delta + s][:g] + [0.0]), one) + np.kron(np.eye(g + 1), np.diag(axial * np.arange(N)))          # in the frame that turns with the tones
    for i, (O, side) in enumerate(tones):
        W = 0.5 * O * np.kron(unit(g, i), recoil(side * eta, N))
        H = H + W + W.conj().T
    u, w = np.polynomial.legendre.leggauss(nodes)
    jumps = [np.sqrt(2 * np.pi * gamma * q * wn * 3 / 8 * (1 + un ** 2)) * np.kron(unit(i, g), recoil(-un * eta, N)) for i, q in enumerate(share) for un, wn in zip(u, w)]
    B, I = -2j * np.pi * H - 0.5 * sum(J.conj().T @ J for J in jumps), np.eye(n)
    L = np.kron(B, I) + np.kron(I, B.conj())
    for J in jumps:
        L += np.kron(J, J.conj())
    L[0], first = np.eye(n).ravel(), np.zeros(n * n)               # the norm in place of one of the equations, which depend on each other
    first[0] = 1.0
    p = np.real(np.diag(np.linalg.solve(L, first).reshape(n, n))).reshape(g + 1, N)
    return dict(n=float(p.sum(0) @ np.arange(N)), last=float(p.sum(0)[-1]), excited=float(p[g].sum()), ground=[float(v) for v in p[:g].sum(1)])


def cancelled(Delta, part, axial=0.30124, **more):
    """the lowest stationary <n> with one narrow resonance on the red sideband and the second dark point on the blue one, when the second control gives the share part of the light shift. part = 0 is the Lambda system"""
    values = []
    for k in (0.97, 1.0, 1.03):
        for m in (0.95, 1.0, 1.05) if part else (1.0,):
            values.append(stationary(Delta, (1 - part) * axial * k, 2 * part * axial * m, -axial, axial=axial, **more)["n"])
    return min(values)
