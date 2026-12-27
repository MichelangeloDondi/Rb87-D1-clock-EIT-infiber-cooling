"""Light of free tones: any number of tones, each with its own frequency, power, polarization and end of the fiber, as acousto-optic modulators alone make it from one
laser (chapters 32 to 34). The light of the earlier chapters is a comb of one electro-optic modulator, whose tones share their distances, their power ratios and the
returned beam.

A Scheme names the ground sublevel of the probe, that of the control, the excited sublevel that they share, and the pump tones that bring the other sublevels back.
Further controls on other ground sublevels drive the same excited sublevel, and make a tripod and a quadrupod. The coordinates of a search are

    log10 Delta (MHz)      the control above its transition
    log10 ratio            the Rabi frequency of the probe over that of the control
    epsilon (kHz)          the light shift of the control, Omega_c^2 / 4 Delta, above the axial frequency on the axis of the core
    delta_eff (kHz)        the two-photon detuning of the probe between the light-shifted sublevels of the pair
    B (G)                  the field along the fiber
    detuning (MHz), log10 rabi0 (MHz)      for each pump: from its transition, and the reduced Rabi frequency
    shift (kHz)            for each further control: its light shift on the axis
    detuning d (kHz)       of the first further control from the control, in two-photon terms. That of a second one follows (core.d1.CoherentModel.rotation)
    log10 ratio2, delta2 (kHz)      for a second probe: the Rabi frequency of its transition over that of the control in the second pair, and its two-photon detuning there

A second probe has the other circular polarization and leaves the same ground sublevel as the probe. With the control that is there it makes a second Lambda system, through another
excited sublevel and with another ground sublevel."""
import copy
from dataclasses import dataclass, field, replace

import numpy as np

from . import d1, ensemble as EN, orbits as OB, structure, threelevel as T

TWO_PI = d1.TWO_PI
OMEGA_Z_KHZ = 1e3 * T.OMEGA_Z / TWO_PI
K = structure.SHIFT                     # the largest m of a level labeled F is F + K: K = 0 for 87Rb, K = 1 for 85Rb


@dataclass(frozen=True)
class Pump:
    name: str
    ground: tuple                       # its reference transition
    excited: tuple
    side: int                           # +1 for the end of the control, -1 for that of the probe
    far: bool = False                   # a tone far below its transition, which shifts the sublevels and hardly excites them

    @property
    def q(self):
        return self.excited[1] - self.ground[1]


@dataclass(frozen=True)
class Scheme:
    name: str
    probe: tuple                        # the ground sublevel of the probe, which the cooled atoms keep
    control: tuple                      # that of the control
    excited: tuple                      # the excited sublevel that they share
    pumps: tuple
    more: tuple = ()                    # further controls: (ground sublevel, end of the fiber)
    second: tuple = ()                  # second probes: (ground sublevel of the control in the second pair, excited sublevel that both share, end of the fiber)

    @property
    def q(self):
        """the polarizations of the probe, the control and the further controls"""
        return tuple(self.excited[1] - g[1] for g in (self.probe, self.control) + tuple(g for g, _ in self.more))


PUMP_LOW = Pump("dark-state pump", (1, -K), (1, -1 - K), 1)                                                   # sigma-, leaves |F, -F> of the lower ground level dark
PUMP_HIGH = Pump("F = 2 repumper", (2, -1 - K), (1, -K), -1)                                             # sigma+, on the upper ground level


SHIFTER = Pump("shifting tone", (2, 1 - K), (1, -K), 1, True)                                             # sigma- like the control and from its end, far below the transitions of the upper ground level


def shifted(scheme):
    """the scheme with a further tone that only shifts its two sublevels, by different amounts since the hyperfine splitting separates their detunings"""
    return replace(scheme, name=scheme.name + ", shifting tone", pumps=scheme.pumps + (SHIFTER,))


EMPTIER = Pump("weak line", (1, -1 - K), (0, -K), -1)                                                      # sigma+, on the lower ground level far from the sublevel of the probe


def emptied(scheme):
    """the stretched pair of the D2 line with the weak line that the second drive of an EOM gives it (chapter 17), as a fifth tone: it takes the atoms out of the sublevels of the lower ground level that no other tone drives,
    where impure light sends many of them"""
    return replace(scheme, name=scheme.name + ", weak line", pumps=scheme.pumps + (EMPTIER,))


