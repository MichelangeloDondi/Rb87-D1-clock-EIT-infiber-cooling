"""Independent tests of the method of the study: master equations written from scratch in this file, which uses none of the other modules. slowest() holds every internal
and motional coherence of an atom in a harmonic trap, driven by two beams, in the Fock basis with dense operators. chapter6() holds the sixteen sublevels of the D1 line
in the lattice site. The cases:

    chapter1(settings)   the stationary state of chapter 1 at its optimum
    chapter6(tones, ..)  the stationary state of chapter 6 for its four tones
    morigi()             the simulation with which G. Morigi, J. Eschner and C. H. Keitel proposed EIT cooling, Phys. Rev. Lett. 85, 4458 (2000), Fig. 3
    calcium(mode, pi, ..) the first demonstration, on one 40Ca+ ion: C. F. Roos et al., Phys. Rev. Lett. 85, 5547 (2000), and F. Schmidt-Kaler et al.,
                         Appl. Phys. B 73, 807 (2001), whose numbers are used here

Frequencies are angular. slowest() returns the stationary state and the rate of the slowest decay to it, from the eigenvalues of the generator next to zero."""
import itertools

import numpy as np
import scipy.constants as C
import scipy.sparse as sp
import scipy.sparse.linalg as sl

TWO_PI = 2 * np.pi
ISOTROPIC = lambda u: 0.5 + 0 * u                                  # the pattern of the emission against the cosine of its angle with the axis of the motion
SIGMA = lambda u: 3 * (1 + u ** 2) / 8                             # that of a circular dipole about this axis


def recoil(N):
    """the function exp[i e (a + a^dagger)] of e on N levels of the oscillator"""
    a = np.diag(np.sqrt(np.arange(1, N)), 1)
    w, V = np.linalg.eigh(a + a.T)
    return lambda e: (V * np.exp(1j * e * w)) @ V.conj().T


def slowest(internal, couplings, decays, nu, N, pattern, nodes=8):
    """(stationary density matrix, rate of the slowest decay) of the internal energies (rotating frame), the couplings (ground, excited, Rabi frequency, Lamb-Dicke
    parameter with its sign) and the decays (excited, ground, rate, Lamb-Dicke parameter), for a motion of frequency nu on N levels"""
    M, U = len(internal), recoil(N)
    unit = lambda i, j: np.outer(np.eye(M)[i], np.eye(M)[j])
    H = np.kron(np.diag(internal), np.eye(N)) + nu * np.kron(np.eye(M), np.diag(np.arange(N))) + 0j
    for g, e, rabi, eta in couplings:
        V = 0.5 * rabi * np.kron(unit(e, g), U(eta))
        H += V + V.conj().T
    u, w = np.polynomial.legendre.leggauss(nodes)
    jumps = [np.sqrt(rate * wi * pattern(ui)) * np.kron(unit(g, e), U(eta * ui)) for e, g, rate, eta in decays for ui, wi in zip(u, w)]
    n = M * N
    one, H, K = sp.identity(n, format="csr"), sp.csr_matrix(H), sp.csr_matrix(sum(J.conj().T @ J for J in jumps))
    small = lambda A: sp.csr_matrix(np.where(np.abs(A) > 1e-10 * np.abs(A).max(), A, 0))
    L = -1j * (sp.kron(one, H) - sp.kron(H.T, one)) - 0.5 * (sp.kron(one, K) + sp.kron(K.T, one)) + sum(sp.kron(small(J).conj(), small(J)) for J in jumps)
    scale = max(rate for _, _, rate, _ in decays)
    shift = 1e-10
    lu = sl.splu((L / scale + shift * sp.identity(n * n)).tocsc())
    start = np.random.default_rng(0).normal(size=n * n) + 0j
    values, vectors = sl.eigs(sl.LinearOperator(L.shape, lambda v: lu.solve(v), dtype=complex), k=4, which="LM", v0=start)
    rates = -(1 / values - shift).real * scale
    order = np.argsort(np.abs(rates))
    rho = vectors[:, order[0]].reshape(n, n, order="F")
    return rho / np.trace(rho), float(rates[order[1]])


def levels(rho, M):
    """the populations of the motional levels"""
    return np.real(np.diag(rho)).reshape(M, -1).sum(axis=0)


def mean(P):
    return float(P @ np.arange(len(P)) / P.sum())


