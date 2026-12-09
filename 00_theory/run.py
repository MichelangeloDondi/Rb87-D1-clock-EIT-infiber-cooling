"""The computations of chapter 0, which writes results/theory.json for plots.py and checks.py:

    python run.py

It evaluates the closed forms of core/dressed.py at the parameters of the lattice, and computes each of them a second time from the
eigenvalues of the non-Hermitian Hamiltonian H - i Gamma |e><e| / 2, which contains no approximation of the dressed-state derivation:

    dressed     the light shift and the widths of the dressed states against the Rabi frequency (Eqs. 0.7, 0.8)
    fano        the excitation spectrum of a weak probe (Eq. 0.10)
    rates       the cooling and heating rates and the stationary <n> against the placement (Eqs. 0.15 to 0.18)
    detuning    the floor, the narrow width and the control at the cooling condition against the detuning (Eqs. 0.19 to 0.21)
    weak_probe  the cooling and heating rates against the excitation spectrum sampled at the motional sidebands (Eq. 0.16)
    dynamics    <n>(t) and the populations P_n(t) from the rate equation (Eq. 0.17) for the three starts of config.py
    directions  <n> after 10 ms from the master equation of the three-level atom with its motion (core.threelevel, the model of chapter 1)
                at the settings of the illustration, with the probe against the control and with the probe along it

The run takes about a minute on one core.
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from scipy.linalg import expm                                     # noqa: E402
from core import dressed as D, threelevel as T, optimize, oscillator as osc          # noqa: E402

RESULTS = os.path.join(HERE, "results")
DELTA_MHZ = 250.0                  # the detuning of the illustration, close to the optimum of chapter 1
RATIO = 0.015                      # the probe ratio of the illustration
WEAK_RATIO = 1e-3                  # the probe ratio of the non-Hermitian check of the excitation spectrum
ETA_SCALE = 0.1                    # the Lamb-Dicke parameter of the non-Hermitian check of the rates, in units of eta
N_CHECK = 8                        # axial levels of that check
G, WZ, ETA = T.GAMMA, T.OMEGA_Z, T.ETA
MHZ = T.TWO_PI                     # one MHz in rad/us


def at_condition(Delta, r=RATIO, p=1.0):
    """(Omega_c, Omega_p) at the placement p and probe ratio r"""
    Om = np.sqrt(p * D.cooling_condition(Delta, WZ))
    return Om / np.sqrt(1 + r ** 2), r * Om / np.sqrt(1 + r ** 2)


def internal_heff(Delta, delta, Oc, Op):
    """H - i Gamma |e><e| / 2 of the Lambda system in the basis g1, g2, e"""
    return np.array([[Delta + delta, 0, Op / 2], [0, Delta, Oc / 2], [Op / 2, Oc / 2, -0.5j * G]], complex)


def dressed():
    Delta = DELTA_MHZ * MHZ
    Om = MHZ * np.logspace(0, 2, 201)
    plus, minus = D.dressed_widths(Delta, Om, G)
    check = []
    for O in MHZ * np.logspace(0, 2, 9):
        lam = np.linalg.eigvals(np.array([[Delta, O / 2], [O / 2, -0.5j * G]]))
        lam = lam[np.argsort(lam.real)]                  # the broad state lies near |e>, below the narrow one
        check.append(dict(Omega_MHz=O / MHZ, shift_MHz=(lam[1].real - Delta) / MHZ, width_plus_MHz=-2 * lam[1].imag / MHZ,
                          width_minus_MHz=-2 * lam[0].imag / MHZ))
    return dict(Delta_MHz=DELTA_MHZ, Omega_MHz=(Om / MHZ).tolist(), shift_MHz=(D.narrow_shift(Delta, Om) / MHZ).tolist(),
                width_plus_MHz=(plus / MHZ).tolist(), width_minus_MHz=(minus / MHZ).tolist(),
                Omega_condition_MHz=np.sqrt(D.cooling_condition(Delta, WZ)) / MHZ, check=check)


def fano():
    """the excitation rate of an atom in |g1> by the probe, in units of Omega_p^2 / Gamma, the rate on resonance without the control"""
    Delta = DELTA_MHZ * MHZ
    Oc, _ = at_condition(Delta)
    unit = lambda Op: Op ** 2 / G
    wide = MHZ * np.linspace(-320.0, 40.0, 3601)
    zoom = MHZ * np.linspace(-0.8, 0.8, 3201)
    spectrum = lambda d: (D.absorption(d, Delta, Oc, 1.0, G) / unit(1.0)).tolist()
    check = []

    def eigen(d, Op):
        lam = np.linalg.eigvals(internal_heff(Delta, d, Oc, Op))
        lam = lam[np.argmin(np.abs(lam - (Delta + d)))]        # the eigenstate that continues |g1>
        return -2 * lam.imag / unit(Op)
    Op = WEAK_RATIO * Oc
    points = np.unique(np.round(np.concatenate([np.linspace(-300.0, 30.0, 12), np.linspace(-0.8, 0.8, 17), [-WZ / MHZ, WZ / MHZ]]), 9))
    for d in MHZ * points:
        # extrapolated to a vanishing probe from Omega_p and 2 Omega_p, which removes the power broadening to fourth order in Omega_p
        check.append(dict(delta_MHz=d / MHZ, eigen=(4 * eigen(d, Op) - eigen(d, 2 * Op)) / 3,
                          closed=D.absorption(d, Delta, Oc, Op, G) / unit(Op)))
    marks = {name: D.absorption(x, Delta, Oc, 1.0, G) / unit(1.0) for name, x in (("carrier", 0.0), ("red", WZ), ("blue", -WZ))}
    return dict(Delta_MHz=DELTA_MHZ, Omega_c_MHz=Oc / MHZ, omega_z_MHz=WZ / MHZ, wide_MHz=(wide / MHZ).tolist(), wide=spectrum(wide),
                zoom_MHz=(zoom / MHZ).tolist(), zoom=spectrum(zoom), marks=marks, check=check,
                narrow_MHz=D.narrow_shift(Delta, Oc) / MHZ)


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
    out = dict(placement=p.tolist(), floor=D.floor(Delta, G))
    Oc, Op = at_condition(Delta, p=p)
    Am, Ap, W, n = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA)
    out.update(A_minus=(Am * 1e6).tolist(), A_plus=(Ap * 1e6).tolist(), W=(W * 1e6).tolist(), n_ss=n.tolist())
    check = []
    for pc in np.linspace(0.9, 1.1, 9):
        Oc, Op = at_condition(Delta, p=pc)
        am, ap = eigen_rates(Delta, Oc, Op, ETA_SCALE * ETA)
        cm, cp, _, _ = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA_SCALE * ETA)
        check.append(dict(placement=pc, A_minus=am * 1e6, A_plus=ap * 1e6, A_minus_closed=cm * 1e6, A_plus_closed=cp * 1e6))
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
    return dict(Delta_MHz=(Delta / MHZ).tolist(), floor=D.floor(Delta, G).tolist(), n_ss=n.tolist(), width_kHz=(gp / MHZ * 1e3).tolist(),
                Omega_c_MHz=(Oc / MHZ).tolist(), W=(W * 1e6).tolist())


def weak_probe():
    """A_-/+ against (2 eta)^2 times the excitation spectrum at delta = +/- omega_z, at the cooling condition, against the probe ratio"""
    Delta = DELTA_MHZ * MHZ
    out = []
    for r in np.logspace(-3, np.log10(0.3), 13):
        Oc, Op = at_condition(Delta, r=r)
        Am, Ap, _, _ = D.rates(Delta, Oc, Op, WZ, G, 2 * ETA)
        Sm, Sp = ((2 * ETA) ** 2 * D.absorption(x, Delta, Oc, Op, G) for x in (WZ, -WZ))
        out.append(dict(ratio=r, minus=Am / Sm, plus=Ap / Sp))
    return out


def dynamics():
    """the rate equation (0.17) over the bound axial levels at the cooling condition, from each start of config.py: <n>(t), and P_n at the
    times of core.optimize.DYNAMICS_TIMES_US. The level N - 1 has no level above it, so that the truncation conserves the atoms"""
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
    for start in optimize.par.STARTS:
        p0 = osc.thermal(N, optimize.nbar_of(start))
        out[start] = dict(nbar=optimize.nbar_of(start), T_radial_uK=optimize.par.STARTS[start][0], T_axial_uK=optimize.par.STARTS[start][1],
                          n_t=[float(n @ expm(M * t) @ p0) for t in times],
                          populations=[(expm(M * t) @ p0).tolist() for t in optimize.DYNAMICS_TIMES_US])
    return dict(times_us=times.tolist(), dynamics_times_us=optimize.DYNAMICS_TIMES_US, A_minus=Am * 1e6, A_plus=Ap * 1e6, starts=out)


def directions():
    """<n> after 10 ms from the default start in the master equation of the three-level atom with its axial motion, at the cooling condition
    of the illustration, with the probe and the control counter-propagating and co-propagating, and the fraction of atoms lost"""
    s = T.Settings(DELTA_MHZ, 1.0, RATIO, 0.0)
    model = T.Model()
    out = dict(nbar=T.NBAR_START)
    for name, d in (("counter", -1), ("co", +1)):
        n, lost = model.after(s, probe_direction=d)
        out[name] = dict(n_10ms=float(n), lost=float(lost))
    return out


if __name__ == "__main__":
    optimize.save(RESULTS, "theory.json", dict(Gamma_MHz=G / MHZ, omega_z_kHz=WZ / MHZ * 1e3, eta=ETA, nbar_start=T.NBAR_START, Delta_MHz=DELTA_MHZ, ratio=RATIO,
                                               weak_ratio=WEAK_RATIO, eta_check=ETA_SCALE * ETA, N_check=N_CHECK, dressed=dressed(),
                                               fano=fano(), rates=rates(), detuning=detuning(), weak_probe=weak_probe(),
                                               dynamics=dynamics(), directions=directions()))
    print("results/theory.json written")
