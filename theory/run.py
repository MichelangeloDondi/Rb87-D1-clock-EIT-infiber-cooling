"""The computations of the theory, which writes results/theory.json, results/probe_tones.json and results/stretched.json for plots.py and checks.py:

    python run.py                  the three files
    python run.py probe_tones      the second one alone
    python run.py stretched        the third one alone

It evaluates the closed forms of core/dressed.py at the parameters of the lattice, and computes each of them a second time by a route that
contains none of their approximations: the eigenvalues of the non-Hermitian Hamiltonian H - i Gamma |e><e| / 2, the stationary state of the
master equation, or the diagonalization of core/structure.py that every chapter uses.

    two_level     the dressed states, the light shift and the scattering rate of a two-level atom (Eqs. T.2, T.3), with the scattering
                  rate from the stationary state of its master equation
    interference  the two excitation paths of a ground superposition and their sum, against its relative phase and against the position of
                  the atom for counter- and co-propagating fields (Eq. T.5)
    dressed       the energies, the light shift and the widths of the dressed states against the Rabi frequency (Eqs. T.8 to T.11)
    autler_townes the excitation spectrum of the probe on resonance and far from it (Eq. T.13)
    fano          the excitation spectrum near the narrow resonance, its two dressed-state amplitudes (Eq. T.14) and the form of Fano
                  (Eq. T.16), against the eigenvalues of the non-Hermitian Hamiltonian
    sidebands     the coupling of the dark state to the motional levels, exact and to lowest order in eta (Eqs. T.19, T.20)
    directions    <n>(t) from the master equation of the three-level atom with its motion (core.threelevel, the model of chapter 1), with
                  the probe against the control and with the probe along it
    rates, detuning, weak_probe, dynamics    the cooling and heating rates, the cooling condition and the limit, and the rate equation
                  (Eqs. T.22 to T.29)
    zeeman        the sublevels of 5S1/2 and 5P1/2 against the field, from the diagonalization and from the formula of Breit and Rabi, and
                  the frequencies of the clock pair and of the second pair (Eqs. T.30 to T.34)
    field         the two-photon resonances of the two Lambda systems near zero field, and the detunings of the probe and the control from
                  the transitions out of the sublevels outside the clock pair up to 40 G (Eqs. T.36 to T.40)
    paths         the Lambda systems reached through F' = 2 and F' = 1: their amplitudes from core.spectrum against the closed forms of
                  Eqs. (T.42) to (T.46)
    probe_tones   the offset of the narrow resonance from the red sideband across the core at the designs of chapters 10 and 13, the orbits
                  of the atoms through it, and the closed form of <n> with one and with two tones on the acousto-optic modulator
                  (Eqs. T.47 to T.53)
    stretched     the stretched pairs in a tilted field: the polarization of the light about the field, the closed form of <n> with the wait in
                  |2,+2>, and the master equation of the sixteen sublevels with and without the transitions that the tilt opens
                  (Eqs. T.53 to T.58)

The run takes about four minutes on one core.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from scipy.linalg import expm, null_space                          # noqa: E402
from scipy.optimize import brentq, minimize_scalar                 # noqa: E402
from core import dressed as D, threelevel as T, optimize, oscillator as osc, structure, spectrum as SP, constants as K, trap   # noqa: E402

RESULTS = os.path.join(HERE, "results")
DELTA_MHZ = 250.0                  # the detuning of the illustration, close to the optimum of chapter 1
RATIO = 0.015                      # the probe ratio of the illustration
WEAK_RATIO = 1e-3                  # the probe ratio of the non-Hermitian check of the excitation spectrum
ETA_SCALE = 0.1                    # the Lamb-Dicke parameter of the non-Hermitian check of the rates, in units of eta
N_CHECK = 8                        # axial levels of that check
G, WZ, ETA = T.GAMMA, T.OMEGA_Z, T.ETA
MHZ = T.TWO_PI                     # one MHz in rad/us
HFS_E = MHZ * K.EXCITED_HFS_MHZ    # the hyperfine interval of 5P1/2, omega'_hfs
FIELD_MAX_G = 40.0                 # the largest field of the Zeeman figures
ARRAYS = lambda **kw: {k: (np.asarray(v).tolist() if isinstance(v, np.ndarray) else v) for k, v in kw.items()}


def at_condition(Delta, r=RATIO, p=1.0):
    """(Omega_c, Omega_p) at the light-shift ratio p and probe ratio r: Omega^2 = p times the cooling condition of Eq. (T.26)"""
    Om = np.sqrt(p * D.cooling_condition(Delta, WZ))
    return Om / np.sqrt(1 + r ** 2), r * Om / np.sqrt(1 + r ** 2)


def internal_heff(Delta, delta, Oc, Op):
    """H - i Gamma |e><e| / 2 of the Lambda system in the basis g1, g2, e"""
    return np.array([[Delta + delta, 0, Op / 2], [0, Delta, Oc / 2], [Op / 2, Oc / 2, -0.5j * G]], complex)


def bloch_stationary(Dt, Om):
    """the excited-state population of a two-level atom in the stationary state of its master equation, d rho / dt = -i [H, rho] +
    Gamma (s rho s^+ - {s^+ s, rho} / 2), s = |g><e|, with H of Eq. (T.1) in the basis g, e: the null vector of the 4 x 4 generator"""
    H = np.array([[Dt, Om / 2], [Om / 2, 0.0]], complex)
    s = np.array([[0, 1], [0, 0]], complex)
    I = np.eye(2)
    L = (-1j * (np.kron(I, H) - np.kron(H.T, I)) + G * (np.kron(s.conj(), s) - 0.5 * np.kron(I, s.conj().T @ s)
                                                           - 0.5 * np.kron((s.conj().T @ s).T, I)))
    rho = null_space(L)[:, 0].reshape(2, 2, order="F")
    rho = rho / np.trace(rho)
    return float(np.real(rho[1, 1]))


def two_level():
    """the two-level atom driven at the Rabi frequency of the control of the illustration"""
    Delta = DELTA_MHZ * MHZ
    Om, _ = at_condition(Delta)
    lin = MHZ * np.linspace(-60.0, 60.0, 1201)
    up, down = D.two_level_energies(lin, Om)
    far = MHZ * np.logspace(-1.0, np.log10(3000.0), 401)
    check = []
    for Dt in MHZ * np.concatenate([-np.logspace(np.log10(3000.0), -1.0, 13), np.logspace(-1.0, np.log10(3000.0), 13)]):
        for O in (Om, 0.2 * G):
            lam = np.linalg.eigvals(np.array([[Dt, O / 2], [O / 2, -0.5j * G]]))
            g = lam[np.argmin(np.abs(lam - Dt))]                 # the dressed state that continues |g>
            check.append(dict(D_MHz=Dt / MHZ, Omega_MHz=O / MHZ, rate_bloch=G * bloch_stationary(Dt, O) / MHZ,
                              rate_closed=float(D.scattering_rate(Dt, O, G)) / MHZ, shift_eigen=(g.real - Dt) / MHZ,
                              shift_closed=float(D.light_shift(Dt, O)) / MHZ, width_eigen=-2 * g.imag / MHZ))
    return ARRAYS(Omega_MHz=Om / MHZ, D_lin_MHz=lin / MHZ, E_up_MHz=up / MHZ, E_down_MHz=down / MHZ, D_MHz=far / MHZ,
                  shift_MHz=D.light_shift(far, Om) / MHZ, rate_MHz=D.scattering_rate(far, Om, G) / MHZ,
                  at_Delta=dict(D_MHz=DELTA_MHZ, shift_kHz=float(D.light_shift(Delta, Om)) / MHZ * 1e3,
                                rate_kHz=float(D.scattering_rate(Delta, Om, G)) / MHZ * 1e3, ratio=float(Delta / G)),
                  check=check)


def interference():
    """the amplitudes of the two paths from c1 |g1> + c2 |g2> to |e>, Omega_p c1 / 2 and Omega_c c2 / 2 (Eq. T.5), for |c1 / c2| = Omega_c /
    Omega_p against the relative phase phi of c2 and c1, in units of Omega_p Omega_c / 2 Omega; and the amplitude with which the light excites
    the state dark at z = 0 at the position z, |Omega_p e^{i k_p z} c1 + Omega_c e^{i k_c z} c2| / 2, in units of Omega_p Omega_c / Omega, for
    the probe and the control counter- and co-propagating. The control drives F = 2 -> F' = 2 and the probe F = 1 -> F' = 2, 6.83 GHz higher"""
    Oc, Op = at_condition(DELTA_MHZ * MHZ)
    Om = np.hypot(Oc, Op)
    phi = np.linspace(0.0, 2 * np.pi, 721)
    c1, c2 = Oc / Om, Op / Om * np.exp(1j * phi)
    unit = Op * Oc / (2 * Om)
    k_c = 2 * np.pi * K.D1["f_Hz"] / K.C
    k_p = 2 * np.pi * (K.D1["f_Hz"] + K.GROUND_HFS_MHZ * 1e6) / K.C
    lam = K.D1["wavelength_nm"] * 1e-9
    z = lam * np.linspace(0.0, 1.0, 2001)
    dark = (Oc / Om, -Op / Om)
    exc = lambda kp: np.abs(Op * np.exp(1j * kp * z) * dark[0] + Oc * np.exp(1j * k_c * z) * dark[1]) / 2 / (2 * unit)
    return ARRAYS(phi=phi, probe=np.real(Op * c1 / 2) / unit + 0 * phi, control_re=np.real(Oc * c2 / 2) / unit,
                  total=np.abs(Op * c1 / 2 + Oc * c2 / 2) / unit, z_over_lambda=z / lam, counter=exc(-k_p), co=exc(k_p),
                  z0_over_lambda=ETA / (2 * np.pi), co_fraction=(k_p - k_c) / k_c)


def dressed():
    Delta = DELTA_MHZ * MHZ
    Om = MHZ * np.logspace(0, 2, 201)
    plus, minus = D.dressed_widths(Delta, Om, G)
    check = []
    for O in MHZ * np.logspace(0, 2, 13):
        lam = np.linalg.eigvals(np.array([[Delta, O / 2], [O / 2, -0.5j * G]]))
        lam = lam[np.argsort(lam.real)]                  # the broad state lies near |e>, below the narrow one
        check.append(dict(Omega_MHz=O / MHZ, shift_MHz=(lam[1].real - Delta) / MHZ, width_plus_MHz=-2 * lam[1].imag / MHZ,
                          width_minus_MHz=-2 * lam[0].imag / MHZ))
    # the energies of the narrow and the broad dressed state from the dark state, in units of Delta, against Omega / Delta
    x = np.linspace(0.0, 4.0, 401)
    ratio_condition = float(np.sqrt(D.cooling_condition(Delta, WZ)) / Delta)
    return ARRAYS(Delta_MHz=DELTA_MHZ, Omega_MHz=Om / MHZ, shift_MHz=D.narrow_shift(Delta, Om) / MHZ, width_plus_MHz=plus / MHZ,
                  width_minus_MHz=minus / MHZ, Omega_condition_MHz=np.sqrt(D.cooling_condition(Delta, WZ)) / MHZ, check=check,
                  x=x, narrow_over_Delta=D.narrow_shift(1.0, x), broad_over_Delta=-(1.0 + D.narrow_shift(1.0, x)),
                  x_condition=ratio_condition, Gamma_over_Delta=float(G / Delta))


def autler_townes():
    """the excitation rate of an atom in |g1> by a weak probe, in units of S_0 = Omega_p^2 / Gamma, with the control of the illustration on
    resonance (Delta = 0) and at the detuning of the illustration, and without the control"""
    Oc, _ = at_condition(DELTA_MHZ * MHZ)
    unit = 1.0 / G
    near = MHZ * np.linspace(-25.0, 25.0, 2001)
    lorentz = lambda d: 0.25 * G ** 2 / (d ** 2 + 0.25 * G ** 2)            # the probe transition alone, Eq. (T.3) for s << 1, over S_0
    wide = MHZ * np.concatenate([np.linspace(-320.0, 40.0, 3601), np.linspace(0.25, 0.35, 801)])
    wide.sort()
    return ARRAYS(Omega_c_MHz=Oc / MHZ, near_MHz=near / MHZ, resonant=D.absorption(near, 0.0, Oc, 1.0, G) / unit,
                  bare=lorentz(near), wide_MHz=wide / MHZ,
                  detuned=D.absorption(wide, DELTA_MHZ * MHZ, Oc, 1.0, G) / unit, bare_wide=lorentz(wide + DELTA_MHZ * MHZ),
                  Delta_MHz=DELTA_MHZ)


def fano():
    """the excitation rate of an atom in |g1> by the probe, in units of Omega_p^2 / Gamma, the rate on resonance without the control; the
    amplitudes of the two dressed states, (Omega_p / 2)^2 r / (E - lambda) of Eq. (T.14), as 2 A / S_0; and the form of Fano, Eq. (T.16)"""
    Delta = DELTA_MHZ * MHZ
    Oc, _ = at_condition(Delta)
    unit = lambda Op: Op ** 2 / G
    wide = MHZ * np.linspace(-320.0, 40.0, 3601)
    zoom = MHZ * np.unique(np.concatenate([np.linspace(-0.7, 0.7, 2801), D.narrow_shift(Delta, Oc) / MHZ + np.linspace(-0.04, 0.04, 801)]))
    spectrum = lambda d: (D.absorption(d, Delta, Oc, 1.0, G) / unit(1.0)).tolist()
    (lp, rp), (lm, rm) = D.poles(Delta, Oc, G)
    amp = lambda r, lam: G / 2 * r / (Delta + zoom - lam)            # 2 A / S_0 = (Gamma / 2) G(E) for each term of Eq. (T.14)
    check = []

    def eigen(d, Op):
        lam = np.linalg.eigvals(internal_heff(Delta, d, Oc, Op))
        lam = lam[np.argmin(np.abs(lam - (Delta + d)))]        # the eigenstate that continues |g1>
        return -2 * lam.imag / unit(Op)
    Op = WEAK_RATIO * Oc
    points = np.unique(np.round(np.concatenate([-np.logspace(np.log10(300.0), -2.0, 15), np.logspace(-2.0, np.log10(30.0), 13),
                                                np.linspace(-0.8, 0.8, 17), [-WZ / MHZ, WZ / MHZ]]), 9))
    for d in MHZ * points:
        # extrapolated to a vanishing probe from Omega_p and 2 Omega_p, which removes the power broadening to fourth order in Omega_p
        check.append(dict(delta_MHz=d / MHZ, eigen=(4 * eigen(d, Op) - eigen(d, 2 * Op)) / 3,
                          closed=D.absorption(d, Delta, Oc, Op, G) / unit(Op), form=D.fano_form(d, Delta, Oc, Op, G) / unit(Op)))
    marks = {name: D.absorption(x, Delta, Oc, 1.0, G) / unit(1.0) for name, x in (("carrier", 0.0), ("red", WZ), ("blue", -WZ))}
    form_zoom = D.fano_form(zoom, Delta, Oc, 1.0, G) / unit(1.0)
    return ARRAYS(Delta_MHz=DELTA_MHZ, Omega_c_MHz=Oc / MHZ, omega_z_MHz=WZ / MHZ, wide_MHz=wide / MHZ, wide=spectrum(wide),
                  zoom_MHz=zoom / MHZ, zoom=spectrum(zoom), form=form_zoom, marks=marks, check=check,
                  narrow_MHz=D.narrow_shift(Delta, Oc) / MHZ, width_MHz=D.dressed_widths(Delta, Oc, G)[0] / MHZ,
                  narrow_re=amp(rp, lp).real, narrow_im=amp(rp, lp).imag, broad_re=amp(rm, lm).real, broad_im=amp(rm, lm).imag,
                  poles=dict(narrow=[lp.real / MHZ, lp.imag / MHZ], broad=[lm.real / MHZ, lm.imag / MHZ], r_narrow=[rp.real, rp.imag],
                             r_broad=[rm.real, rm.imag]),
                  at_zero=dict(narrow=[(rp / (Delta - lp)).real * MHZ, (rp / (Delta - lp)).imag * MHZ],
                               broad=[(rm / (Delta - lm)).real * MHZ, (rm / (Delta - lm)).imag * MHZ]),
                  asymmetry=float(2 * D.narrow_shift(Delta, Oc) / D.dressed_widths(Delta, Oc, G)[0]),
                  wing=float(D.fano_form(-30 * MHZ, Delta, Oc, 1.0, G)) * G)


def sidebands():
    """the coupling of the dark state |D, n> to |e, n'>, (Omega_p Omega_c / 2 Omega) <n'| e^{-i eta x} - e^{i eta x} |n>, x = a + a^dagger,
    with the exact recoil operator of core.oscillator: its squared modulus in units of (Omega_p Omega_c / 2 Omega)^2 for n' = n - 1, n + 1,
    n - 3, n + 3 and n, and the lowest order in eta, (2 eta)^2 n and (2 eta)^2 (n + 1)"""
    N, n_max = 120, 50
    M = osc.recoil(N, -ETA) - osc.recoil(N, ETA)
    n = np.arange(n_max + 1)
    el = lambda d: np.array([abs(M[k + d, k]) ** 2 if 0 <= k + d < N else 0.0 for k in n])
    return ARRAYS(n=n, red=el(-1), blue=el(1), red3=el(-3), blue3=el(3), carrier=el(0), red_ld=(2 * ETA) ** 2 * n,
                  blue_ld=(2 * ETA) ** 2 * (n + 1), eta=ETA, nbar=T.NBAR_START)


def eigen_rates(Delta, Oc, Op, eta):
    """A_- and A_+ from the decay rates of the eigenstates of H - i Gamma |e><e| / 2 (with the axial motion, no jumps) that continue |D, 0>
    and |D, 1>: these decay at A_+ and at A_- + 2 A_+ to second order in eta"""
    s = T.Settings(Delta / MHZ, (Oc ** 2 + Op ** 2) / D.cooling_condition(Delta, WZ), Op / Oc, 0.0)
    lam, vec = np.linalg.eig(T.Model().build(s, N_CHECK, eta).Heff)
    dark = np.zeros(3, complex)
    dark[:2] = np.array([Oc, -Op]) / np.hypot(Oc, Op)
    rate = []
    for n in (0, 1):
        target = np.kron(dark, np.eye(N_CHECK)[n])
        i = int(np.argmax(np.abs(target.conj() @ vec) / np.linalg.norm(vec, axis=0)))
        rate.append(-2 * lam[i].imag)
    return rate[1] - 2 * rate[0], rate[0]


def rates():
    Delta = DELTA_MHZ * MHZ
    p = np.linspace(0.8, 1.2, 401)
    out = dict(ratio_axis=p.tolist(), floor=D.floor(Delta, G))
    Oc, Op = at_condition(Delta, p=p)
    Am, Ap, W, n = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA)
    out.update(A_minus=(Am * 1e6).tolist(), A_plus=(Ap * 1e6).tolist(), W=(W * 1e6).tolist(), n_ss=n.tolist())
    check = []
    for pc in np.linspace(0.9, 1.1, 17):
        Oc, Op = at_condition(Delta, p=pc)
        am, ap = eigen_rates(Delta, Oc, Op, ETA_SCALE * ETA)
        cm, cp, _, _ = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA_SCALE * ETA)
        check.append(dict(ratio=pc, A_minus=am * 1e6, A_plus=ap * 1e6, A_minus_closed=cm * 1e6, A_plus_closed=cp * 1e6))
    out["check"] = check
    Oc, Op = at_condition(Delta)
    Am, Ap, W, n = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA)
    gp, _ = D.dressed_widths(Delta, np.hypot(Oc, Op), G)
    out["at_condition"] = dict(Omega_c_MHz=Oc / MHZ, Omega_p_MHz=Op / MHZ, A_minus=Am * 1e6, A_plus=Ap * 1e6, W=W * 1e6, n_ss=n,
                               shift_kHz=D.narrow_shift(Delta, np.hypot(Oc, Op)) / MHZ * 1e3, width_kHz=gp / MHZ * 1e3)
    return out


def detuning():
    Delta = MHZ * np.logspace(np.log10(20.0), np.log10(2000.0), 201)
    Oc, Op = at_condition(Delta)
    gp, _ = D.dressed_widths(Delta, np.hypot(Oc, Op), G)
    _, _, W, n = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA)
    return ARRAYS(Delta_MHz=Delta / MHZ, floor=D.floor(Delta, G), n_ss=n, width_kHz=gp / MHZ * 1e3, Omega_c_MHz=Oc / MHZ, W=W * 1e6)


def weak_probe():
    """A_-/+ against (2 eta)^2 times the excitation spectrum at delta = +/- omega_z, at the cooling condition, against the probe ratio"""
    Delta = DELTA_MHZ * MHZ
    out = []
    for r in np.logspace(-3, np.log10(0.3), 25):
        Oc, Op = at_condition(Delta, r=r)
        Am, Ap, _, _ = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA)
        Sm, Sp = ((2 * ETA) ** 2 * D.absorption(x, Delta, Oc, Op, G) for x in (WZ, -WZ))
        out.append(dict(ratio=r, minus=Am / Sm, plus=Ap / Sp))
    return out


def dynamics():
    """the rate equation (T.24) over the bound axial levels at the cooling condition, from each initial temperature of config.py: <n>(t),
    and P_n at the times of core.optimize.DYNAMICS_TIMES_US. The level N - 1 has no level above it, so that the truncation conserves the
    atoms"""
    Delta = DELTA_MHZ * MHZ
    Oc, Op = at_condition(Delta)
    Am, Ap, _, _ = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA)
    N = T.N_BOUND
    n = np.arange(N)
    M = np.zeros((N, N))
    M[n[:-1], n[1:]] = Am * n[1:]                 # cooling, n -> n - 1
    M[n[1:], n[:-1]] = Ap * n[1:]                 # heating, n - 1 -> n
    M -= np.diag(M.sum(axis=0))
    times = optimize.CURVE_TIMES_US
    out = {}
    for name in optimize.par.STARTS:
        p0 = osc.thermal(N, optimize.nbar_of(name))
        out[name] = dict(nbar=optimize.nbar_of(name), T_radial_uK=optimize.par.STARTS[name][0], T_axial_uK=optimize.par.STARTS[name][1],
                         n_t=[float(n @ expm(M * t) @ p0) for t in times],
                         populations=[(expm(M * t) @ p0).tolist() for t in optimize.DYNAMICS_TIMES_US])
    return dict(times_us=times.tolist(), dynamics_times_us=optimize.DYNAMICS_TIMES_US, A_minus=Am * 1e6, A_plus=Ap * 1e6, starts=out)


def directions():
    """<n> against time from the default initial temperature in the master equation of the three-level atom with its axial motion, at the
    cooling condition of the illustration, with the probe and the control counter-propagating and co-propagating, and the fraction of atoms
    lost after 10 ms"""
    s = T.Settings(DELTA_MHZ, 1.0, RATIO, 0.0)
    model = T.Model()
    times = optimize.CURVE_TIMES_US
    out = dict(nbar=T.NBAR_START, times_us=times.tolist())
    for name, d in (("counter", -1), ("co", +1)):
        L = model.build(s, T.N_BOUND, probe_direction=d)
        states = L.evolve_many(T.start(T.N_BOUND), times, per_decade=1, m=40, tol=1e-5)
        out[name] = dict(n_t=[T.occupation(st, T.N_BOUND) for st in states], n_10ms=T.occupation(states[-1], T.N_BOUND),
                         lost=1 - float(np.real(np.trace(states[-1]))))
    return out


def _pair(B, depth, g, e):
    E = structure.eigenstates("5S1/2", B, depth)[0]
    return E[structure.STATES.index(e)] - E[structure.STATES.index(g)]


def zeeman():
    """the shifts of the sublevels of 5S1/2 and 5P1/2 from their energies without field, against B (G), from the diagonalization of
    core.structure without trap light; the formula of Breit and Rabi against it; the frequency of the clock pair |1,-1> - |2,+1> and that of
    the pair |1,0> - |2,+2> from their values at B = 0, and the slopes of both, at the depth of the lattice"""
    B = np.linspace(0.0, FIELD_MAX_G, 401)
    out = dict(B_G=B.tolist(), states=[list(s) for s in structure.STATES])
    for level in ("5S1/2", "5P1/2"):
        E0 = structure.eigenstates(level, 0.0)[0]
        E = np.array([structure.eigenstates(level, b)[0] - E0 for b in B])
        p = K.LEVELS[level]
        br = np.array([[D.breit_rabi(F, m, b, p["A_MHz"], p["g_J"], K.G_I) for F, m in structure.STATES] for b in B])
        out[level] = dict(shift_MHz=E.tolist(), breit_rabi_dev_Hz=(1e6 * np.max(np.abs(br - (E + E0)), axis=1)).tolist())
    U = trap.depth_MHz()
    near = np.linspace(0.0, 8.0, 801)
    clock = np.array([_pair(b, U, (1, -1), (2, 1)) for b in near])
    second = np.array([_pair(b, U, (1, 0), (2, 2)) for b in near])
    h = 1e-4
    slope = lambda f, b: (f(b + h) - f(b - h)) / (2 * h)
    clock_f = lambda b: _pair(b, U, (1, -1), (2, 1))
    second_f = lambda b: _pair(b, U, (1, 0), (2, 2)) - _pair(b, U, (1, -1), (2, 1))
    Bs = np.linspace(0.05, FIELD_MAX_G, 400)
    p = K.LEVELS["5S1/2"]
    # the clock pair to second order in B, Eq. (T.33): 2 g_I mu_B B + (3/8) (g_J - g_I)^2 mu_B^2 B^2 / (h nu_hfs), MHz
    quad = 3.0 / 8.0 * (p["g_J"] - K.G_I) ** 2 * K.MU_B_MHZ_PER_G ** 2 / K.GROUND_HFS_MHZ
    logB = np.logspace(-3, np.log10(FIELD_MAX_G), 301)
    out.update(log_G=logB.tolist(), clock_log_kHz=[1e3 * (_pair(b, U, (1, -1), (2, 1)) - clock[0]) for b in logB])
    out.update(near_G=near.tolist(), clock_kHz=(1e3 * (clock - clock[0])).tolist(), second_kHz=(1e3 * (second - second[0])).tolist(),
               clock_expansion_kHz=(1e3 * (2 * K.G_I * K.MU_B_MHZ_PER_G * near + quad * near ** 2)).tolist(),
               slope_B_G=Bs.tolist(), clock_slope_Hz_per_mG=[1e3 * slope(clock_f, b) for b in Bs],      # MHz/G is 1e3 Hz/mG
               second_slope_Hz_per_mG=[1e3 * slope(second_f, b) for b in Bs], quadratic_Hz_per_G2=1e6 * quad,
               linear_Hz_per_G=1e6 * 2 * K.G_I * K.MU_B_MHZ_PER_G,
               clock_field_G=structure.clock_field(U), clock_field_free_G=structure.clock_field(0.0),
               clock_field_estimate_G=D.clock_field_estimate(p["A_MHz"], p["g_J"], K.G_I),
               g_F={"5S1/2": [slope(lambda b, F=F: structure.eigenstates("5S1/2", b)[0][structure.STATES.index((F, 1))]
                                    - structure.eigenstates("5S1/2", b)[0][structure.STATES.index((F, 0))], 0.0)
                              / K.MU_B_MHZ_PER_G for F in (1, 2)],
                    "5P1/2": [slope(lambda b, F=F: structure.eigenstates("5P1/2", b)[0][structure.STATES.index((F, 1))]
                                    - structure.eigenstates("5P1/2", b)[0][structure.STATES.index((F, 0))], 0.0)
                              / K.MU_B_MHZ_PER_G for F in (1, 2)]},
               depth_MHz=U)
    return out


def _dipoles():
    """the signed dipole amplitudes A_q[e, g] / <J||er||J'> at zero field of the couplings of the two Lambda systems: the probe (sigma+) from
    |1,m> and the control (sigma-) from |2,m+2> to |2',m+1> and |1',m+1>, m = -1 (clock) and 0 (second)"""
    A = structure.absorption(0.0, 0.0)
    i = {s: k for k, s in enumerate(structure.STATES)}
    out = {}
    for name, m in (("clock", -1), ("second", 0)):
        out[name] = dict(probe=[float(A[1][i[(F, m + 1)], i[(1, m)]]) for F in (2, 1)],
                         control=[float(A[-1][i[(F, m + 1)], i[(2, m + 2)]]) for F in (2, 1)])
    return out


def branching():
    """the branching ratios of the decay of |2',0> into the ground sublevels, sum_q |A_q[e, g]|^2"""
    A = structure.absorption(0.0, 0.0)
    e = structure.STATES.index((2, 0))
    return {"%d,%d" % g: float(sum(abs(A[q][e, k]) ** 2 for q in (-1, 0, 1))) for k, g in enumerate(structure.STATES)}


