"""EIT cooling of one 87Rb atom in an optical tweezer on the D2 line, with the light of a published experiment [C. H. Chow, B. L. Ng, V. Prakash, and C. Kurtsiefer, Phys. Rev. Research 6, 023154 (2024)].

The control is sigma- along the field and the axis of the tweezer. The probe is pi polarized and enters across it. Both lie above F' = 2, so that every pair |2,m>, |2,m+1> forms a Lambda system through every level F'. All the
sublevels of F = 2 and of 5P3/2 take part with their coherences. The excited ones are eliminated, since the light is far from them. The motion is that of one mode across the axis of the tweezer. A photon leaves the atom in F = 2 or
in F = 1, from where resonant light on the D1 line returns it with the recoils of its photons.

The motion along the axis of the tweezer is slow and far outside the Lamb-Dicke regime for the control, which travels along it. It is a classical oscillation here. The sublevel |2,m> of one family has the momentum P - hbar k m along the
axis, since each photon of the control lowers m by one. The motion then shifts the two-photon detuning by k P / M for each step of m. A photon sent out changes P by its own recoil and by that of the control.

config.py has to hold the wavelength of the tweezer, TRAP_NM, before core loads (stage tweezer of chapter 37)."""
import numpy as np
import scipy.linalg as sla

from . import constants as C, d1, structure

TRAP_NM, FIELD_G, NU_KHZ, WAIST_UM, AXIAL_KHZ = 851.0, 14.4, 73.0, 1.1, 10.0          # of the experiment: the wavelength, the field, the frequency across the axis, the waist and the frequency along the axis
DELTA_MHZ, PROBE_MHZ, CONTROL_MHZ = 94.5, 2.0, 5.06                # the detuning of both tones from F' = 2 and their Rabi frequencies
START_N, START_UK = 3.7, 14.7                                      # the quanta across the axis and the temperature along it before the cooling
MEASURED, FALL_MS, THREE_LEVELS = (1.18, 0.05), 2.1, (0.002, 0.2)  # the quanta after the cooling with their error, the 1/e time, and both for the theory of three levels in the paper
LEVELS_N, STEP_US, TWO_PI = 26, 0.25, 2 * np.pi                    # the quanta kept, and the step of the motion along the axis
DEPTH_MHZ = C.MASS * (1e-6 * WAIST_UM) ** 2 * (TWO_PI * 1e3 * NU_KHZ) ** 2 / 4 / C.H * 1e-6          # of a Gaussian beam of this waist with this frequency


