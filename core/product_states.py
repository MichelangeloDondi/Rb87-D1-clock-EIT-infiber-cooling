"""An independent program for one atom at rest in a site of the lattice, against which chapters 11 and 17 compare core.d1. It shares only the measured constants with the other modules.

The internal states are products of the electron spin S = 1/2, the nuclear spin I = 3/2 and, in 5P, the orbital angular momentum L = 1, all quantized along the fiber axis z. The magnetic field is a
vector. The light travels along +z or -z, and its electric field acts on L alone. The selection rules, the strengths of the hyperfine lines and the polarization about the field are therefore results
of the diagonalization. The axial levels come from the plane waves of the potential U sin^2(k_t z).

The probe on F = 1 and the control on F = 2 are coherent. Every other coupling is eliminated for its tone, with the amplitudes of all the excited sublevels added (F. Reiter and A. S. Sorensen, Phys.
Rev. A 85, 032111 (2012)). With keep the excited sublevels stay in the density matrix for the probe and the control, otherwise these two are eliminated together in the same way. The generator of
the density matrix is a dense matrix, and its exponential gives the state after the cooling. Energies are in MHz, times in us, lengths in um and fields in G."""
import numpy as np
import scipy.linalg as sl

import config
from . import constants as C, polarizability

LINES = {"D1": (C.LEVELS["5P1/2"], C.D1, 0.5), "D2": (C.LEVELS["5P3/2"], C.D2, 1.5)}


def spin(j):
    """J_x, J_y and J_z in the basis m = j, j - 1, ..., -j"""
    m = np.arange(j, -j - 1, -1)
    up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1).astype(complex)
    return np.array([(up + up.T) / 2, (up - up.T) / 2j, np.diag(m)])


def product(*parts):
    out = np.eye(1)
    for p in parts:
        out = np.kron(out, p)
    return out


def dot(a, b):
    return sum(x @ y for x, y in zip(a, b))


L_, S_, I_ = spin(1.0), spin(0.5), spin(C.I_NUCLEAR)
NI, NG, LOWER = int(2 * C.I_NUCLEAR) + 1, 2 * (int(2 * C.I_NUCLEAR) + 1), int(2 * C.I_NUCLEAR)                   # the sublevels of the nucleus, of 5S1/2 and of its lower hyperfine level
SG, IG = np.array([product(s, np.eye(NI)) for s in S_]), np.array([product(np.eye(2), i) for i in I_])      # of 5S1/2
RAISE = [product(np.eye(3)[:, [k]], np.eye(NG)) for k in range(3)]                                         # |L = 1, m_L><L = 0| for m_L = +1, 0, -1. The two spins stay as they are


def twist():
    """the vector part of the light shift of 5S1/2 over its scalar part for circular lattice light and g_F m_F = 1, from the two D lines with the terms that rotate against the light"""
    f, (a, b) = 1e-12 * C.C / (1e-9 * config.TRAP_WAVELENGTH_NM), [1e-12 * q["f_Hz"] for q in (C.D1, C.D2)]
    return ((1 / (b - f) - 1 / (b + f)) - (1 / (a - f) - 1 / (a + f))) / (2 / (b - f) + 2 / (b + f) + 1 / (a - f) + 1 / (a + f))


def ground(field, U):
    """energies and eigenvectors (columns) of 5S1/2 in the field vector (G) at the depth U (MHz), in lattice light with the circular part config.LATTICE_CIRCULAR about z"""
    p = C.LEVELS["5S1/2"]
    H = p["A_MHz"] * dot(IG, SG) + C.MU_B_MHZ_PER_G * sum(b * (p["g_J"] * s + C.G_I * i) for b, s, i in zip(field, SG, IG)) - U * (np.eye(NG) + 2 * config.LATTICE_CIRCULAR * twist() * SG[2])
    return np.linalg.eigh(H)


