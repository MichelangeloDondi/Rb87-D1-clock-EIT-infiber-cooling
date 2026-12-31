"""Light that changes during the cooling (chapter 38). Every coordinate x of a problem of core.free or core.ensemble, and the power and the frequency of every tone, may follow

    x(t) = x + a exp(-t / tau),        P(t) = P exp(p exp(-t / tau)),        f(t) = f + s exp(-t / tau),                                                                    (1)

which end at the settings x. The coordinates keep the light in two-photon resonance while the light shifts change, as a sequence that programs power and frequency together does, and p and s change one parameter
of the laboratory alone. The light is constant in each of the intervals between EDGES_MS, at the mean of exp(-t / tau) over the interval.

The estimate of core.level_rates follows the chains of the axial levels through the intervals. Where the dark state of an interval differs from that of the one before, the difference goes to the chain of the
atoms outside. The trajectories of core.trajectories keep the state of each atom through the change, since the phases of the tones continue."""
import copy

import numpy as np
import scipy.linalg as sla

from . import ensemble as EN, free as F, level_rates as LR, trajectories as TR

EDGES_MS = np.array([0.0, 0.2, 0.5, 0.9, 1.5, 2.3, 3.5, 5.0, 10.0])          # of the intervals. The light has reached its end within the last one for tau below 2 ms
WINDOW_US = (7e3, 8.5e3, 1e4)


MODULATORS, MODULATORS_PAIR = "one laser with its modulators", "one laser with its modulators, stretched pair"
LASER = {MODULATORS: "D2 tone", MODULATORS_PAIR: "D2 stretched, 50 G"}          # the clouds of core.clouds whose tones all come from one laser, an EOM with two drives and an AOM


def problem(scheme, line, extinction_dB=None, phase_deg=0.0, error_mG=0.0):
    """core.free.problem of a scheme of free tones. For those of LASER the clock pair or the stretched pair of the D2 line in pure light"""
    if scheme not in LASER:
        return F.problem(scheme, line, extinction_dB, phase_deg, error_mG)
    from . import clouds as CL
    if extinction_dB or error_mG:
        raise ValueError("the light of one laser is computed pure and in a steady field here")
    p = CL.problem(LASER[scheme])
    if scheme == MODULATORS:
        p.scheme = F.clock(2)
    return p


def given(scheme, line, condition, phase_deg=0.0, error_mG=0.0):
    """the problem of a part of a condition, with the collisions of its atoms (core.free.given)"""
    p = problem(scheme, line, condition.extinction_dB, phase_deg, error_mG)
    if condition.struck:
        p = copy.copy(p)
        p.struck = condition.struck
    return p


class Ramp:
    """the change of the light at the start: x, a step for each coordinate, powers {tone: ln of the factor}, shifts_kHz {tone: kHz} and the time tau_ms in which it decays. field_mG is an error of the
    field at the start, which decays in the same way while every tone keeps its frequency, as after the switching of a coil. It may also be a function of the time (ms), whose mean over each interval counts.
    edges_ms are the ends of the intervals, by default EDGES_MS"""

    def __init__(self, x=None, powers=None, shifts_kHz=None, tau_ms=1.0, field_mG=0.0, edges_ms=None):
        self.edges = EDGES_MS if edges_ms is None else np.asarray(edges_ms, float)
        self.x, self.powers, self.shifts_kHz, self.tau_ms, self.field_mG = x, dict(powers or {}), dict(shifts_kHz or {}), float(tau_ms), field_mG

    def parts(self, problem, x):
        """[(problem, coordinates)] of the intervals. The problems share their diagonalizations"""
        a, b, out = self.edges[:-1], self.edges[1:], []
        for t0, t1, e in zip(a, b, self.tau_ms * (np.exp(-a / self.tau_ms) - np.exp(-b / self.tau_ms)) / (b - a)):
            q = copy.copy(problem)
            if self.powers or self.shifts_kHz:
                q.powers = {**problem.powers, **{n: problem.powers.get(n, 1.0) * float(np.exp(v * e)) for n, v in self.powers.items()}}
                q.shifts_kHz = {**problem.shifts_kHz, **{n: problem.shifts_kHz.get(n, 0.0) + float(v * e) for n, v in self.shifts_kHz.items()}}
            if callable(self.field_mG):
                q.field_error_G = problem.field_error_G + 1e-3 * float(np.mean(self.field_mG(np.linspace(t0, t1, 33))))
            elif self.field_mG:
                q.field_error_G = problem.field_error_G + 1e-3 * self.field_mG * float(e)
            out.append((q, np.asarray(x, float) + (0.0 if self.x is None else e * np.asarray(self.x, float))))
        return out