SECOND = {"clock": ((2, -1 - K), (2, -2 - K), -1), "stretched": ((2, -1 + K), (2, K), -1)}                 # the second pair of each kind: sigma- light on both sublevels of the clock pair, sigma- probe and sigma+ control beside the stretched pair
LEGS = {"upper": ((2, -1 - K), 1), "lower": ((1, 1 - K), 1)}                                       # further controls of the clock pair: sigma+ from the upper ground level and sigma- from the lower one


def clock(level=2, legs=(), second=False):
    """the pair of the sublevel |F, -F> of the lower ground level that a sigma- pump leaves dark, |1,-1> and |2,+1> in 87Rb and |2,-2> and |3,0> in 85Rb, through the excited hyperfine
    level of the given label. legs names further controls of LEGS, from |2,-1> and |1,+1> in 87Rb, which make a tripod and a quadrupod. With second, a sigma- probe makes the
    stretched pair |1,-1>, |2,-1> of 87Rb a second Lambda system with the same control"""
    name = "clock pair through label %d" % level + "".join(", leg from the %s level" % q for q in legs) + (", second probe" if second else "")
    return Scheme(name, (1, -1 - K), (2, 1 - K), (level, -K), (PUMP_LOW, PUMP_HIGH), tuple(LEGS[q] for q in legs), (SECOND["clock"],) if second else ())


def stretched(second=False):
    """the pair |1,+1>, |2,+1> of 87Rb, or |2,+2>, |3,+2> of 85Rb, with a sigma+ probe and a sigma+ control. A sigma+ pump on the lower ground level leaves the sublevel of the probe dark, and
    a sigma- tone empties the stretched sublevel of the upper one. With second, a sigma- probe makes the clock pair |1,+1>, |2,-1> of 87Rb a second Lambda system with the same control"""
    return Scheme("stretched" + (", second probe" if second else ""), (1, 1 + K), (2, 1 + K), (2, 2 + K), (Pump("dark-state pump", (1, K), (1, 1 + K), 1), Pump("F = 2 repumper", (2, 2 + K), (1, 1 + K), -1)),
                  (), (SECOND["stretched"],) if second else ())


def control_f(control, S, g, e):
    """how far (MHz) the control stands above its transition from g to e"""
    return control.f_MHz - S.frequency(g, e, 0.0)