def field():
    """near zero field, at the settings of the illustration: the offset delta_Z of the two-photon resonance of the second Lambda system from
    that of the clock pair (Eq. T.36) from the diagonalization at the depth of the lattice, the light shift and the width of the narrow state
    of each system from the Rabi frequencies of its control and probe (Eq. T.37), and the field at which the narrow resonance of the second
    system lies on the red sideband (Eq. T.38); up to 40 G, the detunings of the probe and the control from the transitions out of the
    sublevels outside the clock pair, from their detuning on the transitions of the clock pair, with the Zeeman shifts of the diagonalization
    at the depth of the lattice, and their values to first order in B (Eq. T.39)"""
    U = trap.depth_MHz()
    Delta = DELTA_MHZ * MHZ
    Oc, Op = at_condition(Delta)
    dp = _dipoles()
    c2 = Oc * dp["second"]["control"][0] / dp["clock"]["control"][0]
    p2 = Op * dp["second"]["probe"][0] / dp["clock"]["probe"][0]
    narrow1, narrow2 = D.narrow_shift(Delta, np.hypot(Oc, Op)), D.narrow_shift(Delta, np.hypot(c2, p2))
    width1, width2 = D.dressed_widths(Delta, np.hypot(Oc, Op), G)[0], D.dressed_widths(Delta, np.hypot(c2, p2), G)[0]
    second = lambda B: _pair(B, U, (1, 0), (2, 2)) - _pair(B, U, (1, -1), (2, 1))     # MHz
    B_low = np.linspace(-0.15, 0.15, 301)
    dz = np.array([second(b) for b in B_low])
    B_star = brentq(lambda b: MHZ * second(b) + narrow2 - WZ, 0.0, 0.3, xtol=1e-12)
    slope = (second(1e-3) - second(-1e-3)) / 2e-3 * 1e3                 # kHz/G, at zero field
    linear = 0.5 * (K.LEVELS["5S1/2"]["g_J"] - K.G_I) * K.MU_B_MHZ_PER_G * 1e3   # kHz/G, (g_J - g_I) mu_B / 2h
    # the second system at B_star, at the probe frequency of the clock dark resonance: its spectrum on the carrier, in units of its own S_0
    S2_carrier = D.absorption(-MHZ * second(B_star), Delta, c2, p2, G) / (p2 ** 2 / G)
    S2_red = D.absorption(WZ - MHZ * second(B_star), Delta, c2, p2, G) / (p2 ** 2 / G)
    # the detunings of the tones from the transitions out of the other sublevels, minus their detuning on the clock transitions
    B = np.linspace(0.0, FIELD_MAX_G, 401)
    leaks = (("probe", (1, 0), (2, 1)), ("probe", (1, 1), (2, 2)), ("control", (2, -1), (2, -2)), ("control", (2, 0), (2, -1)),
             ("control", (2, 2), (2, 1)))
    clock = {"probe": ((1, -1), (2, 0)), "control": ((2, 1), (2, 0))}
    first = {"probe": lambda g: 2.0 / 3.0 * (g[1] + 1), "control": lambda g: (1 - g[1]) / 3.0}   # Eq. (T.39), in units of mu_B B
    rel = {"%s %d,%d" % (t, *g): [] for t, g, _ in leaks}
    for b in B:
        Eg, Ee = structure.eigenstates("5S1/2", b, U)[0], structure.eigenstates("5P1/2", b, U)[0]
        nu = lambda g, e: Ee[structure.STATES.index(e)] - Eg[structure.STATES.index(g)]
        for t, g, e in leaks:
            rel["%s %d,%d" % (t, *g)].append(-(nu(g, e) - nu(*clock[t])))
    return ARRAYS(B_low_G=B_low, delta_Z_kHz=1e3 * dz, narrow_kHz=narrow1 / MHZ * 1e3, narrow2_kHz=narrow2 / MHZ * 1e3,
                  width_kHz=width1 / MHZ * 1e3, width2_kHz=width2 / MHZ * 1e3, omega_z_kHz=WZ / MHZ * 1e3, B_star_G=B_star,
                  slope_kHz_per_G=slope, linear_kHz_per_G=linear, S2_carrier=S2_carrier, S2_red=S2_red,
                  B_G=B, leaks=rel, leaks_first={k: [-first[k.split()[0]]((0, int(k.split()[1].split(",")[1]))) * K.MU_B_MHZ_PER_G * b
                                                     for b in B] for k in rel},
                  coefficients={k: first[k.split()[0]]((0, int(k.split()[1].split(",")[1]))) for k in rel},
                  dipoles=dp, branching=branching(), depth_MHz=U)