def chapter1(o, N=10):
    """the stationary <n> of the three-level atom of chapter 1 for the entries of its results/optimum.json"""
    s, MHz = o["settings"], TWO_PI
    D, d, G = MHz * s["Delta_MHz"], 1e-3 * MHz * s["delta_kHz"], MHz * o["Gamma_MHz"]
    rho, rate = slowest([D + d, D, 0.0], [(0, 2, MHz * s["Omega_p_MHz"], -o["eta"]), (1, 2, MHz * s["Omega_c_MHz"], o["eta"])],
                        [(2, 0, G * o["b1"], o["eta"]), (2, 1, G * (1 - o["b1"]), o["eta"])], 1e-3 * MHz * o["omega_z_kHz"], N, SIGMA)
    return dict(n_ss=mean(levels(rho, 3)), rate_per_s=1e6 * rate)


def morigi(N=16):
    """the parameters of the figure in units of the linewidth: coupling 1, probe 1/20, motion 1/10, detunings 2.5 and eta = 0.145, shared by the wave vectors of the
    two lines of Ca+ at 397 and 866 nm. n_rate is <n> of the rate equation of the paper, its Eq. (5)"""
    Oc, Op, nu, eta, D = 1.0, 0.05, 0.1, 0.145, 2.5
    a, b = eta / (1 + 397 / 866), eta / (1 + 866 / 397)
    rho, rate = slowest([D, D, 0.0], [(0, 2, Op, a), (1, 2, Oc, -b)], [(2, 0, 0.94, a), (2, 1, 0.06, b)], nu, N, ISOTROPIC)
    P = levels(rho, 3)
    n_rate = (nu ** 2 + 4 * (Oc ** 2 / 4 - nu * (nu + D)) ** 2) / (4 * D * nu * (Oc ** 2 - 4 * nu ** 2))
    return dict(n_ss=mean(P), P0=float(P[0]), time=1 / rate, n_rate=n_rate)


CALCIUM = {"y": (1.62e6, 71.0, 250e-6, 0.18), "z": (3.32e6, 31.0, None, 0.10)}     # frequency (Hz), angle of the wave-vector difference (deg), measured time (s) and <n>


def calcium(mode, pi, N=14, power=1.0, strong_minus=0.0):
    """the slowest cooling time (s) and the stationary <n> of one 40Ca+ ion in the mode, with the share pi of the power of the weak beam in pi light and the rest in
    equal parts in sigma+ and sigma- light. power multiplies the power of the weak beam, and strong_minus is the share of the strong beam in sigma- light, which takes the place of the sigma- light of the
    weak one, since the two drive the same transition at two frequencies. Its recoil is taken along the difference of the two wave vectors, as the papers do not give the direction of the strong beam. Both beams lie 75 MHz above S1/2 -> P1/2 of linewidth 20 MHz, in a field of 4.4 G, with the wave vectors at 125 degrees.
    The strong sigma+ beam shifts its state by the frequency of the mode and holds 100 times the power of the weak one. The sigma+ part of the weak beam is 12 MHz from
    two-photon resonance and left out. The levels are S-1/2, S+1/2, P-1/2 and P+1/2, with the squared Clebsch-Gordan coefficients 2/3 (sigma) and 1/3 (pi)"""
    f, angle, _, _ = CALCIUM[mode]
    G, D, nu, k = TWO_PI * 20e6, TWO_PI * 75e6, TWO_PI * f, TWO_PI / 397e-9
    x0 = np.sqrt(C.hbar / (2 * 39.9626 * C.atomic_mass * nu))
    eta = 2 * k * np.sin(np.radians(62.5)) * np.cos(np.radians(angle)) * x0
    zeeman_P = (2 / 3) * C.physical_constants["Bohr magneton"][0] * 4.4e-4 / C.hbar          # the interval of the two sublevels of P1/2
    strong = 2 * np.sqrt(nu * (D + nu))
    weak = np.sqrt(power) * strong / np.sqrt(2 / 3) / 10                                   # the reduced Rabi frequency of the weak beam
    couplings = [(0, 3, strong, 0.0), (1, 3, weak * np.sqrt(pi / 3), eta)]
    if strong_minus:
        couplings.append((1, 2, strong * np.sqrt(strong_minus), eta))
    elif pi < 1:
        couplings.append((1, 2, weak * np.sqrt((1 - pi) / 3), eta))
    decays = [(3, 0, G * 2 / 3, k * x0), (3, 1, G / 3, k * x0), (2, 1, G * 2 / 3, k * x0), (2, 0, G / 3, k * x0)]
    rho, rate = slowest([D, D, -zeeman_P - 3 * zeeman_P * (strong_minus > 0), 0.0], couplings, decays, nu, N, ISOTROPIC)          # the strong beam lies above the weak one by the interval of the sublevels of S1/2, three times that of P1/2
    return dict(time_s=1 / rate, n_ss=mean(levels(rho, 4)), eta=float(eta), pi=pi, **(dict(power=power, strong_minus=strong_minus) if power != 1.0 or strong_minus else {}))