class FreeProblem(OB.OrbitProblem):
    """the problem of core.ensemble with the tones of a Scheme. With field_error_G every tone keeps the frequency and the power that it has at the field of the coordinates. powers scales the
    power of single tones by their names, and shifts_kHz their frequencies, after the settings are made. extinction_dB gives every tone the opposite circular component that many decibels
    below its own, at the phase phase_deg"""

    def __init__(self, scheme, line="D1", tensor=None, field_error_G=0.0, extinction_dB=None, phase_deg=0.0, powers=None, shifts_kHz=None):
        self.__dict__.update(EN.problem(line, tensor).__dict__)
        self.scheme, self.coherent, self.secular, self.sidebands, self._models = scheme, True, False, False, {}
        self.field_error_G, self.extinction_dB, self.phase_deg, self.powers, self.shifts_kHz = field_error_G, extinction_dB, phase_deg, dict(powers or {}), dict(shifts_kHz or {})
        self.start_state = scheme.probe
        # the second block only names the other excited hyperfine level, so that every tone of the pair is coherent through both
        self.blocks_spec = (dict(ground=(scheme.probe, scheme.control), excited=(scheme.excited,)), dict(ground=((1, K), (2, K)), excited=((2, 1 + K), (1, 1 + K))))
        self.home = (scheme.probe, scheme.control) + tuple(g for g, _ in scheme.more) + tuple(g for g, _, _ in scheme.second)
        rows = [("log10 Delta/2pi (MHz)", 1.0, 2.6, 0.06), ("log10 of the ratio of the Rabi frequencies", -2.0, 0.0, 0.08), ("epsilon/2pi (kHz)", -280.0, 1500.0, 25.0),
                ("delta_eff/2pi (kHz)", -300.0, 300.0, 12.0), ("B (G)", -50.0, 50.0, 1.0)]
        for p in scheme.pumps:
            rows += [("detuning of the %s/2pi (MHz)" % p.name, *((-4000.0, -150.0, 100.0) if p.far else (-200.0, 200.0, 5.0))), ("log10 rabi0 of the %s/2pi (MHz)" % p.name, -2.0, 2.6 if p.far else 1.3, 0.15)]
        for k, _ in enumerate(scheme.more):
            rows.append(("shift of further control %d/2pi (kHz)" % (k + 1), 0.0, 1500.0, 40.0))
        if scheme.more:                                                    # the frame of core.d1.CoherentModel.rotation holds a second further control at one frequency alone
            rows.append(("detuning d of further control 1/2pi (kHz)", -3000.0, 3000.0, 60.0))
        for _ in scheme.second:
            rows += [("log10 of the ratio of the second probe", -2.5, 0.0, 0.1), ("delta_eff of the second pair/2pi (kHz)", -300.0, 300.0, 12.0)]
        if scheme.more and scheme.second:
            raise ValueError("one frame holds a further control or a second probe at any frequency, and not both")
        self.names, self.lower, self.upper, self.steps = (list(c) for c in zip(*rows))
        self.tolerances = [0.1 * s for s in self.steps]

    def model_at(self, B_G, transverse_G=0.0):
        key = round(float(B_G), 12)
        if key not in self._models:
            if len(self._models) > 64:
                self._models.clear()
            S = d1.Structure(B_G, self.U_MHz, 0.0, self.line, self.tensor)
            self._models[key] = d1.CoherentModel(S, block=self.blocks_spec[0], extra_blocks=self.blocks_spec[1:])
            self._models[key].every_path = getattr(self, "every_path", False)
        return self._models[key]

    @property
    def _first_control(self):
        return 5 + 2 * len(self.scheme.pumps)

    def light(self, x, model, delta_kHz, second_kHz=0.0):
        """the tones at the coordinates x with the probe delta_kHz and a second probe second_kHz from two-photon resonance between the unshifted sublevels"""
        S, s, D = model.S, self.scheme, 10 ** x[0]
        (qp, qc, *qm), probe_level = s.q, s.probe[0]
        rabi = lambda shift_kHz, q, g: 2 * np.sqrt(max(1e-3 * D * shift_kHz, 0.0)) / abs(S.a(q, g, s.excited))
        control = rabi(OMEGA_Z_KHZ + x[2], qc, s.control)
        probe = 10 ** x[1] * control * abs(S.a(qc, s.control, s.excited)) / abs(S.a(qp, s.probe, s.excited))
        out = [d1.Tone("control", S.frequency(s.control, s.excited, D), qc, 1, control), d1.Tone("probe", S.frequency(s.probe, s.excited, D + 1e-3 * delta_kHz), qp, -1, probe)]
        for k, p in enumerate(s.pumps):
            out.append(d1.Tone(p.name, S.frequency(p.ground, p.excited, x[5 + 2 * k]), p.q, p.side, 10 ** x[6 + 2 * k]))
        slope = 0.0
        for k, ((g, side), q) in enumerate(zip(s.more, qm)):
            first = out[1] if g[0] == probe_level else out[0]
            if k == 0:                                                     # its detuning d from the control, in two-photon terms
                f = S.frequency(g, s.excited, D + 1e-3 * x[-1])
                slope = (f - first.f_MHz) / (q - first.q)
            else:
                f = first.f_MHz + slope * (q - first.q)
            out.append(d1.Tone("further control %d" % (k + 1), f, q, side, rabi(x[self._first_control + k], q, g), leg=g[0]))
        for g, e, side in s.second:
            q = e[1] - s.probe[1]
            f = S.frequency(s.probe, e, 0.0) + control_f(out[0], S, g, e) + 1e-3 * second_kHz
            out.append(d1.Tone("second probe", f, q, side, 10 ** x[-2] * control * abs(S.a(qc, g, e)) / abs(S.a(q, s.probe, e)), leg=s.probe[0]))
        return out

    def pair_shifts(self, model, tones):
        """the light shifts (rad/us) of the sublevels of the pair, and of the control sublevel of a second pair, by every coupling but those that the shared excited sublevels give to the pairs"""
        s, last = self.scheme, len(tones) - 1
        own = {s.probe: {(1, s.excited)} | {(last, e) for _, e, _ in s.second}, s.control: {(0, s.excited)}, **{g: {(0, e)} for g, e, _ in s.second}}
        shift = lambda g: sum(abs(Om) ** 2 * D / (model.S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2) for j, g2, e, Om, D in model.couplings(tones) if g2 == g and (j, e) not in own[g])
        return [shift(g) for g in (s.probe, s.control) + tuple(g for g, _, _ in s.second)]

    def settings(self, x):
        x = np.asarray(x, float)
        self.model = model = self.model_at(float(x[4]))
        wanted = [x[3]] + ([x[-1]] if self.scheme.second else [])
        delta = list(wanted)
        for _ in range(3):                                                 # the shifts depend weakly on the detuning of the probe itself
            a, *others = self.pair_shifts(model, self.light(x, model, *delta))
            delta = [w - (a - b) / TWO_PI * 1e3 for w, b in zip(wanted, others)]
        tones = self.light(x, model, *delta)
        out = []
        for t in tones:
            changes = dict(rabi0_MHz=t.rabi0_MHz * np.sqrt(self.powers.get(t.name, 1.0)), f_MHz=t.f_MHz + 1e-3 * self.shifts_kHz.get(t.name, 0.0))
            if self.extinction_dB is not None:
                changes["opposite"] = 10 ** (-self.extinction_dB / 20) * np.exp(1j * np.deg2rad(self.phase_deg))
            out.append(replace(t, **changes))
        return d1.FixedTones(10 ** x[0], 1.0, 10 ** x[1], x[3], 0.0, 0.5, float(x[4]) + self.field_error_G, tuple(out))


