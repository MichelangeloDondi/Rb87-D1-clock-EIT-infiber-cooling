"""The excitation spectrum of the dark state at an optimum, and its decomposition into the contributions of the dressed states.

A weak probe of frequency offset nu from its frequency at the optimum excites an atom in the dark state's F = 1 sublevel g_a at the rate

    S(nu) = -2 Im[ b^T (nu - H)^(-1) b ],                                                    (1)

where H is the non-Hermitian Hamiltonian of the states the probe reaches, in the frame of g_a and the probe photon: the excited sublevels
e_k of the coherent Lambda system, at -(D_k + s_a) - i Gamma / 2 with D_k the probe detuning and s_a the light shift of g_a by the other
tones, and the F = 2 sublevel g_b, at -delta_eff - i gamma_b / 2 with delta_eff the two-photon detuning between the light-shifted clock states
and gamma_b the rate at which the other tones empty g_b; the control couples g_b to each e_k with Omega_c,k / 2, and b_k = Omega_p,k / 2.
For a two-level atom Eq. (1) is the Lorentzian Gamma (Omega_p / 2)^2 / (nu'^2 + Gamma^2 / 4), whose peak S_0 = Omega_p^2 / Gamma is the unit of
the figures. With the eigenvalues lambda_j of H, its right eigenvectors R_j and the rows L_j of R^(-1),

    S(nu) = sum_j -2 Im[ r_j / (nu - lambda_j) ],   r_j = (b . R_j)(L_j . b),                (2)

each term the contribution of one dressed state: a Lorentzian of width -2 Im lambda_j when r_j is real, with a dispersive part when it is not.
The broad dressed state, mostly the excited sublevel, and the narrow one, mostly g_b, interfere, and their sum vanishes near the two-photon
resonance and peaks at the narrow resonance: the Fano profile. A motional transition n -> n' samples the spectrum at nu = E_n - E_n', so that
the carrier lies at nu = 0, the red sideband 1 -> 0, which cools, at nu = E_1 - E_0, and the blue sideband 0 -> 1 at nu = -(E_1 - E_0).

Frequencies are angular, in rad/us, as in the models.
"""
from dataclasses import dataclass
import numpy as np
from . import constants as k

TWO_PI = 2 * np.pi
GAMMA = TWO_PI * k.D1["gamma_MHz"]