def _angle(problem, x):
    """the mixing angle of the dark state: the ratio of the couplings of the probe and of the control"""
    p = getattr(problem, "powers", {})
    return float(np.arctan(10 ** x[1] * np.sqrt(p.get("probe", 1.0) / p.get("control", 1.0))))


def levels(problem, x, ramp, times_us=WINDOW_US, start="default", **options):
    """the weights of the orbits and the populations of their axial levels at the times (orbits x times x levels). After the last interval of the ramp the light stays at x"""
    parts, N, edges = ramp.parts(problem, x), LR.LEVELS, 1e3 * ramp.edges
    if max(times_us) > edges[-1]:
        parts, edges = parts + [(problem, np.asarray(x, float))], np.append(edges, max(times_us))
    estimates, angles = [LR.Estimate(q, y, start, **options) for q, y in parts], [_angle(q, y) for q, y in parts]
    out = np.zeros((len(estimates[0].weights), len(times_us), N))
    for o, n0 in enumerate(estimates[0].n0):
        q = (n0 / (1 + n0)) ** np.arange(N)
        v, wanted = np.concatenate([q / q.sum(), np.zeros(N)]), list(enumerate(times_us))
        for k, e in enumerate(estimates):
            if k:                                                  # the part of the old dark state that the new one does not hold
                lost = np.sin(angles[k] - angles[k - 1]) ** 2 * v[:N]
                v = v + np.concatenate([-lost, lost])
            A, a, b = e.generator(o), edges[k], edges[k + 1]
            while wanted and wanted[0][1] <= b + 1e-6:
                j, t = wanted.pop(0)
                y = sla.expm(A * (t - a)) @ v
                out[o, j] = y[:N] + y[N:]
            v = sla.expm(A * (b - a)) @ v
    return estimates[0].weights, out


def mean(problem, x, ramp, start="default", **options):
    """<n> of the cloud over the window of core.ensemble"""
    w, p = levels(problem, x, ramp, start=start, **options)
    return float(w @ (p @ np.arange(LR.LEVELS)).mean(axis=1))


class Changing:
    """a problem in changing light as core.ensemble takes it: every attribute is that of the problem, and sites() gives the light of each interval in its time"""

    def __init__(self, problem, ramp):
        self.__dict__.update(problem.__dict__)
        self.problem, self.ramp = problem, ramp

    def __getattr__(self, name):
        if name in ("problem", "ramp") or name.startswith("__"):
            raise AttributeError(name)
        return getattr(self.problem, name)

    def sites(self, x, nodes, levels, step_us):
        """the Sites of core.trajectories of the first interval, which take the generators of the next one at each edge (the hook turn of core.trajectories.follow). Each interval is built when it begins, since
        the generators of one take 0.4 GB"""
        parts = self.ramp.parts(self.problem, x)

        def build(k, kind):
            q, y = parts[k]
            return kind(q, q.settings(y), nodes, levels, step_us)
        kind = TR.SlavedSites
        try:
            build(-1, kind)
            first = build(0, kind)
        except TR.Unslaved:                                        # the excited amplitudes do not follow the ground ones at one end of the ramp, so that every interval keeps every eigenvector
            kind = TR.CoherentSites
            first = build(0, kind)
        now = [0]
        starts = {int(np.rint(1e3 * t / step_us)): k for k, t in enumerate(self.ramp.edges[:-1])}

        def turn(i):
            k = starts.get(i, now[0])
            if k == now[0]:
                return
            kept = {name: first.__dict__[name] for name in ("collisions", "lattice_photons", "field_noise", "landed", "turn") if name in first.__dict__}
            following = build(k, kind)
            if following.where != first.where or following.N != first.N:
                raise ValueError("the intervals give the atom different states")
            first.__dict__.clear()
            first.__dict__.update(following.__dict__)
            first.__dict__.update(kept)
            now[0] = k
        first.turn = turn
        return first