@dataclass(frozen=True)
class Condition:
    """the start of the cloud, the extinction ratio of every beam (None for pure light) and the scatter of the field along the fiber from run to run (mG rms). struck holds the collisions of an atom with the
    partners in its site in each us and the shares of the axial levels after one from n = 0 (core.level_rates.Estimate)"""
    start: str = "default"
    extinction_dB: float = None
    scatter_mG: float = 0.0
    struck: tuple = field(default=None, repr=False)

    def parts(self):
        """(phase of the impurity in degrees, error of the field in mG, weight) of the clouds whose mean is <n> under the condition. The opposite circular component of every tone has the phase 0
        or 180 degrees, and the field takes the five nodes of Gauss and Hermite for a normal distribution"""
        phases = (0.0,) if self.extinction_dB is None else (0.0, 180.0)
        return [(phase, k * self.scatter_mG, w / len(phases)) for phase in phases for k, w in (NODES if self.scatter_mG else ((0.0, 1.0),))]


NODES = ((-2.856970, 0.011257), (-1.355626, 0.222076), (0.0, 0.533333), (1.355626, 0.222076), (2.856970, 0.011257))          # in units of the scatter, exact for polynomials of degree 9
COARSE = dict(count=12, pairs=(1, 3, 8))                                                                                     # radii and pairs of levels of the estimate in impure light, which links more coherences
_PROBLEMS = {}


def problem(scheme, line, extinction_dB=None, phase_deg=0.0, error_mG=0.0):
    """the FreeProblem of one part of a condition, kept in each process"""
    key = (scheme, line, extinction_dB, phase_deg, round(error_mG, 9))
    if key not in _PROBLEMS:
        _PROBLEMS[key] = FreeProblem(scheme, line, field_error_G=1e-3 * error_mG, extinction_dB=extinction_dB, phase_deg=phase_deg)
    return _PROBLEMS[key]


def given(scheme, line, condition, phase_deg=0.0, error_mG=0.0):
    """the problem of a part of a condition, with the collisions of its atoms"""
    p = problem(scheme, line, condition.extinction_dB, phase_deg, error_mG)
    if condition.struck:
        p = copy.copy(p)
        p.struck = condition.struck
    return p