def excited(line, field, U):
    """energies and eigenvectors of 5P1/2 or 5P3/2 in the 24 product states, with the light shifts of a lattice polarized along x, or with the circular part config.LATTICE_CIRCULAR about z"""
    p, _, j = LINES[line]
    L, S, I = (np.array([product(*q) for q in qs]) for qs in ([(l, np.eye(2), np.eye(NI)) for l in L_], [(np.eye(3), s, np.eye(NI)) for s in S_], [(np.eye(3), np.eye(2), i) for i in I_]))
    w, v = np.linalg.eigh(dot(L, S))                                                                       # L.S = 1/2 in J = 3/2 and -1 in J = 1/2
    P = v[:, np.abs(w - (0.5 if j == 1.5 else -1.0)) < 1e-9]
    J, I = (np.array([P.conj().T @ a @ P for a in q]) for q in (L + S, I))
    alpha, one, IJ, jj, ii = polarizability.at(), np.eye(P.shape[1]), dot(I, J), j * (j + 1), C.I_NUCLEAR * (C.I_NUCLEAR + 1)
    along = 0.5 * (1 + np.sqrt(1 - config.LATTICE_CIRCULAR ** 2))                                          # the share of the intensity along x
    H = p["A_MHz"] * IJ + C.MU_B_MHZ_PER_G * sum(b * (p["g_J"] * a + C.G_I * i) for b, a, i in zip(field, J, I)) - U * (alpha.P12 if j == 0.5 else alpha.P32) / alpha.S * one
    if j == 1.5:
        H = H + p["B_MHz"] * (3 * IJ @ IJ + 1.5 * IJ - ii * jj * one) / (2 * C.I_NUCLEAR * (2 * C.I_NUCLEAR - 1) * j * (2 * j - 1)) - U * alpha.P32_tensor / alpha.S * (3 * along * J[0] @ J[0] + 3 * (1 - along) * J[1] @ J[1] - jj * one) / 3
    if config.LATTICE_CIRCULAR:
        H = H - U * config.LATTICE_CIRCULAR * polarizability.vector("5p1/2" if j == 0.5 else "5p3/2") / alpha.S * J[2] / j
    w, v = np.linalg.eigh(H)
    return w, P @ v


class Site:
    """the N lowest axial levels of a site of the potential U sin^2(k_t z), on a grid"""

    def __init__(self, U, N, nm=1064.0, points=1201):
        k = 2 * np.pi / (1e-3 * nm)
        n = np.arange(-40, 41)
        H = np.diag(4 * n ** 2 * C.H / (2 * C.MASS * (1e-9 * nm) ** 2) * 1e-6 + U / 2) - U / 4 * (np.eye(81, k=1) + np.eye(81, k=-1))
        w, v = np.linalg.eigh(H)
        self.z = np.linspace(-np.pi / (2 * k), np.pi / (2 * k), points)
        self.E, self.psi = w[:N], np.exp(2j * k * np.outer(self.z, n)) @ v[:, :N]
        self.dz = np.gradient(self.z)
        self.psi /= np.sqrt(np.sum(np.abs(self.psi) ** 2 * self.dz[:, None], axis=0))

    def kick(self, q):
        """<n| exp(i q z) |m>"""
        return self.psi.conj().T @ ((np.exp(1j * q * self.z) * self.dz)[:, None] * self.psi)


def generator(line, field, U, tones, probe, control, N, keep=False, nodes=5):
    """(generator in 1/us, site, eigenvectors of 5S1/2, number of internal states). tones is a list of (frequency from the line, amplitude of sigma+, amplitude of sigma-, direction): the amplitudes are
    the Rabi frequencies about the fiber axis of a transition that takes m_L from 0 to +1 or to -1"""
    _, d, _ = LINES[line]
    (Eg, vg), (Ee, ve) = ground(field, U), excited(line, field, U)
    site, k, gamma, n = Site(U, N), 2 * np.pi / (1e-3 * d["wavelength_nm"]), d["gamma_MHz"], NG + (len(Ee) if keep else 0)
    r, one = [ve.conj().T @ R @ vg for R in RAISE], np.eye(N)
    F = np.arange(NG) < LOWER, np.arange(NG) >= LOWER                                                                # the sublevels of F = 1 come first in energy
    v = [0.5 * (plus * r[0] + minus * r[2]) for f, plus, minus, s in tones]
    a = [q / (t[0] - (Ee[:, None] - Eg[None, :]) + 0.5j * gamma) for q, t in zip(v, tones)]                # the amplitude of every excited sublevel for every ground sublevel
    pair = [(probe, 0), (control, 1)]
    groups = ([] if keep else [pair]) + [[(j, i)] for j in range(len(tones)) for i in (0, 1) if (j, i) not in pair]
    frame = np.where(F[0], Eg + tones[probe][0], Eg + tones[control][0])
    frame = np.concatenate([frame, Ee]) if keep else frame
    H = product(np.diag(frame - frame[-1]), one).astype(complex) + product(np.eye(n), np.diag(site.E))

    def block(M, rows, columns):
        """the matrix M between two sets of internal states, in the whole space"""
        out = np.zeros((n, n), complex)
        out[rows, columns] = M
        return out
    G, X = slice(0, NG), slice(NG, None)
    u, w = np.polynomial.legendre.leggauss(nodes)
    pattern = [3 / 8 * (1 + u ** 2), 3 / 4 * (1 - u ** 2), 3 / 8 * (1 + u ** 2)]                          # of the emission of the dipoles m_L = +1, 0 and -1, over the cosine u of the angle from the fiber
    jumps = []

    def emit(parts, rows=G):
        """the jumps of a photon: over its dipole, its direction and the ground level in which the atom ends. parts lists (excited amplitudes, wave number of the absorbed photon)"""
        for c in range(3):
            for un, wn, f in zip(u, w, pattern[c]):
                for end in F:
                    jumps.append(np.sqrt(2 * np.pi * gamma * wn * f) * sum(product(block((end[:, None] * r[c].conj().T) @ q, G, rows), site.kick((s - un) * k)) for q, s in parts))
    for group in groups:
        parts = [(v[j] * F[i], a[j] * F[i], tones[j][3]) for j, i in group]
        shift = sum(product(block(p.conj().T @ q, G, G), site.kick((t - s) * k)) for p, _, s in parts for _, q, t in parts)
        H += (shift + shift.conj().T) / 2
        emit([(q, s) for _, q, s in parts])
    if keep:
        for j, i in pair:
            W = product(block(v[j] * F[i], X, G), site.kick(tones[j][3] * k))
            H += W + W.conj().T
        emit([(np.eye(len(Ee)), 0)], X)
    one = np.eye(n * N)
    B = -2j * np.pi * H - 0.5 * sum(J.conj().T @ J for J in jumps)
    L = np.kron(B, one) + np.kron(one, B.conj())
    for J in jumps:
        L += np.kron(J, J.conj())
    return L, site, vg, n