def _two_path_fano(Delta, Oc, Op, kc, kp, offset=0.0, paths=2):
    """the Lambda system of control Omega_c and probe Omega_p on its path through F' = 2, detuned by Delta, and kappa_c Omega_c and kappa_p
    Omega_p on its path through F' = 1, detuned by Delta + omega'_hfs (core.spectrum.Fano, in the frame of its F = 1 sublevel and the probe,
    the offset nu of the probe from the two-photon resonance of the clock pair). offset is the two-photon detuning of the system at nu = 0,
    -delta_Z for the second system. With paths = 1 the path through F' = 1 is left out"""
    if paths == 1:
        H = np.array([[-Delta - 0.5j * G, Oc / 2], [Oc / 2, -offset]], complex)
        return SP.Fano(H, np.array([Op / 2, 0.0]), ["|F′=2⟩", "|F=2⟩"], WZ, Op)
    H = np.array([[-Delta - 0.5j * G, 0, Oc / 2], [0, -(Delta + HFS_E) - 0.5j * G, kc * Oc / 2], [Oc / 2, kc * Oc / 2, -offset]], complex)
    return SP.Fano(H, np.array([Op / 2, kp * Op / 2, 0.0]), ["|F′=2⟩", "|F′=1⟩", "|F=2⟩"], WZ, Op)