def estimate(job):
    """<n> of core.level_rates for the job (scheme, line, condition, part, x), for a pool of processes: nan for a setting that the model refuses, and at most five quanta"""
    from .level_rates import Estimate
    scheme, line, condition, (phase, error, _), x = job
    try:
        n = Estimate(given(scheme, line, condition, phase, error), x, condition.start, **(COARSE if condition.extinction_dB else {})).mean()
        return min(float(n), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def estimates(pool, scheme, line, condition, points):
    """<n> of the estimate under the condition at each of points, each part of it in a job of its own"""
    parts = condition.parts()
    v = pool.map(estimate, [(scheme, line, condition, q, list(map(float, x))) for x in points for q in parts], chunksize=1)
    return np.reshape(v, (len(points), len(parts))) @ np.array([w for _, _, w in parts])


def follow(pool, scheme, line, x, lower, upper, stored, ratios=(17.0, 14.0, 12.0, 10.0)):
    """the settings x for one extinction ratio followed through further ones, each descent of the estimate from the end of the one before: dict(x, n) at the last ratio. The ratios lie so close that a descent starts
    near its end, since two families of settings can lie apart. stored(dB, inputs, compute) keeps the result of each"""
    from .search import descent
    steps = np.array(FreeProblem(scheme, line).steps, float)
    for dB in ratios:
        c = Condition(extinction_dB=dB)

        def compute():
            y, value, _ = descent(lambda points: np.log(estimates(pool, scheme, line, c, [np.asarray(p, float).tolist() for p in points])), x, lower, upper, steps, rounds=12)
            return dict(x=y.tolist(), n=float(np.exp(value)))
        q = stored(dB, [list(map(float, x)), repr(c)], compute)
        x = q["x"]
        print("   %s, %s line, %g dB: %.5f" % (scheme.name, line, dB, q["n"]), np.round(x, 2).tolist(), flush=True)
    return q


def revalued(pool, scheme, line, rows):
    """the estimates of stored settings, for rows with the settings x and, where they have one, a condition (start, extinction_dB, scatter_mG)"""
    conditions = [Condition(r.get("start", "default"), r.get("extinction_dB"), r.get("scatter_mG", 0.0)) for r in rows]
    jobs = [(k, q[2], (scheme, line, c, q, list(map(float, r["x"])))) for k, (r, c) in enumerate(zip(rows, conditions)) for q in c.parts()]
    out = np.zeros(len(rows))
    for (k, w, _), n in zip(jobs, pool.map(estimate, [j for _, _, j in jobs], chunksize=1)):
        out[k] += w * n
    return out.tolist()


def search(scheme, line, x0, pool, condition=Condition(), lower=None, upper=None, report=None, **options):
    """core.search.evolution of the estimate under the condition from x0: (x, <n>, record)"""
    from .search import evolution
    p = FreeProblem(scheme, line)
    x, value, record = evolution(lambda X: np.log(estimates(pool, scheme, line, condition, X)), x0, lower or p.lower, upper or p.upper, report=report, **options)
    return x, float(np.exp(value)), record


def settle(pool, scheme, line, condition, points, rounds=25):
    """the settings that core.search.descent finds under the condition from the best of points. The first steps of core.search.evolution are wide, so that it can keep a good start which is no optimum"""
    from .search import descent
    p = FreeProblem(scheme, line)
    v = estimates(pool, scheme, line, condition, points)
    x, value, record = descent(lambda X: np.log(estimates(pool, scheme, line, condition, X)), np.array(points[int(np.nanargmin(v))], float), p.lower, p.upper, p.steps, rounds=rounds)
    return dict(x=[float(q) for q in x], n=float(np.exp(value)), evaluations=record["evaluations"])


GAIN = 0.07                                                        # the share by which a second search has to lower the estimate to replace a first one


def again(pool, scheme, line, rows, lower, upper, unit, starts=(), report=print):
    """a second search for every row of a pair, each with a condition (start, extinction_dB, scatter_mG) and its settings x. A first search starts from the settings of pure light, and light of 10 dB can hold
    it far above the lowest point. The second one, core.search.descent, starts from the settings of any row, or from one of starts, that give the lowest estimate under the condition of the row. New settings
    replace those of a row that they lower by GAIN, and x_first keeps the first ones. Further turns follow for the rows that the settings of another row would then lower by GAIN. unit(name, inputs, compute)
    keeps the parts. Returns the rows with new settings"""
    from concurrent.futures import ThreadPoolExecutor
    from .search import descent
    steps, moved = FreeProblem(scheme, line).steps, []

    def searched(own, turn, X):
        """(settings, estimate) that replace those of the row own, or None where it keeps them"""
        r = rows[own]
        c = Condition(r["start"], r["extinction_dB"], r["scatter_mG"])
        key = "%s_%s_%g_%d" % (r["start"], r["extinction_dB"], r["scatter_mG"], turn)
        v = unit("among_" + key, [X, repr(c)], lambda: estimates(pool, scheme, line, c, X).tolist())
        k = int(np.nanargmin(v))
        if turn and v[k] > (1 - GAIN) * v[own]:
            return None

        def compute():
            x, value, record = descent(lambda points: np.log(estimates(pool, scheme, line, c, points)), X[k], lower, upper, steps)
            return dict(x=x.tolist(), n=float(np.exp(value)), evaluations=record["evaluations"])
        q = unit("descent_" + key, [X[k], repr(c), list(lower), list(upper)], compute)
        better = q["n"] < (1 - GAIN) * v[own]
        report("%s, %s dB, %g mG: %.5f, %.5f with the settings of row %d, %.5f after the descent%s" % (r["start"], r["extinction_dB"], r["scatter_mG"], v[own], v[k], k, q["n"], "" if better else ", which stays out"), flush=True)
        return (q["x"], q["n"]) if better else None
    for turn in range(4):
        X = [list(r["x"]) for r in rows] + [list(x) for x in starts]
        with ThreadPoolExecutor(6) as threads:                             # the rows of a turn side by side, whose evaluations share the pool
            got = list(threads.map(lambda own: searched(own, turn, X), range(len(rows))))
        for own, q in enumerate(got):
            if q is not None:
                rows[own].update(x_first=rows[own].get("x_first", X[own]), x=q[0], n=q[1])
                moved.append(own)
        if not any(q is not None for q in got):
            break
    return sorted(set(moved))


def cloud(job):
    """the moving cloud of core.ensemble for the job (scheme, line, condition, part, x, count, campaign, numerics), on one process: the summary of EN.evaluate with the share of the atoms in the
    sublevel of the probe (home)"""
    from .lattices import Serial
    scheme, line, condition, (phase, error, _), x, count, campaign, numerics = job
    p = problem(scheme, line, condition.extinction_dB, phase, error)
    s = EN.evaluate(p, [x], count, campaign, Serial(), state=scheme.probe, start=condition.start, numerics=dict(numerics, batch=count * 10))[0]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "times_us", "n_t", "sem_t")}, home=s["ground"]["%d,%+d" % scheme.probe]["pop"])