def tones(tones_):
    """the tones of core.d1 in the form of generator()"""
    return [(t.f_MHz, t.rabi0_MHz * (1 if t.q == 1 else t.opposite), t.rabi0_MHz * (1 if t.q == -1 else t.opposite), t.direction) for t in tones_]


def rates(line, field, U, tones_):
    """the rates (1/s) at which the tones take each ground sublevel (columns) to each other one (rows), in the order of their energies, summed over the tones, and the eigenvectors of 5S1/2"""
    (Eg, vg), (Ee, ve), gamma = ground(field, U), excited(line, field, U), LINES[line][1]["gamma_MHz"]
    r, out = [ve.conj().T @ R @ vg for R in RAISE], np.zeros((NG, NG))
    for f, plus, minus, _ in tones_:
        a = 0.5 * (plus * r[0] + minus * r[2]) / (f - (Ee[:, None] - Eg[None, :]) + 0.5j * gamma)
        for c in range(3):
            out += 2e6 * np.pi * gamma * np.abs(r[c].conj().T @ a) ** 2
    return out, vg


def names(vg, axis):
    """(F, m along the unit vector axis) of the sublevels of 5S1/2, in the order of their energies"""
    m = np.real(np.diag(vg.conj().T @ sum(a * (s + i) for a, s, i in zip(axis, SG, IG)) @ vg))
    return [(1 if i < LOWER else 2, int(round(q))) for i, q in enumerate(m)]


def beside(p, x, r_um, state, levels, T_uK, times_us):
    """<n> at times_us of an atom held at the distance r_um from the axis, in the light of the settings x of the problem p and from the sublevel state at the axial temperature T_uK: from the master equation of
    core.d1 (core) and from this program (second)"""
    from dataclasses import replace
    from . import cloud, manifold as MF
    s, site = p.settings(np.asarray(x, float)), cloud.Site(p, r_um)
    every, probe, control = s.tones(p.model_at(s.B_G))
    here, model = [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in every], site.model(s)
    L = model.build(here, probe, control, levels, eta=site.eta, nodes=4, secular=False)
    rho, t0, one, along = model.start(L, T_uK, state=state), 0.0, [], np.array([0.0, 0.0, 1.0])
    for t in times_us:
        rho, t0 = L.evolve_quick(rho, t - t0, order=12, tol=1e-9), t
        one.append(float(MF.occupation(L, rho)))
    G, own, vg, n = generator(p.line, s.B_G * along, p.U_MHz * site.p, tones(here), probe, control, levels)
    return dict(r_um=r_um, core=one, second=[cool(G, own, n, names(vg, along), state, T_uK, t)["n"] for t in times_us])


def cool(L, site, n, labels, start, T_uK, t_us):
    """<n> and the populations of the ground sublevels after the time t_us, from the thermal axial levels at T_uK in the sublevel start"""
    N = len(site.E)
    p = np.exp(-(site.E - site.E[0]) * 1e6 * C.H / (C.KB * T_uK * 1e-6))
    rho, i = np.zeros((n * N, n * N), complex), labels.index(start) * N
    rho[i:i + N, i:i + N] = np.diag(p / p.sum())
    d = np.real(np.diag((sl.expm(L * t_us) @ rho.ravel()).reshape(n * N, n * N))).reshape(n, N)[:NG]
    return dict(n=float(d.sum(0) @ np.arange(N) / d.sum()), ground={g: float(q) for g, q in zip(labels, d.sum(1) / d.sum())})