class Tweezer:
    """the atom in the light of the experiment. share is the part of the recoil of the probe along the mode, the cosine of the angle between them, and levels the levels F' that couple to the light"""

    def __init__(self, share, levels=(0, 1, 2, 3)):
        S, N = d1.Structure(FIELD_G, DEPTH_MHZ, 0.0, "D2", "full"), LEVELS_N
        self.states = list(structure.STATES)
        two, one = ([i for i, (F, _) in enumerate(self.states) if F == f] for f in (2, 1))
        keep = [i for i, (F, _) in enumerate(S.excited) if F in levels]
        self.two, self.one, self.excited = two, one, np.array([S.excited[i][0] for i in keep])
        self.m2, self.m1 = (np.array([self.states[i][1] for i in rows]) for rows in (two, one))
        me, g, e = np.array([S.excited[i][1] for i in keep]), S.g, S.ge
        probe = S.Ee[e[2, -2]] - S.Eg[g[2, -2]] + DELTA_MHZ        # both tones count from |2',-2>, in the light of the tweezer
        step = S.Eg[g[2, -1]] - S.Eg[g[2, -2]]                     # the probe less the control on the two-photon resonance: in the frame of this step the light stands still
        h, D = S.Eg[two] - self.m2 * step, S.Ee[keep] - probe - me * step
        zero = h[list(self.m2).index(-2)]
        self.eta = np.sqrt(C.HBAR * (TWO_PI / (1e-9 * C.D2["wavelength_nm"])) ** 2 / (2 * C.MASS) / (TWO_PI * 1e3 * NU_KHZ))
        ladder = np.diag(np.sqrt(np.arange(1, 3 * N)), 1)
        self.place, self.turn = np.linalg.eigh(ladder + ladder.T)
        up = {q: S.A[q][np.ix_(keep, two)] for q in (-1, 0)}
        V = np.kron(0.5 * TWO_PI * PROBE_MHZ / abs(S.A[0][e[2, -2], g[2, -2]]) * up[0], self.recoil(share)) + np.kron(0.5 * TWO_PI * CONTROL_MHZ / abs(S.A[-1][e[2, -2], g[2, -1]]) * up[-1], np.eye(N))
        G = 1.0 / (TWO_PI * (D - zero) - 0.5j * S.gamma)
        self.up = np.kron(np.diag(G), np.eye(N)) @ V               # minus the amplitudes of the excited sublevels
        H = np.kron(np.diag(TWO_PI * (h - zero)), np.eye(N)) + np.kron(np.eye(len(two)), np.diag(TWO_PI * 1e-3 * NU_KHZ * np.arange(N))) - V.conj().T @ self.up
        self.H, self.step = H, sla.expm(-1j * H * STEP_US)          # rad/us
        self.down = {(F, q): S.A[q][np.ix_(keep, rows)].conj().T for F, rows in ((2, two), (1, one)) for q in (-1, 0, 1)}
        P = d1.Structure(FIELD_G, DEPTH_MHZ, 0.0, "D1", "diagonal")
        self.back = []                                             # from each |1,m> through F' = 2 of the D1 line, in unpolarized light: the probability of every end
        for i in one:
            p = sum(np.abs(P.A[q][:, i]) ** 2 * np.array([F == 2 for F, _ in P.excited]) for q in (-1, 0, 1))
            ends = sum((p / p.sum()) @ np.abs(P.A[q]) ** 2 for q in (-1, 0, 1))
            self.back.append(ends / ends.sum())

    def recoil(self, u):
        """the operator of the recoil of a photon with the share u of its momentum along the mode"""
        return ((self.turn * np.exp(1j * self.eta * u * self.place)) @ self.turn.T)[:LEVELS_N, :LEVELS_N]

    def fly(self, times_us, chance):
        """one trajectory from a thermal state of the mode and |2,-2>: (<n>, the axial energy over k_B in uK) at times_us, the photons of the cooling light and of the D1 line, and the photons from each level F'"""
        N, m, size = LEVELS_N, self.m2, lambda a: float(np.real(np.vdot(a, a)))
        k, w = TWO_PI / (1e-3 * C.D2["wavelength_nm"]), TWO_PI * 1e-3 * AXIAL_KHZ          # 1/um and rad/us
        kick, thermal = C.HBAR * k * 1e6 / C.MASS, np.sqrt(C.KB * 1e-6 * START_UK / C.MASS)          # the velocities of one recoil and of the start (um/us)
        P, z = thermal * chance.standard_normal(), thermal / w * chance.standard_normal()          # P / M in um/us, z in um
        p = (START_N / (1 + START_N)) ** np.arange(N)
        psi = np.zeros((len(m), N), complex)
        psi[list(m).index(-2), chance.choice(N, p=p / p.sum())] = 1.0
        out, photons, tally, threshold, square = [], [0, 0], np.zeros(4), chance.random(), 0.5 * k * kick * m ** 2
        for i in range(int(round(times_us[-1] / STEP_US)) + 1):
            if i * STEP_US >= times_us[len(out)] - 1e-9:
                q, share = np.sum(np.abs(psi) ** 2, axis=0), np.sum(np.abs(psi) ** 2, axis=1)
                v = P - kick * float(share @ m) / q.sum()
                out.append((float(q @ np.arange(N) / q.sum()), 0.5 * C.MASS / C.KB * 1e6 * (v ** 2 + (w * z) ** 2)))
                if len(out) == len(times_us):
                    return out, photons, tally
            half = np.exp(-0.5j * STEP_US * (square - m * k * P))[:, None]
            psi = half * (self.step @ (half * psi).ravel()).reshape(len(m), N)
            share = np.sum(np.abs(psi) ** 2, axis=1)
            z += STEP_US * (P - kick * float(share @ m) / share.sum())
            P -= STEP_US * w ** 2 * z
            if size(psi) < threshold:
                psi, P = self.jump(psi, P, kick, photons, tally, chance)
                threshold = chance.random()

    def jump(self, psi, P, kick, photons, tally, chance):
        """the state and the momentum after a photon is sent out, and after the photons of the D1 line where it leaves the atom in F = 1"""
        size = lambda a: float(np.real(np.vdot(a, a)))
        y = (self.up @ psi.ravel()).reshape(len(self.excited), LEVELS_N)
        each = np.sum(np.abs(y) ** 2, axis=1)
        tally += [each[self.excited == F].sum() / each.sum() for F in range(4)]
        ends = {key: A @ y for key, A in self.down.items()}
        weight, keys = np.array([size(a) for a in ends.values()]), list(ends)
        F, q = keys[chance.choice(len(keys), p=weight / weight.sum())]
        a, photons[0] = ends[F, q], photons[0] + 1
        while True:                                                # a direction from the pattern of the photon
            u, f = chance.uniform(-1, 1), TWO_PI * chance.random()
            if chance.random() < (0.5 * (1 + u * u) if q else 1 - u * u):
                break
        a, P = a @ self.recoil(-np.sqrt(1 - u * u) * np.cos(f)).T, P - kick * (q + u)
        if F == 1:
            s = np.sum(np.abs(a) ** 2, axis=1)
            j = chance.choice(len(s), p=s / s.sum())
            motion, at, before = a[j], self.one[j], self.m1[j]
            while at in self.one:
                at = chance.choice(len(self.states), p=self.back[self.one.index(at)])
                for _ in range(2):                                 # a photon taken from a random direction and one sent out
                    motion, P = self.recoil(chance.uniform(-1, 1)) @ motion, P + kick * chance.uniform(-1, 1)
                photons[1] += 1
            j = self.two.index(at)
            P += kick * (self.m2[j] - before)                      # the momentum stays when the light of the D1 line changes m
            a = np.zeros((len(self.m2), LEVELS_N), complex)
            a[j] = motion
        return a / np.sqrt(size(a)), P