# the D1 line of 87Rb: the magnetic dipole constants (MHz) and g-factors of 5S1/2 and 5P1/2, the nuclear one and the Bohr magneton (MHz/G), as Steck lists them
A_5S, A_5P, GJ_5S, GJ_5P, G_I, BOHR = 3417.34130545215, 408.33, 2.00233113, 0.666, -0.0009951414, 1.39962449361
CLEBSCH = {0: np.diag([np.sqrt(1 / 3), -np.sqrt(1 / 3)]), 1: np.array([[0, -np.sqrt(2 / 3)], [0, 0]]), -1: np.array([[0, 0], [np.sqrt(2 / 3), 0]])}     # <1/2 m', q | 1/2 m>
LAMBDA = ((("probe", (1, -1), (2, 0)), ("control", (2, 1), (2, 0))), (("probe", (1, 0), (2, 1)), ("control", (2, 2), (2, 1))))                          # the coherent couplings


def hyperfine(A, gJ, B_G, shift):
    """{(F, m): (energy in MHz, state in the basis |mJ, mI>)} of a level with J = 1/2 and I = 3/2 in the field B_G, with a light shift"""
    def spin(j):
        m = np.arange(j, -j - 1, -1)
        return np.diag(m), np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    (Jz, Jp), (Iz, Ip) = spin(0.5), spin(1.5)
    H = A * (np.kron(Jz, Iz) + 0.5 * (np.kron(Jp, Ip.T) + np.kron(Jp.T, Ip))) + BOHR * B_G * (gJ * np.kron(Jz, np.eye(4)) + G_I * np.kron(np.eye(2), Iz)) + shift * np.eye(8)
    total, out = np.diag(np.kron(Jz, np.eye(4)) + np.kron(np.eye(2), Iz)), {}
    for m in range(-2, 3):
        k = np.flatnonzero(np.abs(total - m) < 1e-9)
        w, v = np.linalg.eigh(H[np.ix_(k, k)])
        for i in range(len(k)):
            state = np.zeros(8)
            state[k] = v[:, i]
            out[2 if len(k) == 1 or i == 1 else 1, m] = (w[i], state)
    return out


def site(U_MHz, N, basis=240):
    """(the energies in MHz of the N lowest levels of the site U sin^2(k_t z), and the function exp(i s z / z0) of s between them, with z0 the zero-point amplitude)"""
    recoil_MHz = C.h / (2 * 86.909180531 * C.atomic_mass * 1064e-9 ** 2) * 1e-6
    axial = 2 * np.sqrt(U_MHz * recoil_MHz)
    eta = np.sqrt(recoil_MHz / axial)
    a = np.diag(np.sqrt(np.arange(1, basis)), 1)
    x, V = np.linalg.eigh(a + a.T)
    of = lambda f: (V * f(x)) @ V.conj().T
    potential = of(lambda y: np.where(np.abs(eta * y) < np.pi / 2, U_MHz * np.sin(eta * y) ** 2, U_MHz))
    E, c = np.linalg.eigh(potential - 0.25 * axial * np.real((a - a.T) @ (a - a.T)))
    c = c[:, :N]
    return E[:N] - E[0], lambda s: c.T @ of(lambda y: np.exp(1j * s * y)) @ c