@dataclass
class Fano:
    H: np.ndarray           # the non-Hermitian Hamiltonian of Eq. (1), the excited sublevels first and g_b last
    b: np.ndarray           # the probe couplings Omega_p,k / 2 of the excited sublevels, 0 for g_b
    names: list             # the names of the states of H, as kets
    sideband: float         # E_1 - E_0 of the axial motion
    Omega_p: float          # the probe Rabi frequency on the transition of the first excited sublevel, which sets S_0
    ground: tuple = ()      # the kets of the two ground sublevels, that of the probe first
    gamma: float = GAMMA    # the decay rate of the excited state, that of the line of the model

    @property
    def S0(self):
        return self.Omega_p ** 2 / self.gamma

    def spectrum(self, nu):
        """S(nu) of Eq. (1)"""
        nu = np.atleast_1d(np.asarray(nu, float))
        n = len(self.b)
        return np.array([-2 * np.imag(self.b @ np.linalg.solve(v * np.eye(n) - self.H, self.b)) for v in nu])

    def amplitude(self, nu):
        """the amplitude A(nu) = b^T (nu - H)^(-1) b of Eq. (1), whose imaginary part is -S/2"""
        nu = np.atleast_1d(np.asarray(nu, float))
        n = len(self.b)
        return np.array([self.b @ np.linalg.solve(v * np.eye(n) - self.H, self.b) for v in nu])

    def paths(self, nu):
        """the amplitude of each path of the probe photon, through one excited sublevel e_k: A_k(nu) = b_k [(nu - H)^(-1) b]_k, so that the
        sum over the excited sublevels is A(nu). Rows in the order of the excited sublevels of H"""
        nu = np.atleast_1d(np.asarray(nu, float))
        n = len(self.b)
        return np.array([self.b * np.linalg.solve(v * np.eye(n) - self.H, self.b) for v in nu])[:, :-1].T

    def only(self, k):
        """the profile with the excited sublevel k of H alone, as if the probe and the control reached no other, in the units S_0 of this one"""
        keep = [k, len(self.b) - 1]
        return Fano(self.H[np.ix_(keep, keep)], self.b[keep], [self.names[i] for i in keep], self.sideband, self.Omega_p, self.ground)

    def poles(self):
        """the eigenvalues lambda_j, the residues r_j of Eq. (2) and the name of the state each dressed state holds most of, broadest first"""
        lam, R = np.linalg.eig(self.H)
        L = np.linalg.inv(R)
        res = (self.b @ R) * (L @ self.b)
        order = np.argsort(np.imag(lam))
        names = [self.names[int(np.argmax(np.abs(R[:, j]) * np.abs(L[j, :])))] for j in order]
        return lam[order], res[order], names

    def contributions(self, nu):
        """the term of each dressed state in Eq. (2), in the order of poles()"""
        lam, res, _ = self.poles()
        nu = np.atleast_1d(np.asarray(nu, float))
        return np.array([-2 * np.imag(r / (nu - l)) for l, r in zip(lam, res)])

    def narrow(self):
        """the position, the full width at half maximum and the residue of the narrowest dressed state"""
        lam, res, _ = self.poles()
        return float(np.real(lam[-1])), float(-2 * np.imag(lam[-1])), res[-1]

    def peak(self):
        """the position and the height of the maximum of S near the narrow dressed state"""
        nu0, w, _ = self.narrow()
        nu = nu0 + np.linspace(-4 * w, 4 * w, 4001)
        S = self.spectrum(nu)
        i = int(np.argmax(S))
        return float(nu[i]), float(S[i])

    def cancellation(self):
        """where the amplitudes of the dressed states cancel best, between the blue and the red sideband: the position nu_min of the minimum
        of |A(nu)|, with A = sum_j r_j / (nu - lambda_j) and S = -2 Im A, the value 2|A|/S_0 there, the modulus of the narrow amplitude over
        that of the sum of the broad ones, and their phase difference in units of pi"""
        from scipy.optimize import minimize_scalar
        lam, res, _ = self.poles()
        amplitudes = lambda v: np.array([r / (v - l) for l, r in zip(lam, res)])
        nu = np.linspace(-self.sideband, self.sideband, 4001)
        i = int(np.argmin([abs(amplitudes(v).sum()) for v in nu]))
        h = nu[1] - nu[0]
        v = minimize_scalar(lambda v: abs(amplitudes(v).sum()), bounds=(nu[i] - h, nu[i] + h), method="bounded",
                            options=dict(xatol=1e-9)).x
        A = amplitudes(v)
        broad, narrow = A[:-1].sum(), A[-1]
        return dict(nu_kHz=v / TWO_PI * 1e3, depth=2 * abs(A.sum()) / self.S0, ratio=abs(narrow) / abs(broad),
                    phase=abs(np.angle(narrow / broad)) / np.pi)

    def lowest(self):
        """where the excitation rate S = -2 Im A is lowest between the blue and the red sideband: its position in kHz and S/S_0 there. S <= 2|A|,
        and the two minima coincide only where A is nearly imaginary there: with the paths through F' = 1 (chapter 7 on) A gains a real
        part, and the minimum of S lies away from that of |A| (cancellation)"""
        from scipy.optimize import minimize_scalar
        nu = np.linspace(-self.sideband, self.sideband, 4001)
        i = int(np.argmin(self.spectrum(nu)))
        h = nu[1] - nu[0]
        v = minimize_scalar(lambda v: float(self.spectrum([v])[0]), bounds=(nu[i] - h, nu[i] + h), method="bounded", options=dict(xatol=1e-9)).x
        return dict(nu_kHz=v / TWO_PI * 1e3, S=float(self.spectrum([v])[0]) / self.S0)

    def without_decay(self):
        """the same profile with the decay of the F = 2 sublevel g_b removed, so that its amplitudes cancel exactly when a dark state exists"""
        H = self.H.copy()
        H[-1, -1] = H[-1, -1].real
        return Fano(H, self.b, self.names, self.sideband, self.Omega_p, self.ground)

    def ratios(self):
        """the ratio of the probe to the control coupling on the path through each excited sublevel, b_k / H[k, g_b]"""
        return [float(self.b[k] / self.H[k, -1].real) for k in range(len(self.b) - 1)]

    def metrics(self):
        """the numbers the pages quote: the narrow peak's position, height over S_0 and width over Gamma, and S at the carrier and the two
        sidebands over S_0"""
        nu0, w, _ = self.narrow()
        nu_peak, S_peak = self.peak()
        S_c, S_red, S_blue = self.spectrum([0.0, self.sideband, -self.sideband]) / self.S0
        return dict(peak_kHz=nu_peak / TWO_PI * 1e3, height=S_peak / self.S0, width_kHz=w / TWO_PI * 1e3, width_rel=w / self.gamma,
                    sideband_kHz=self.sideband / TWO_PI * 1e3, carrier=S_c, red=S_red, blue=S_blue, asymmetry=S_red / S_blue)