def pair(levels):
    """(energy in kHz, photons per us, shares of |2,-2> and |2,-1>) of the dark and of the narrow state of the pair |2,-2>, |2,-1>, in the light that couples to these levels F'. A probe across the mode gives no recoil, so that every
    axial level has the same five sublevels"""
    T = Tweezer(0.0, levels)
    block, low = [i * LEVELS_N for i in range(len(T.m2))], [list(T.m2).index(m) for m in (-2, -1)]
    E, v = np.linalg.eig(T.H[np.ix_(block, block)])
    share = np.abs(v[low]) ** 2
    dark = int(np.argmax(share[0]))                                # the dark state is mostly |2,-2>, since the control is the stronger tone
    narrow = max((k for k in range(len(E)) if k != dark), key=lambda k: share.sum(axis=0)[k])
    return [(1e3 * E[k].real / TWO_PI, -2 * E[k].imag, share[:, k]) for k in (dark, narrow)]


def atoms(job):
    """count atoms, job = (share, levels, count, seed, times_us): <n> at times_us of each, the mean of each over the second half of the time, the photons and their share from each level F'"""
    share, levels, count, seed, times_us = job
    T = Tweezer(share, levels)
    got = [T.fly(times_us, np.random.default_rng((seed, k))) for k in range(count)]
    n, tally = np.array([[q[0] for q in g[0]] for g in got]), sum(g[2] for g in got)
    late = n[:, np.asarray(times_us) >= 0.5 * times_us[-1]].mean(axis=1)
    return dict(n_t=n.mean(axis=0).tolist(), axial_uK=np.mean([[q[1] for q in g[0]] for g in got], axis=0).tolist(), late=late.tolist(), photons=np.mean([g[1] for g in got], axis=0).tolist(), levels_share=(tally / tally.sum()).tolist())