def chapter6(tones, B_G, U_MHz, polarizability_ratio, eta, gamma_MHz=5.75, N=10, nodes=8, apart_MHz=0.0):
    """(stationary <n>, {ground sublevel: population}) of the model of chapter 6 with N axial levels: the two Lambda systems through F' = 2 coherent, every other coupling
    of the tones (name, frequency in MHz, q, direction, reduced Rabi frequency in MHz) eliminated into a light shift and a rate. The lattice lowers the ground level by
    U_MHz and raises 5P1/2 by polarizability_ratio times that. It also moves F = 2 by apart_MHz against F = 1. eta is the Lamb-Dicke parameter of one photon of the
    cooling light"""
    G, S, P = TWO_PI * gamma_MHz, hyperfine(A_5S + 0.5 * apart_MHz, GJ_5S, B_G, -U_MHz), hyperfine(A_5P, GJ_5P, B_G, polarizability_ratio * U_MHz)
    dipole = {(q, e, g): float(P[e][1] @ np.kron(CLEBSCH[q], np.eye(4)) @ S[g][1]) for q in (-1, 0, 1) for g in S for e in P}
    E, kick = site(U_MHz, N)
    frequency = {1: next(t[1] for t in tones if t[0] == "probe"), 2: next(t[1] for t in tones if t[0] == "control")}
    held = {c for pair in LAMBDA for c in pair}
    blocks = [[("g", a[1]), ("g", b[1]), ("e", a[2])] for a, b in LAMBDA]
    blocks += [[("g", g)] for g in S if all(("g", g) not in b for b in blocks)]
    where = {state: (b, i) for b, block in enumerate(blocks) for i, state in enumerate(block)}
    shift, loss, jumps = dict.fromkeys(S, 0.0), dict.fromkeys(S, 0.0), {}                          # jumps: (from, to, absorption recoil, pi or sigma emission) -> rate
    def jump(start, e, rate, recoil):
        for g, q in itertools.product(S, (-1, 0, 1)):
            if dipole[q, e, g] ** 2 > 1e-14:
                key = (start, ("g", g), recoil, abs(q))
                jumps[key] = jumps.get(key, 0.0) + rate * dipole[q, e, g] ** 2
    for (name, f, q, direction, rabi), g, e in itertools.product(tones, S, P):
        Om, D = TWO_PI * rabi * dipole[q, e, g], TWO_PI * (f - (P[e][0] - S[g][0]))
        if abs(Om) > 1e-12 and (name, g, e) not in held:
            rate = G * Om ** 2 / (G ** 2 + 2 * Om ** 2 + 4 * D ** 2)
            shift[g] += rate * D / G
            loss[g] += rate
            jump(("g", g), e, rate, direction)
    for e in {c[2] for c in held}:
        jump(("e", e), e, G, 0)
    dims = [N * len(b) for b in blocks]
    start, parts = np.cumsum([0] + [n * n for n in dims]), []
    for b, block in enumerate(blocks):
        H = np.zeros((dims[b], dims[b]), complex)
        for i, (kind, state) in enumerate(block):
            energy = -0.5j * G if kind == "e" else shift[state] - 0.5j * loss[state]
            if kind == "g" and len(block) == 3:                                                    # the frame of the probe and the control
                energy += TWO_PI * (S[state][0] + frequency[state[0]] - P[block[2][1]][0])
            H[i * N:(i + 1) * N, i * N:(i + 1) * N] = np.diag(energy + TWO_PI * E)
        for name, f, q, direction, rabi in tones:
            for tone, g, e in LAMBDA[b] if b < len(LAMBDA) else ():
                if tone == name:
                    V, r, c = 0.5 * TWO_PI * rabi * dipole[q, e, g] * kick(direction * eta), N * where["e", e][1], N * where["g", g][1]
                    H[r:r + N, c:c + N] += V
                    H[c:c + N, r:r + N] += V.conj().T
        one = np.eye(dims[b])
        parts.append(sp.csr_matrix(-1j * (np.kron(one, H) - np.kron(H.conj(), one))))
    L, (u, w) = sp.block_diag(parts).tolil(), np.polynomial.legendre.leggauss(nodes)
    pattern = {0: 0.75 * (1 - u ** 2), 1: SIGMA(u)}
    kernel = {}
    for recoil, pi in itertools.product((-1, 0, 1), (0, 1)):
        K = [kick(eta * (ui + recoil)) for ui in u]
        kernel[recoil, pi] = sum(wi * p * np.kron(k.conj(), k) for wi, p, k in zip(w, pattern[pi], K))
    def index(state):                                                                             # the places of the axial density matrix of a sublevel
        b, i = where[state]
        k = np.arange(N) + i * N
        return start[b] + (k[None, :] + k[:, None] * dims[b]).ravel()
    for (a, b, recoil, pi), rate in jumps.items():
        here = np.ix_(index(b), index(a))
        L[here] = L[here].toarray() + rate * kernel[recoil, pi]
    trace = np.zeros(start[-1])
    for b, n in enumerate(dims):
        trace[start[b] + np.arange(n) * (n + 1)] = 1.0
    _, vector = sl.eigs(L.tocsc() / G, k=1, sigma=1e-9, v0=trace.astype(complex))
    rho = vector[:, 0] / (trace @ vector[:, 0])
    axial = {state: np.real(rho[index(state)].reshape(N, N).diagonal()) for state in where}
    return mean(sum(axial.values())), {g: float(axial["g", g].sum()) for g in S}