def joined(parts, clouds):
    """<n> of each sample of a condition: the weighted sum over its parts of the clouds with one number. These clouds hold the same atoms and random numbers in every part, so that together they are one sample"""
    return np.array([q[2] for q in parts]) @ np.array([[c["n_window"] for c in part] for part in clouds])


def spread(samples):
    """the standard deviation of <n> of one sample over its mean, from lists of samples (joined), one list for each condition"""
    n = [np.asarray(v, float) for v in samples if len(v) > 1]
    return float(np.sqrt(sum(np.sum((v / v.mean() - 1) ** 2) for v in n) / sum(len(v) - 1 for v in n)))


def alike(conditions):
    """the spread of one sample of conditions with the same number of parts, from pairs (parts, clouds): that of the samples (joined), and at least that of parts whose clouds are independent, since a few samples can agree by chance"""
    n = [np.array([np.mean([c["n_window"] for c in part]) for part in clouds]) * [q[2] for q in parts] for parts, clouds in conditions]
    single = spread([[c["n_window"] for c in part] for _, clouds in conditions for part in clouds])
    return max(spread([joined(*q) for q in conditions]), single * float(np.mean([np.sqrt(np.sum(v ** 2)) / v.sum() for v in n])))


def mean_cloud(parts, clouds, relative=None):
    """the weighted mean over the parts of a condition, each a cloud or a list of clouds with atoms of their own, with the error of <n>. A few hot atoms carry much of a low <n>, so that the strata of one
    cloud understate its error. With several clouds the error follows from the spread of the samples (joined) relative to <n>. relative gives this spread from more conditions with the same number of parts (alike), since
    two samples alone say little. The clouds of many parts average one another in part, so that the samples of an impure or scattered condition spread less than those of a steady one.
    With one cloud for each part the errors of the parts add up, an upper limit for clouds that share their atoms"""
    clouds = [c if isinstance(c, list) else [c] for c in clouds]
    w, mean = np.array([q[2] for q in parts]), lambda k: np.array([np.mean([c[k] for c in part], axis=0) for part in clouds])
    out = {k: float(w @ mean(k)) for k in ("n_window", "n_10ms", "lost_10ms", "P0", "photons", "home")}
    if min(len(part) for part in clouds) > 1:
        n = joined(parts, clouds)
        out["spread"] = relative = alike([(parts, clouds)]) if relative is None else relative
        error = relative * n.mean() / np.sqrt(len(n))
    else:
        error = w @ [part[0]["sem_window"] for part in clouds]
    return dict(out, sem_window=float(error), clouds=sum(len(part) for part in clouds), times_us=clouds[0][0]["times_us"], n_t=(w @ mean("n_t")).tolist())