def cloud(job, partners=0.0):
    """the moving cloud of core.ensemble in changing light, or in constant light when ramp is None, for the job (scheme, line, condition, part, x, ramp, count, campaign, numerics), on one process. Each atom
    may share its site with a number of partners (core.collisions)"""
    from .collisions import Partners
    from .lattices import Serial
    scheme, line, condition, (phase, error, _), x, ramp, count, campaign, numerics = job
    p = problem(scheme, line, condition.extinction_dB, phase, error)
    if partners:
        p.partners = Partners(partners)
    probe = p.scheme.probe
    s = EN.evaluate(p if ramp is None else Changing(p, ramp), [x], count, campaign, Serial(), state=probe, start=condition.start, numerics=dict(numerics, batch=10 * count))[0]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "times_us", "n_t", "sem_t")}, home=s["ground"]["%d,%+d" % probe]["pop"])


# the searches ---------------------------------------------------------------------------------------------------------------------------------------
TAU = (-0.7, 0.5)                                                  # the bounds of log10 of tau (ms)


def estimate(job):
    """<n> for the job (scheme, line, condition, part, free, x, z), for a pool of processes: nan for a setting that the model refuses, and at most five quanta. z holds the settings, their steps at the start for
    the coordinates in free, and log10 of tau"""
    scheme, line, condition, (phase, error, _), free, z = job
    p = given(scheme, line, condition, phase, error)
    n, z = len(p.names), np.asarray(z, float)
    a = np.zeros(n)
    a[list(free)] = z[n:n + len(free)]
    try:
        return min(mean(p, z[:n], Ramp(a, tau_ms=10 ** z[-1]), condition.start, **F.COARSE), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


LAB = (("laser frequency (MHz)", -40.0, 40.0), ("ln of the power of the probe", -1.0, 4.0), ("frequency of the probe (kHz)", -300.0, 300.0), ("ln of the power of the dark-state pump", -2.0, 3.0), ("ln of the power of the F = 2 repumper", -4.0, 3.0),
       ("ln of the power of the control", -1.0, 1.0))
LAB_STEPS = (3.0, 0.2, 20.0, 0.3, 0.3, 0.05)                      # of a search


def lab_ramp(problem, y, tau_ms):
    """the Ramp of the parameters LAB at the start: the laser moves every tone, and the acousto-optic modulator of the probe its frequency and power"""
    shifts = {t: 1e3 * float(y[0]) for t in ["control", "probe"] + [q.name for q in problem.scheme.pumps]}
    shifts["probe"] += float(y[2])
    return Ramp(None, {"probe": float(y[1]), "dark-state pump": float(y[3]), "F = 2 repumper": float(y[4]), "control": float(y[5])}, shifts, tau_ms)


def estimate_lab(job):
    """<n> for the job (scheme, line, condition, part, z) with the settings, the parameters LAB at the start and log10 of tau in z"""
    scheme, line, condition, (phase, error, _), z = job
    p, z = problem(scheme, line, condition.extinction_dB, phase, error), np.asarray(z, float)
    n = len(p.names)
    try:
        return min(mean(p, z[:n], lab_ramp(p, z[n:-1], 10 ** z[-1]), condition.start, **F.COARSE), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def still(job):
    """<n> in constant light for the job (scheme, line, condition, x), with the same radii and pairs of levels as estimate()"""
    scheme, line, condition, x = job
    try:
        return min(float(LR.Estimate(given(scheme, line, condition), x, condition.start, **F.COARSE).mean()), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def search(scheme, line, x0, pool, condition, lower, upper, free, rise, a0=None, tau0_ms=1.0, **options):
    """core.search.evolution of the estimate over the settings x, their steps at the start for the coordinates in free and tau, from x0 and the steps a0 (none by default). rise is the largest step of each coordinate. Returns (x, a,
    tau_ms, <n>, record)"""
    from .search import evolution
    p, free = problem(scheme, line), list(free)
    half = np.asarray(rise, float)[free]
    low, high = np.concatenate([lower, -half, [TAU[0]]]), np.concatenate([upper, half, [TAU[1]]])
    parts, w = condition.parts(), np.array([q[2] for q in condition.parts()])

    def values(Z):
        v = pool.map(estimate, [(scheme, line, condition, q, free, z.tolist()) for z in Z for q in parts], chunksize=1)
        return np.log(np.reshape(v, (len(Z), len(parts))) @ w)
    first = np.zeros(len(free)) if a0 is None else np.clip(np.asarray(a0, float)[free], -half, half)
    z, value, record = evolution(values, np.concatenate([x0, first, [np.log10(tau0_ms)]]), low, high, **options)
    n = len(p.names)
    a = np.zeros(n)
    a[free] = z[n:n + len(free)]
    return z[:n], a, float(10 ** z[-1]), float(np.exp(value)), record
