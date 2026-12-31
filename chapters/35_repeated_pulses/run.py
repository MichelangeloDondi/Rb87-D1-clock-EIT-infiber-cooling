"""The computations of chapter 35. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py train        results/train.json       the share of the atoms of each axial level that the pulses take to F = 2, against the number of cycles and the distance from the axis
    python run.py phase        results/phase.json       the same for n = 1 and 2 when the synthesizer of the Raman beams keeps its phase while they are off, and with a phase that starts again with every pulse
    python run.py apparatus    results/apparatus.json   clouds of the two designs of the D2 line in apparatus whose properties are drawn at random, with their true <n> and the counts of both measurements
    python run.py echo         results/echo.json        both measurements when a surface sends a part of the Raman light back along the fiber at its own frequency
    python run.py trials       results/trials.json      simulated measurements with counting noise, and the <n> that the analysis states with its uncertainty
    python run.py headline     results/headline.json    the uncertainty of a measurement of 1e5 atoms, for the first page

In the stage apparatus the lattice and the start are parameters of config.py, so that each draw has a process of its own, which sets them before core loads. Every part is stored in units/ and read
back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
import json
import os
import pickle
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.dirname(ROOT))
import config                                                      # noqa: E402

DRAW = json.loads(os.environ.get("APPARATUS_DRAW", "null"))        # the apparatus of this process (stage apparatus)
if DRAW:
    config.TRAP_POWER_W, config.MODE_RADIUS_UM = DRAW["power_W"], DRAW["radius_um"]
    config.STARTS = dict(config.STARTS, default=(DRAW["T_uK"], 0.15 * DRAW["T_uK"]))
import numpy as np                                                 # noqa: E402
from scipy.stats import norm, qmc                                  # noqa: E402
from core import clouds as CL, constants as C, ensemble as EN, interference as IF, keep, optimize as O, pumping as PU, raman as RA, raman_cooling as RC, shelving as SH, stretched as ST, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
CAMPAIGN = "chapter 35"
CLOUDS = ("D2 tone", "D2 stretched")
CYCLES = (1, 2, 4, 6, 8, 12, 16, 20)
READ = 16                                                          # the cycles of a measurement
LEVELS = (0, 1, 2, 3)
COUNT = 880
TRAIN = SH.Train()
CARRIER = replace(TRAIN, deltas_kHz=(0.0, 0.0, 0.0))               # the same train on the carrier, which counts all the atoms
HOT, REPEATS = 250, 6                                              # the atoms of a cloud that hold most of its excited population, and the runs of the train on each of them


# the pulses on atoms of one axial level ----------------------------------------------------------------------------------------------------------
BINS_UM = np.linspace(0.0, 20.0, 11)
ERRORS = {"weaker": dict(power=0.8), "stronger": dict(power=1.2), "below": dict(shift_kHz=-14.0), "above": dict(shift_kHz=14.0)}          # of the Raman beams


def _train(job):
    """the atoms of one axial level under the train on the red sidebands ("red"), under the same train without the mixing of the excited sublevels by the lattice ("unmixed"), under that on the carrier and
    under one of ERRORS"""
    kind, level, seed = job
    cld = EN.cloud(2 * COUNT, CAMPAIGN, 16)
    kept, RC.TENSOR = RC.TENSOR, dict(RC.TENSOR, D2="diagonal" if kind == "unmixed" else "full")
    try:
        (away,), (photons,) = SH.response(cld, CYCLES, CARRIER if kind == "carrier" else TRAIN, (level,), seed=seed, photons=True, **ERRORS.get(kind, {}))
    finally:
        RC.TENSOR = kept
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    r = np.hypot(*np.asarray(cld.pos).T)                          # the outer turning point of the orbit lies here or beyond
    ring = np.digitize(r, BINS_UM) - 1
    kept = np.isfinite(away)
    mean = lambda use: (np.where(kept, away, 0.0)[:, use] @ per[use] / (kept[:, use] @ per[use])).tolist()          # of the atoms still trapped
    return dict(level=level, cycles=mean(ring >= 0), rings=[mean(ring == k) if (ring == k).any() else None for k in range(len(BINS_UM) - 1)], atoms=len(cld), photons=float(per @ photons / per.sum()), lost=float(1 - kept[-1] @ per / per.sum()),
                noise=(np.sqrt(np.maximum(np.nan_to_num(away * (1 - away)) @ per ** 2, 1e-12)) / per.sum()).tolist())


def train():
    """the pulses on every axial level, and the transfer of the single pulse of chapter 15 at the peak of the red sideband of each radius, for the comparison"""
    jobs = [("red", n, 0) for n in LEVELS] + [("carrier", n, 0) for n in LEVELS[:2]] + [("unmixed", n, 0) for n in LEVELS[1:]] + [(kind, 1, 0) for kind in ERRORS]
    with Pool(min(WORKERS, len(jobs))) as pool:
        got = pool.map(_train, jobs, chunksize=1)
    rows, carrier, unmixed = ([r for j, r in zip(jobs, got) if j[0] == kind] for kind in ("red", "carrier", "unmixed"))
    design = O.load(os.path.join(ROOT, "15_raman_thermometry", "results"), "design.json")["budget"]
    radii, levels, p, eta = RA.sites()
    pts, single = RA.sample_points(), []
    for i in range(0, len(radii), max(1, len(radii) // 14)):
        up = [RA.finite_pulse(levels[i], eta[i], p[i], np.eye(RA.PULSE_LEVELS)[n][:len(levels[i])], design["pulse_area"], -pts) for n in LEVELS if n < len(levels[i])]
        single.append(dict(r_um=float(radii[i]), red=[float(np.sum(u)) for u in up]))
    out = dict(train=dict(deltas_kHz=TRAIN.deltas_kHz, rabi_kHz=TRAIN.rabi_kHz, duration_us=TRAIN.duration_us, shelve_us=TRAIN.shelve_us, cycle_us=TRAIN.cycle_us), cycles=CYCLES, levels=rows, carrier=carrier, unmixed=unmixed, errors=dict(zip(ERRORS, got[-len(ERRORS):])), bins_um=BINS_UM.tolist(),
               scattered=[TRAIN.scattered(c) for c in CYCLES], single=single)
    O.save(RESULTS, "train.json", out)
    for (kind, _, _), q in zip(jobs, got):
        print(kind, "n = %d:" % q["level"], np.round(q["cycles"], 4).tolist(), "+-", np.round(q["noise"], 4).tolist()[-1], flush=True)


def phase():
    """the atoms near the axis keep a part of their coherence from one pulse to the next, since the light between the two is short. The phase of the beams then matters"""
    cld = EN.cloud(220, "phase", 16)
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    with Pool(min(WORKERS, 2)) as pool:
        jobs = [pool.apply_async(SH.response, (cld, (READ,), TRAIN, (1, 2)), dict(seed=1, phase_kept=kept)) for kept in (False, True)]
        got = [[float(np.nansum(per * u[0]) / per[np.isfinite(u[0])].sum()) for u in j.get()] for j in jobs]
    print("starts again:", np.round(got[0], 4).tolist(), "kept:", np.round(got[1], 4).tolist(), flush=True)
    O.save(RESULTS, "phase.json", dict(levels=(1, 2), again=got[0], kept=got[1], atoms=len(cld)))


# the apparatus -----------------------------------------------------------------------------------------------------------------------------------
DRAWS = 32
SPREAD = dict(R=(0.2, 0.5), dB=(18.0, 35.0), power=0.08, radius_um=(18.2, 19.8), T_uK=(120.0, 280.0), field_mG={"D2 tone": 50.0, "D2 stretched": 5.0}, light=0.1, raman=0.1, line_kHz=7.0)
CLEAN_US, OFF = 200.0, ("probe", "F = 1 repumper")                 # the clean-up of chapter 30, with the first drive of the EOM off
RECOIL_KHZ = 0.7 * trap.recoil_kHz(C.D2["wavelength_nm"])


def draws(name):
    """the properties of each apparatus from a scrambled Sobol sequence: the returned fraction, the extinction ratio, the angles of the ellipses, the power of the lattice (W), the radius of the mode, the
    radial temperature of the start (the axial one is 0.15 of it), the field, the power of the cooling light and that of the Raman beams over the ones asked for, and the error of the Raman transition,
    which a field that changes between the calibration and the run leaves"""
    s = SPREAD
    u = qmc.Sobol(11, seed=35 + CLOUDS.index(name)).random(DRAWS)
    z = norm.ppf(np.clip(u, 1e-6, 1 - 1e-6))
    span = lambda v, q: float(v[0] + (v[1] - v[0]) * q)
    return [dict(R=span(s["R"], q[0]), dB=span(s["dB"], q[1]), angles=[float(180 * q[2]), float(180 * q[3])], power_W=float(0.5 * (1 + s["power"] * g[4])), radius_um=span(s["radius_um"], q[5]),
                 T_uK=span(s["T_uK"], q[6]), field_mG=float(s["field_mG"][name] * g[7]), light=float(1 + s["light"] * g[8]), raman=float(1 + s["raman"] * g[9]), line_kHz=float(s["line_kHz"] * g[10])) for q, g in zip(u, z)]


def problem(name, q):
    if name == "D2 tone":
        return PU.PumpProblem("D2", "eom", extinction_dB=q["dB"], angles_deg=tuple(q["angles"]), field_error_G=1e-3 * q["field_mG"])
    return ST.StretchedProblem("along", "D2", None, field_error_G=1e-3 * q["field_mG"], extinction_dB=q["dB"], phase_deg=2 * q["angles"][0], pump=CL.WEAK_LINE)


def measured(name, q):
    """one apparatus: the cloud at the end of the cooling with the settings of the design, set again to its lines, and what both measurements count of it, per atom and without counting noise"""
    from dataclasses import replace
    p, x = problem(name, q), CL.design(name)
    x[5] = np.log10(q["R"])
    s = p.settings(x)
    model = p.tilted(s.B_G, s.tilt) if CL.kind(name) == "stretched" else p.model_at(s.B_G)
    if name == "D2 tone":                                          # the power of every beam is wrong by the same factor
        fixed = tuple(replace(t, rabi0_MHz=np.sqrt(q["light"]) * t.rabi0_MHz) for t in s.tones(model)[0])
        s = replace(s, fixed=fixed) if hasattr(s, "fixed") else s
        p.settings = lambda _, s=s: s
    p.case = json.dumps(q)                                         # enters the identity of the problem, by which core.trajectories keeps the sites
    class Serial:
        map = staticmethod(lambda f, jobs, chunksize=1: [f(j) for j in jobs])
    num = dict(CL.numerics(name), batch=10 * COUNT)
    out, res = EN.evaluate(p, [x], COUNT, CAMPAIGN, Serial(), state=CL.home(name), numerics=num, keep=True)[0]
    cld = EN.cloud(COUNT, CAMPAIGN, num["levels"])
    names = ["%d,%+d" % g if g is not None else None for g in res["names"]]
    J, per = np.zeros((len(cld), len(SH.STATES), res["joint"].shape[2])), cld.weights[cld.atom] / cld.counts[cld.atom]
    for k, g in enumerate(names[:res["joint"].shape[1]]):
        if g is not None:
            J[:, SH.STATES[g]] += res["joint"][:, k]
    alive = J.sum(axis=(1, 2)) > 0.5
    J, per = J[alive], per[alive] / per[alive].sum()
    ladder, home = np.arange(J.shape[2]), SH.STATES["%d,%+d" % CL.home(name)]
    # the clean-up, which brings the other sublevels to the home sublevel
    tones = [t for t in s.tones(model)[0] if not (t.name in OFF or (t.name.startswith(("forward", "backward")) and "(+0" not in t.name))]
    R = IF.rates(model.S, tones)
    moved, gain = SH.cleaned(R, R.sum(axis=0), float(2 * RECOIL_KHZ / trap.axial_frequency_kHz()), CLEAN_US)
    after = np.zeros((len(J), J.shape[2]))
    for g in range(len(SH.STATES)):
        up = min(gain[g], 1.0)
        shifted = (1 - up) * J[:, g]
        shifted[:, 1:] += up * J[:, g, :-1]
        after += moved[home, g] * shifted
    in_2 = float(sum(per @ J[:, g].sum(axis=1) * moved[k, g] for g in range(len(SH.STATES)) for name_, k in SH.STATES.items() if name_.startswith("2")))
    # the train on the atoms of this cloud: all of them from n = 0, and those that hold most of the excited population from n = 1, 2 and 3, each several times
    levels = np.stack([after[:, 0], after[:, 1], after[:, 2], after[:, 3:].sum(axis=1)])
    hot = per * levels[1:].sum(axis=0)
    most = np.argsort(-hot)[:HOT]

    places = lambda rows, runs: [SH.advanced(cld.pos[alive][rows], cld.vel[alive][rows], 41.0 * k) for k in range(runs)]          # each run begins elsewhere on the orbits
    pulses = lambda rows, runs, n, train=TRAIN: SH.response(SH.Placed(places(rows, runs)), CYCLES, train, n, shift_kHz=q["line_kHz"], power=q["raman"], seed=1, m=CL.home(name)[1])
    mean = lambda up, w: np.where(np.isfinite(up), up, 0.0) @ w / (np.isfinite(up) @ w)          # an atom lost during the train is in no count
    cold = mean(pulses(np.arange(len(per)), 1, (0,))[0], per * levels[0])
    warm = pulses(most, REPEATS, LEVELS[1:])
    share_n = [np.tile(per[most] * levels[n][most], REPEATS) for n in LEVELS[1:]]
    warm = sum(mean(u, w) * w.sum() for u, w in zip(warm, share_n)) / sum(w.sum() for w in share_n)
    train_ = cold * float(per @ levels[0]) + warm * float(hot.sum())
    carrier = mean(pulses(np.arange(len(per)), 1, (0,), CARRIER)[0], per * levels.sum(axis=0)) * float(per @ levels.sum(axis=0))
    rings = np.clip(np.digitize(res["R"][alive], EN.RADII_UM) - 1, 0, len(EN.RADII_UM) - 1)
    joint = {"home": [(per[rings == a] @ after[rings == a]).tolist() if (rings == a).any() else [0.0] * J.shape[2] for a in range(len(EN.RADII_UM))]}
    A = O.load(os.path.join(ROOT, "15_raman_thermometry", "results"), "design.json")["budget"]["pulse_area"]
    pts = RA.sample_points()
    share = float(after.sum(axis=1) @ per)
    spectrum = share * RA.finite_points(*RA.joint_cloud(joint, "home"), A * q["raman"], np.concatenate([-pts, pts]) - q["line_kHz"], steps=200)
    every = J.sum(axis=1)
    return dict(n=float(per @ (every @ ladder)), P1=float(per @ every[:, 1:].sum(axis=1)), n_home=float(per @ (after @ ladder) / share), P1_home=float(per @ after[:, 1:].sum(axis=1) / share), held=float(hot[most].sum() / hot.sum()), share=share, in_2=in_2,
                n_window=out["n_window"], sem_window=out["sem_window"], lost=out["lost_10ms"], train=train_.tolist(), carrier=carrier.tolist(), red=spectrum[:len(pts)].tolist(), blue=spectrum[len(pts):].tolist())


def _one(job):
    name, k, q = job

    def compute():
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "one"], stdout=subprocess.PIPE, text=True, cwd=HERE, env=dict(os.environ, APPARATUS_DRAW=json.dumps(dict(q, cloud=name))))
        if r.returncode:
            raise RuntimeError("draw %d of %s failed" % (k, name))
        return json.loads(r.stdout.strip().splitlines()[-1])
    v = keep.unit(UNITS, "draw_%s_%d" % (name.replace(" ", "_"), k), [q, COUNT, repr(TRAIN), CYCLES, HOT, REPEATS, "with the carrier"], compute)
    print(name, k, "<n> %.4f, P(n >= 1) %.4f, in the home sublevel %.3f, the train counts %.4f, the spectrum reads %.4f" % (
        v["n"], v["P1"], v["share"], v["train"][CYCLES.index(READ)], sum(v["red"]) / (sum(v["blue"]) - sum(v["red"]))), flush=True)
    return dict(q, **v)


def apparatus(names=CLOUDS):
    os.makedirs(UNITS, exist_ok=True)
    names = [n.replace("_", " ") for n in names]
    jobs = [(n, k, q) for n in names for k, q in enumerate(draws(n))]
    with ThreadPoolExecutor(WORKERS) as pool:
        done = list(pool.map(_one, jobs))
    before = O.load(RESULTS, "apparatus.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "apparatus.json")) else {}
    O.save(RESULTS, "apparatus.json", dict(count=COUNT, cycles=CYCLES, spread=SPREAD, clouds={**before, **{n: [v for j, v in zip(jobs, done) if j[0] == n] for n in names}}))


# Raman light that runs back ---------------------------------------------------------------------------------------------------------------------
SHARES, PHASES, PLACES_um, SINGLE = (0.001, 0.01, 0.05), 24, (0.0, 7.0, 11.0), (73.0, 50.0)          # the reflected share of the power of both beams, the draws of the phases of the two beams, the
# distances from the axis, and the peak Rabi frequency (kHz) and the length (us) of the single pulse of chapter 15


def amplitudes(share, phases):
    """what core.raman_cooling.Core calls echo, for the phases of the light of each beam that runs back: each beam and the reflected part of the other one travel in one direction, and both reflected parts
    against the two beams"""
    a, b = np.exp(1j * phases)
    return complex(np.sqrt(share) * (a + b)), complex(share * a * b)


def _pulsed(job):
    """the transfer by the single pulse at rest: from n = 1 on the red sideband, from n = 0 on the blue one and by a weak pulse on the carrier, and <n>_R of a thermal atom with <n> = 0.012"""
    r, share, phases = job
    p, out = float(trap.profile(r)), []
    w = trap.axial_frequency_kHz() * np.sqrt(p)
    pulses = [RC.Pulse(d, rabi, SINGLE[1]) for d, rabi in ((w, SINGLE[0]), (-w, SINGLE[0]), (0.0, 0.05 * SINGLE[0]))]

    class At(RC.Core):
        """one site in the place of those of the whole core"""
        def __init__(self):
            self.N, self.echo = 10, amplitudes(share, phases) if share else (0.0, 0.0)
            self.sites = [dict(p=p, **RC._motion(round(p, 12), 10))]
    site = At()
    for q in pulses:
        U = np.eye(20, dtype=complex)
        for step in site.propagators(q):
            U = U @ step[0]
        out.append(np.sum(np.abs(U[:10, 10:]) ** 2, axis=1))
    red, blue, weak = out
    th = (0.012 / 1.012) ** np.arange(10)
    ratio = (th @ red) / (th @ blue)
    return dict(red=float(red[1]), blue=float(blue[0]), carrier=float(weak[0]), reading=float(ratio / (1 - ratio)))


def _echoed(job):
    """the share of the atoms of an axial level that the train counts"""
    level, share, phases = job
    cld = EN.cloud(COUNT // 4, CAMPAIGN, 16)
    away = SH.response(cld, (READ,), TRAIN, (level,), echo=amplitudes(share, phases) if share else (0.0, 0.0))[0, 0]
    per, kept = cld.weights[cld.atom] / cld.counts[cld.atom], np.isfinite(away)
    return float(away[kept] @ per[kept] / per[kept].sum())


def echo():
    rng = np.random.default_rng((35, 7))
    turns = rng.uniform(0, 2 * np.pi, (PHASES, 2))
    single = [(r, 0.0, None) for r in PLACES_um] + [(r, s, f) for r in PLACES_um for s in SHARES for f in turns]
    train = [(n, 0.0, None) for n in (0, 1)] + [(n, s, f) for n in (0, 1) for s in SHARES for f in turns[:6]]
    with Pool(WORKERS) as pool:
        a, b = pool.map_async(_pulsed, single, chunksize=4), pool.map_async(_echoed, train, chunksize=1)
        a, b = a.get(), b.get()
    rows, k = [], len(PLACES_um)
    for i, r in enumerate(PLACES_um):
        for j, s in enumerate(SHARES):
            part = a[k + (i * len(SHARES) + j) * PHASES:k + (i * len(SHARES) + j + 1) * PHASES]
            rows.append(dict(r_um=r, share=s, alone=a[i], low={n: min(q[n] for q in part) for n in part[0]}, high={n: max(q[n] for q in part) for n in part[0]}))
            print(rows[-1], flush=True)
    counts = {str(n): dict(alone=b[n], shares={"%g" % s: b[2 + (n * len(SHARES) + j) * 6:2 + (n * len(SHARES) + j + 1) * 6] for j, s in enumerate(SHARES)}) for n in (0, 1)}
    print({n: (round(q["alone"], 5), {s: (round(min(v), 5), round(max(v), 5)) for s, v in q["shares"].items()}) for n, q in counts.items()}, flush=True)
    O.save(RESULTS, "echo.json", dict(single=rows, train=counts, phases=PHASES))


# simulated measurements --------------------------------------------------------------------------------------------------------------------------
ATOMS, TRIALS = (3e3, 1e4, 3e4, 1e5, 3e5, 1e6), 400                # atoms of a whole measurement, all its runs together
PARTS = {"red": 0.6, "far": 0.35, "carrier": 0.05}                 # of the atoms, the runs with the train on the red sidebands, far from every line and on the carrier


def spectrum(q, N, rng, beams):
    """<n>_R of the sideband ratio from TRIALS spectra of N atoms in all: nine points on each sideband and two far from every line"""
    red, blue, b, size = np.array(q["red"]), np.array(q["blue"]), beams + q["in_2"], int(N / 20)
    f = lambda p: rng.binomial(size, np.clip(p + b, 0, 1), size=(TRIALS, len(p))) / size
    back = f(np.zeros(2)).mean(axis=1) * len(red)
    r, u = f(red).sum(axis=1) - back, f(blue).sum(axis=1) - back
    return r / (u - r)


def counted(q, N, rng):
    """the share of the atoms above the axial ground level from TRIALS measurements with the train, N atoms in all: the count with the train on the red sidebands less that far from every line, over the count
    with the train on the carrier less the same"""
    k = CYCLES.index(READ)
    far = q["in_2"] + TRAIN.scattered(READ)
    p = {"red": q["train"][k] + far, "far": far, "carrier": q["carrier"][k] + far}
    c = {n: rng.binomial(int(N * w), min(p[n], 1.0), size=TRIALS) / int(N * w) for n, w in PARTS.items()}
    return (c["red"] - c["far"]) / (c["carrier"] - c["far"])


def spread_of(v):
    """the median of v and half of the interval that holds 68 percent of it"""
    lo, mid, hi = np.quantile(v, (0.16, 0.5, 0.84))
    return float(mid), float(0.5 * (hi - lo))


def trials():
    """for every apparatus the two measurements, each corrected by the median ratio of the true value to the reading over the other apparatus. The uncertainty joins the counting noise and the spread of that ratio"""
    data, out = O.load(RESULTS, "apparatus.json")["clouds"], {}
    beams = O.load(os.path.join(ROOT, "15_raman_thermometry", "results"), "design.json")["budget"]["background"]
    rng = np.random.default_rng(35)
    for name, rows in data.items():
        exact = {"spectrum": [sum(q["red"]) / (sum(q["blue"]) - sum(q["red"])) for q in rows], "train": [q["train"][CYCLES.index(READ)] / q["carrier"][CYCLES.index(READ)] for q in rows]}
        truth = {"n": [q["n"] for q in rows], "P1": [q["P1"] for q in rows]}
        cases = (("spectrum", "n"), ("train", "n"), ("train", "P1"))
        res = {}
        for way, what in cases:
            ratio = np.array(truth[what]) / np.array(exact[way])
            table = dict(ratio=ratio.tolist(), median=spread_of(ratio)[0], spread=spread_of(ratio)[1], atoms=[])
            for N in ATOMS:
                inside, size, mean = [], [], []
                for k, q in enumerate(rows):
                    v = spectrum(q, N, rng, beams) if way == "spectrum" else counted(q, N, rng)
                    f, s = spread_of(np.delete(ratio, k))
                    noise = np.std(v)
                    error = np.sqrt((f * noise) ** 2 + (s * np.maximum(v, 0)) ** 2)
                    inside.append(np.mean(np.abs(f * v - truth[what][k]) < error))
                    size.append(np.median(error) / truth[what][k])
                    mean.append(np.mean(f * v))
                table["atoms"].append(dict(N=N, inside=float(np.mean(inside)), error=float(np.median(size)), stated=mean))
            res["%s, %s" % (way, what)] = table
            print(name, way, what, "true over reading %.3f +- %.3f;" % (table["median"], table["spread"]), "; ".join("%g atoms: %.0f %% inside, error %.0f %%" % (r["N"], 100 * r["inside"], 100 * r["error"]) for r in table["atoms"]), flush=True)
        out[name] = dict(truth=truth, exact=exact, cases=res)
    O.save(RESULTS, "trials.json", dict(atoms=ATOMS, trials=TRIALS, read=READ, clouds=out))


def headline():
    """the uncertainty of <n> that a measurement of 1e5 atoms with the train states for the clock pair"""
    c = O.load(RESULTS, "trials.json")["clouds"]["D2 tone"]["cases"]["train, n"]
    O.save(RESULTS, "headline.json", dict(n_10ms=next(r["error"] for r in c["atoms"] if r["N"] == 1e5), label="error %s ⟨n⟩", start="default", what="the relative uncertainty of <n> from 1e5 atoms with the train, clock pair of the D2 line"))


STAGES = dict(train=train, phase=phase, apparatus=apparatus, echo=echo, trials=trials, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] == ["one"]:
        print(json.dumps(measured(DRAW["cloud"], DRAW)))
        sys.exit()
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