def _ket(g, excited):
    F, m = g
    return "|%d%s,%s⟩" % (F, "′" if excited else "", ("%+d" % m).replace("+0", "0").replace("-", "−"))


def threelevel(s, motion):
    """the Fano profile of the three-level model at the settings s (core.threelevel.Settings), with the axial motion of the model"""
    H = np.array([[-(s.Delta + s.delta) - 0.5j * GAMMA, 0.5 * s.Omega_c], [0.5 * s.Omega_c, -s.delta]], complex)
    E = motion.energies(2)
    return Fano(H, np.array([0.5 * s.Omega_p, 0.0]), ["|2′,0⟩", "|2,+1⟩"], float(E[1] - E[0]), float(s.Omega_p), ("|1,−1⟩", "|2,+1⟩"))


def d1(problem, s, block=0):
    """the Fano profile of a coherent Lambda system of the D1 manifold (core.d1) at the settings s, with every tone of the settings"""
    model = problem.model
    G = model.S.gamma
    tones, probe, control = s.tones(model)
    blk = model.coherent[block]
    (ga, gb), es = blk["ground"], list(blk["excited"])
    coupling = {(j, g, e): (Om, D) for j, g, e, Om, D in model.couplings(tones)}
    shift, rate = {ga: 0.0, gb: 0.0}, {ga: 0.0, gb: 0.0}
    coherent = {(probe, ga, e) for e in es} | {(control, gb, e) for e in es}
    for (j, g, e), (Om, D) in coupling.items():           # the other couplings of the two ground sublevels, eliminated as in the model
        if g in shift and (j, g, e) not in coherent:
            shift[g] += Om ** 2 * D / (G ** 2 + 2 * Om ** 2 + 4 * D ** 2)
            rate[g] += G * Om ** 2 / (G ** 2 + 2 * Om ** 2 + 4 * D ** 2)
    n = len(es)
    H = np.zeros((n + 1, n + 1), complex)
    b = np.zeros(n + 1)
    for i, e in enumerate(es):
        Om_p, D_p = coupling[(probe, ga, e)]
        Om_c, D_c = coupling[(control, gb, e)]
        H[i, i] = -(D_p + shift[ga]) - 0.5j * G
        H[i, n] = H[n, i] = 0.5 * Om_c
        b[i] = 0.5 * Om_p
        delta = D_p - D_c
    H[n, n] = -(delta + shift[ga] - shift[gb]) - 0.5j * rate[gb]
    E = problem.motion.energies(2)
    return Fano(H, b, [_ket(e, True) for e in es] + [_ket(gb, False)], float(E[1] - E[0]), float(abs(2 * b[0])),
                (_ket(ga, False), _ket(gb, False)), G)


def in_cloud(problem, x, r_um, ground=((1, -1), (2, 1))):
    """the Fano profile of the coherent Lambda system with the two ground sublevels ground, at the distance r_um from the axis, for a problem of the moving cloud at its settings x: every tone with the intensity of the guided
    mode there, and the lattice with its depth there"""
    from dataclasses import replace
    from types import SimpleNamespace
    from .cloud import Site
    s = problem.settings(np.asarray(x, float))
    tones, probe, control = s.tones(problem.model_at(s.B_G))
    site = Site(problem, r_um)
    model = site.model(s)
    here = [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in tones]
    block = next(k for k, b in enumerate(model.coherent) if tuple(b["ground"]) == ground)
    return d1(SimpleNamespace(model=model, motion=site.motion), SimpleNamespace(tones=lambda _: (here, probe, control)), block)


def of(problem, s):
    """the Fano profile of the clock Lambda system for either kind of problem"""
    return d1(problem, s) if hasattr(problem.model, "coherent") else threelevel(s, problem.motion)