def paths():
    """the clock and the second Lambda system through both excited hyperfine levels, at the detuning and probe ratio of the illustration:
    the control lowered so that the narrow peak of the clock system lies on the red sideband again, and the field (the offset delta_Z) that
    puts that of the second system there too; the amplitude of each path and of their sum, and the spectra, from core.spectrum; the closed
    forms of core.dressed.two_paths, Eqs. (T.42) to (T.46), against them; and both against the detuning"""
    Delta = DELTA_MHZ * MHZ
    Oc0, Op0 = at_condition(Delta)
    dp = _dipoles()
    k = {name: (dp[name]["control"][1] / dp[name]["control"][0], dp[name]["probe"][1] / dp[name]["probe"][0]) for name in dp}
    scale = {name: (dp[name]["control"][0] / dp["clock"]["control"][0], dp[name]["probe"][0] / dp["clock"]["probe"][0]) for name in dp}
    clock = lambda s, n=2: _two_path_fano(Delta, s * Oc0, s * Op0, *k["clock"], paths=n)
    s = brentq(lambda s: clock(s).narrow()[0] - WZ, 0.5, 1.0, xtol=1e-12)
    Oc, Op = s * Oc0, s * Op0
    c2, p2 = Oc * scale["second"][0], Op * scale["second"][1]
    second = lambda off, n=2: _two_path_fano(Delta, c2, p2, *k["second"], offset=off, paths=n)
    dZ = brentq(lambda z: second(-z).narrow()[0] - WZ, 0.0, WZ, xtol=1e-9)
    f1, f2 = clock(s), second(-dZ)
    nu = MHZ * 1e-3 * np.unique(np.concatenate([np.linspace(-700.0, 700.0, 2801), np.linspace(280.0, 320.0, 401)]))
    out = dict(scale=s, Omega_c_MHz=Oc / MHZ, Omega_p_MHz=Op / MHZ, Omega_c0_MHz=Oc0 / MHZ, delta_Z_kHz=dZ / MHZ * 1e3, nu_kHz=(nu / MHZ * 1e3).tolist(),
               kappa=k, S0_second=f2.S0 / f1.S0, Delta_MHz=DELTA_MHZ, hfs_MHz=K.EXCITED_HFS_MHZ, omega_z_kHz=WZ / MHZ * 1e3)
    for name, f, off, cc, pp in (("clock", f1, 0.0, Oc, Op), ("second", f2, -dZ, c2, p2)):
        P = f.paths(nu)
        cf = D.two_paths(nu + off, Delta, HFS_E, cc, pp, *k[name], G)
        c = f.cancellation() if name == "clock" else None
        x0 = D.two_paths(np.array([0.0]), Delta, HFS_E, cc, pp, *k[name], G)["nu0"].real - off   # the minimum of |A|, near its closed form
        m = minimize_scalar(lambda v: abs(f.amplitude([v])[0]), bounds=(x0 - 0.1 * WZ, x0 + 0.1 * WZ), method="bounded",
                            options=dict(xatol=1e-9))
        out[name] = dict(path2_re=(P[0].real).tolist(), path2_im=(P[0].imag).tolist(), path1_re=(P[1].real).tolist(), path1_im=(P[1].imag).tolist(),
                         spectrum=(f.spectrum(nu) / f1.S0).tolist(), single=(_two_path_fano(Delta, cc, pp, *k[name], offset=off, paths=1).spectrum(nu)
                                                                             / f1.S0).tolist(),
                         closed_re=cf["A"].real.tolist(), closed_im=cf["A"].imag.tolist(),
                         narrow_kHz=f.narrow()[0] / MHZ * 1e3, width_kHz=f.narrow()[1] / MHZ * 1e3, peak=f.peak()[1] / f.S0,
                         minimum_kHz=m.x / MHZ * 1e3, depth=2 * m.fun / f.S0,
                         zero2_kHz=nu[int(np.argmin(np.abs(P[0])))] / MHZ * 1e3, zero1_kHz=nu[int(np.argmin(np.abs(P[1])))] / MHZ * 1e3,
                         closed=dict(nu0_kHz=(cf["nu0"].real - off) / MHZ * 1e3, sigma_kHz=(cf["sigma"].real - off) / MHZ * 1e3,
                                     width_kHz=-2 * cf["sigma"].imag / MHZ * 1e3, height=cf["height"],
                                     zero2_kHz=(cf["zero_first"].real - off) / MHZ * 1e3, zero1_kHz=(cf["zero_second"].real - off) / MHZ * 1e3,
                                     depth=(G / (2 * HFS_E)) ** 2 * (k[name][0] - k[name][1]) ** 2 * (1 + k[name][1] ** 2)),
                         carrier=float(f.spectrum([0.0])[0] / f.S0), red=float(f.spectrum([WZ])[0] / f.S0), blue=float(f.spectrum([-WZ])[0] / f.S0),
                         cancellation=c)
    # against the detuning: the control at the cooling condition of the closed forms at each detuning, the probe ratio of the illustration
    scan = []
    for Dl in MHZ * np.logspace(1.0, np.log10(2000.0), 25):
        cc, pp = at_condition(Dl)
        for name in ("clock", "second"):
            ccs, pps = cc * scale[name][0], pp * scale[name][1]
            f = _two_path_fano(Dl, ccs, pps, *k[name])
            cf = D.two_paths(np.array([0.0]), Dl, HFS_E, ccs, pps, *k[name], G)
            x0 = cf["nu0"].real
            m = minimize_scalar(lambda v: abs(f.amplitude([v])[0]), bounds=(0.9 * x0, 1.1 * x0), method="bounded",
                                options=dict(xatol=1e-7 * abs(x0)))
            scan.append(dict(system=name, Delta_MHz=Dl / MHZ, minimum_kHz=m.x / MHZ * 1e3, depth=2 * m.fun / f.S0,
                             narrow_kHz=f.narrow()[0] / MHZ * 1e3, width_kHz=f.narrow()[1] / MHZ * 1e3, peak=f.peak()[1] / f.S0,
                             closed_minimum_kHz=x0 / MHZ * 1e3, closed_narrow_kHz=cf["sigma"].real / MHZ * 1e3,
                             closed_width_kHz=-2 * cf["sigma"].imag / MHZ * 1e3, closed_height=cf["height"],
                             closed_depth=(G / (2 * HFS_E)) ** 2 * (k[name][0] - k[name][1]) ** 2 * (1 + k[name][1] ** 2)))
    out["scan"] = scan
    return out


TONE_DESIGNS = (("D1", "10_trajectories", "optimum.json"), ("D2", "13_second_drive", "final.json"))          # the clouds of the page on two probe tones
TONE_STARTS = ("default", "hotter")                                                                          # their initial temperatures (config.STARTS)
TONE_XI = (0.0, 0.1, 0.15, 0.2, 0.25, 0.3, 0.36, 0.5, 0.7, 1.0)                                               # ratios of the amplitudes of the two drive tones
TONE_KHZ = np.arange(-400.0, 401.0, 5.0)                                                                       # offsets of a probe component from that of the design
TONE_SHIFTS, TONE_GAPS = np.arange(-60.0, 61.0, 10.0), np.array([g for g in np.arange(-150.0, 151.0, 10.0) if g])     # of the main component, and of the next from it


def probe_tones():
    """one probe frequency or the three of two drive tones on the acousto-optic modulator, for the moving cloud of three-level atoms at the designs TONE_DESIGNS.
    core.cloud.local_resonance gives the detuning, the light shift, the axial frequency and the two-photon detuning at each distance from the axis. An atom crosses the
    core many times while it cools, so that its cooling and heating rates are those of Eq. (T.22) averaged over its orbit (core.orbits.thermal_orbits), with the recoil
    of the photons scattered on the carrier. The components of the probe add their rates, Eq. (T.51). Leaks out of the clock pair are left out"""
    import config
    from core import beat, cloud as CL, ensemble as EN, orbits as OB
    chapters = os.path.join(os.path.dirname(HERE), "chapters")
    out = {}
    for line, chapter, name in TONE_DESIGNS:
        q = optimize.load(os.path.join(chapters, chapter, "results"), name)
        x = q["refinement"]["x"] if name == "optimum.json" else next(r["x"] for r in q["lines"][line]["rows"] if r["name"].startswith("second tone"))
        x = np.array(x, float)[:7]
        p = EN.problem(line, "diagonal")
        s, r = p.settings(x), np.linspace(0.05, CL.cut_radius_um(), 60)
        here = [CL.local_resonance(p, x, a) for a in r]
        col = {k: np.array([h[k] for h in here]) for k in here[0]}
        light = np.array([CL.Site(p, a).p for a in r])                            # the intensity of the cooling light over that on the axis
        at = lambda key, a: np.interp(a, r, col[key] if key in col else light)
        gamma, k = p.model.S.gamma, 2 * np.pi / (K.D1 if line == "D1" else K.D2)["wavelength_nm"] * 1e3                     # rad/us, 1/um
        eta2 = lambda wz: k ** 2 * K.HBAR / K.MASS * 1e6 / (2 * wz)                # (um^2/us) / (um^2 rad/us)

        def rates_at(a, nu_kHz):
            """the cooling rate less the heating one, and the heating with the recoil of the carrier (1/us), of a probe of the whole power at the offset nu"""
            Dl, wz, amp = MHZ * at("Delta_MHz", a), MHZ * 1e-3 * at("omega_z_kHz", a), np.sqrt(at("light", a))
            S = lambda d: D.absorption(d, Dl, s.Omega_c * amp, s.Omega_p * amp, gamma)
            d = MHZ * 1e-3 * (at("delta_eff_kHz", a) + nu_kHz)
            up, down = 4 * eta2(wz) * S(d + wz), 4 * eta2(wz) * S(d - wz)
            return up - down, down + 0.4 * eta2(wz) * S(d), wz
        eps = col["epsilon_kHz"]
        rings = [float(r[i] - eps[i] * (r[i + 1] - r[i]) / (eps[i + 1] - eps[i])) for i in range(len(r) - 1) if eps[i] * eps[i + 1] < 0]
        e = dict(r_um=r, epsilon_kHz=eps, width_kHz=col["gamma_plus_kHz"], omega_z_kHz=col["omega_z_kHz"], delta_plus_kHz=col["delta_plus_kHz"], Delta_MHz=col["Delta_MHz"],
                 light=light, Omega_MHz=s.Omega / MHZ, stark_MHz=float((col["Delta_MHz"][-1] - col["Delta_MHz"][0]) / (light[0] - light[-1])), rings_um=rings, x=x, starts={})
        for start in TONE_STARTS:
            T_r, T_ax = config.STARTS[start]
            orbits, _ = OB.thermal_orbits(T_r)
            w = np.array([o["weight"] for o in orbits])
            R = np.array([np.clip(o["r_um"], r[0], r[-1]) for o in orbits])           # orbits x times
            net, heat = np.empty((len(orbits), len(TONE_KHZ))), np.empty((len(orbits), len(TONE_KHZ)))
            for j, nu in enumerate(TONE_KHZ):
                a, b, wz = rates_at(R, nu)
                net[:, j], heat[:, j] = a.mean(axis=1), b.mean(axis=1)
            n0 = K.KB * T_ax * 1e-6 / (K.HBAR * wz.mean(axis=1) * 1e6)

            def cloud(parts):
                """<n> of the cloud after 10 ms for the components (offset in kHz, share of the probe power of the design)"""
                W, H = (sum(share * np.array([np.interp(nu, TONE_KHZ, row) for row in table]) for nu, share in parts) for table in (net, heat))
                rest = H / W
                return float(np.sum(w * (rest + (n0 - rest) * np.exp(-W * 1e4))))
            one = min((cloud([(a, 1.0)]), a) for a in TONE_SHIFTS)
            best, limited = [], []                                                # with the power of the probe free, its first line as strong as one tone, and at the peak
            for xi in TONE_XI:                                                    # power of one tone on the modulator
                p, _ = beat.lines(xi)
                for out_, first in ((best, 1.0), (limited, p[0])):
                    part = lambda a, g: [(a + k * g, first * q / p[0]) for k, q in enumerate(p)]
                    n, a, g = min([(cloud(part(a, g)), a, g) for a in TONE_SHIFTS for g in TONE_GAPS] if xi else [one + (0.0,)])
                    out_.append(dict(xi=xi, n=n, over_one=n / one[0], shift_kHz=float(a), gap_kHz=float(g)))
            inside, outside = float(w[R.max(axis=1) < rings[0]].sum()), float(w[R.min(axis=1) > rings[0]].sum())
            e["starts"][start] = dict(one=one[0], one_shift_kHz=float(one[1]), design=cloud([(0.0, 1.0)]), inside=inside, outside=outside, best=best, limited=limited,
                                      period_us=float(np.sum(w * np.array([o["period_us"] for o in orbits]))))
        # one orbit of the default start that crosses the ring: the distance from the axis and the cooling rate of the main probe and of a component 60 kHz lower
        orbits, _ = OB.thermal_orbits(config.STARTS["default"][0])
        o = min(orbits, key=lambda o: abs(o["r_min_um"] - 0.35 * rings[0]) + abs(o["r_max_um"] - 1.75 * rings[0]))
        a = np.clip(np.concatenate([o["r_um"], o["r_um"]]), r[0], r[-1])
        e["orbit"] = dict(t_us=np.arange(len(a)) * o["period_us"] / len(o["r_um"]), r_um=a, main=1e6 * rates_at(a, 0.0)[0], lower=1e6 * rates_at(a, -60.0)[0], period_us=o["period_us"])
        out[line] = ARRAYS(**{key: (ARRAYS(**v) if isinstance(v, dict) and key == "orbit" else v) for key, v in e.items()})
    xis = np.linspace(0.0, 1.0, 51)
    return dict(xi=TONE_XI, power=dict(xi=xis.tolist(), lines=[beat.lines(a)[0] for a in xis], total=[beat.lines(a)[1] for a in xis]), lines=out)


PAIR_X = (1.58, -1.0, 0.0, 10.0, -975.0, -0.301, 3.0)              # core.stretched: a detuning near that of the clouds, epsilon = 0, and a field of 3 G
PAIR_ANGLES = (4.0, 6.0, 8.0, 10.0, 12.0, 15.0, 19.0, 24.0)
PAIR_FIELD_G = 3.0
PAIR_FIELDS_G = (-60.0, -50.0, -40.0, -30.0, -20.0, -10.0, -5.0, 5.0, 10.0, 20.0, 30.0, 40.0, 50.0)      # of Sect. T.38, at PAIR_FIELD_DEG
PAIR_FIELD_DEG = 10.0


def stretched():
    """the stretched pairs of Sects. T.34 to T.38: the shares of the polarizations of the light about a field at the angle theta from the fiber, for a beam that is circular
    about the fiber and for the two linear ones, the rates and <n> of the pair along the fiber at PAIR_X, and the shifts of the pairs in the field"""
    from core import d1, stretched as ST
    grid = np.linspace(0.0, 90.0, 91)
    shares = {name: np.array([ST.fractions(light, np.deg2rad(a)) for a in grid]) for name, light in (("circular", (1.0, 0.0)), ("in plane", (ST.HALF, -ST.HALF)))}
    p = ST.StretchedProblem("along")
    rows = []
    for a in PAIR_ANGLES:
        x = list(PAIR_X) + [a]
        exact = ST.on_axis(p, x, state=(1, 1))
        d1.COUPLINGS_OFF = ST.OPENED
        closed_set = ST.on_axis(p, x, state=(1, 1))
        d1.COUPLINGS_OFF = ()
        rows.append(dict(angle_deg=a, exact=exact, closed_set=closed_set, **ST.closed_form(p, x)))
        print("theta = %4.1f deg: closed form %.2e, the closed set %.2e, every transition %.2e" % (a, rows[-1]["n"], closed_set["n_10ms"], exact["n_10ms"]), flush=True)
    fine = np.linspace(3.0, 30.0, 109)
    curve = [ST.closed_form(p, list(PAIR_X) + [a]) for a in fine]
    p.lower[6], strong = -100.0, []
    for B in PAIR_FIELDS_G:
        x = list(PAIR_X[:6]) + [B, PAIR_FIELD_DEG]
        if p.accepts(x):
            strong.append(dict(B_G=B, exact=ST.on_axis(p, x, state=(1, 1)), **ST.closed_form(p, x)))
            print("B = %+5.1f G: closed form %.2e, every transition %.2e" % (B, strong[-1]["n"], strong[-1]["exact"]["n_10ms"]), flush=True)
    fields = np.arange(-60.0, 50.5, 1.0) + 0.001                   # off zero, where the sublevels are degenerate
    rates_B = [ST.closed_form(p, list(PAIR_X[:6]) + [B, PAIR_FIELD_DEG]) for B in fields]
    E = lambda B: dict(zip(structure.STATES, structure.eigenstates("5S1/2", B, trap.depth_MHz())[0]))
    slope = {"%d,%+d %d,%+d" % (g + e): float(1e3 * ((lambda u, v: (u[e] - u[g]) - (v[e] - v[g]))(E(PAIR_FIELD_G + 1e-3), E(PAIR_FIELD_G - 1e-3))) / 2) for g, e in (
        ((1, 1), (2, 1)), ((1, 1), (2, 2)), ((1, -1), (2, 1)), ((1, 0), (2, 2)))}                                                           # kHz/mG
    s = p.settings(list(PAIR_X) + [10.0])
    width = D.dressed_widths(MHZ * s.Delta_MHz, s.Omega, G)[0] / MHZ * 1e3
    S = d1.Structure(PAIR_FIELD_G, trap.depth_MHz())
    dipoles = {"%d,%+d %+d" % (g + (q,)): float(abs(S.A[q][S.ge[(2, 2)], S.g[g]]) ** 2) for g, q in (((1, 1), 1), ((2, 1), 1), ((2, 2), 0))}
    return dict(x=PAIR_X, grid_deg=grid.tolist(), shares={k: v.tolist() for k, v in shares.items()}, rows=rows, slope_kHz_per_mG=slope, width_kHz=float(width), dipoles=dipoles,
                strong=strong, strong_curve=dict(B_G=fields.tolist(), **{k: [c[k] for c in rates_B] for k in ("emptying", "emptying_10", "detuning_22_MHz", "detuning_10_MHz", "n")}),
                curve=dict(angle_deg=fine.tolist(), n=[c["n"] for c in curve], floor=curve[0]["floor"], emptying=[c["emptying"] for c in curve], cooling=curve[0]["cooling"]))


if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] in ([], ["stretched"]):
        optimize.save(RESULTS, "stretched.json", stretched())
        print("results/stretched.json written")
        if sys.argv[1:]:
            sys.exit()
    if sys.argv[1:] != ["probe_tones"]:
        optimize.save(RESULTS, "theory.json", dict(Gamma_MHz=G / MHZ, omega_z_kHz=WZ / MHZ * 1e3, eta=ETA, nbar_start=T.NBAR_START, Delta_MHz=DELTA_MHZ, ratio=RATIO,
                                                   weak_ratio=WEAK_RATIO, eta_check=ETA_SCALE * ETA, N_check=N_CHECK, two_level=two_level(),
                                                   interference=interference(), dressed=dressed(), autler_townes=autler_townes(), fano=fano(),
                                                   sidebands=sidebands(), rates=rates(), detuning=detuning(), weak_probe=weak_probe(),
                                                   dynamics=dynamics(), directions=directions(), zeeman=zeeman(), field=field(), paths=paths()))
        print("results/theory.json written")
    optimize.save(RESULTS, "probe_tones.json", probe_tones())
    print("results/probe_tones.json written")
