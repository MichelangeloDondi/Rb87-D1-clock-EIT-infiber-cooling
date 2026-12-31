"""The computations of chapter 29. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py rates         results/rates.json      the rates at which the light takes a ground sublevel to each other one, in the clock pair and in the stretched pair of the D2 line, the
                                                        latter also in a field along the fiber
    python run.py paths         results/paths.json      atoms at rest with the clock pair of the D2 line, with and without the paths of the probe through F' = 0 and 1, and with the stretched pair
    python run.py offsets       results/offsets.json    the moving clouds with the same error of the field in every run and during the whole cooling
    python run.py mains         results/mains.json      the stretched pairs in a field with an oscillation at 50 Hz, with a random phase and with the cooling synchronized to either half period
    python run.py frequency     results/frequency.json  the stretched pairs in a field that oscillates with one amplitude at other frequencies
    python run.py white         results/white.json      the clouds in a field with a noise of a flat spectral density
    python run.py lattice       results/lattice.json    the clouds in a lattice with a circular component, whose vector light shift acts as a field, with the field of the coils as it is and set again
    python run.py direction     results/direction.json  one atom at rest on the axis against the size and the direction of the field, with the tones on the pair, for the stretched pairs
    python run.py fields        results/fields.json     the moving clouds of the stretched pairs in fields of other sizes and directions, with the tones on the pair and the other settings held
    python run.py headline      results/headline.json   the cloud that the first page quotes

The field that changes during the cooling is that of core.field_noise. A stage runs for one cloud as offsets:D2_stretched. Every cloud is stored in units/ and read back by a run that was stopped.
RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import cloud, clouds as CL, d1, ensemble as EN, interference as IF, keep, manifold as MF, optimize as O, parameters as par, stretched as ST, structure, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 29"
STRETCHED, CLOCKS = ("D2 stretched", "D1 stretched"), ("D2 tone", "D1")
CLOUDS = STRETCHED + CLOCKS
COUNT = 2200
OFFSETS_MG = {"stretched": (-30.0, -20.0, -10.0, -5.0, 5.0, 10.0, 20.0, 30.0), "clock": (-30.0, 30.0)}
MAINS_HZ, MAINS_MG = 50.0, (3.0, 10.0, 30.0)
SWINGS = {"random phase": None, "to the stronger field": 1.0, "to the weaker field": -1.0}                         # the 10 ms of cooling are half a period. A synchronized cooling starts and ends at a
                                                                                                                   # zero crossing, and the field swings to one side between them
FREQUENCIES_HZ, FREQUENCY_MG, FREQUENCY_COUNT = (300.0, 1e3, 3e3, 1e4, 3e4, 1e5, 2e5), 10.0, 1100
WHITE_UG = {"stretched": (10.0, 20.0, 50.0, 100.0), "clock": (100.0,)}                                             # per Hz^1/2
CIRCULAR = {"stretched": (-0.1, -0.05, -0.02, 0.02, 0.05, 0.1), "clock": (0.1,)}                                   # S_3 / S_0 of the lattice
RESET = (-0.2, -0.1, 0.1, 0.2)                                                                                     # of these the field of the coils is set again as well
FIELDS_G, ANGLES_DEG = (-60.0, -45.0, -30.0, -20.0, -10.0, 10.0, 20.0, 30.0, 45.0, 60.0), (0.0, 2.0, 4.0, 7.0, 10.0, 14.0, 20.0, 30.0)


def label(*parts):
    return "_".join(str(p) for p in parts).replace(" ", "_")


def cloud_in(name, noise):
    """the problem of a cloud whose field differs from the calibrated one by noise, the arguments of core.field_noise.FieldNoise"""
    p, x = CL.problem(name), CL.design(name)
    p.field_noise = dict(B_G=float(x[6]), tilt=float(np.deg2rad(x[7])) if CL.kind(name) == "stretched" else 0.0, **noise)
    return p


def follow(name, stage, cases, pool, count):
    """the cloud without a change of the field and in each of cases, on the same atoms with the same random numbers, with the paired differences of <n> from 7 to 10 ms"""
    x, numerics = CL.design(name), dict(CL.numerics(name), batch=count // 2)

    def compute():
        res = EN.evaluate(None, [(CL.problem(name), x)] + [(cloud_in(name, q), x) for q in cases], count, CAMPAIGN, pool, state=CL.home(name), numerics=numerics, keep=True)
        cld, out = EN.cloud(count, CAMPAIGN, numerics["levels"]), []
        for q, (s, a) in zip([{}] + list(cases), res):
            d, sem = EN.paired(cld, a, res[0][1], s["times_us"], window=True)
            out.append(dict(case=q, difference=d, difference_sem=sem, **CL.short(s, name)))
        return out
    rows = keep.unit(UNITS, label(stage, name), [x.tolist(), [sorted((k, repr(v)) for k, v in q.items()) for q in cases], count], compute)
    for r in rows:
        print(name, r["case"], "<n> = %.4f +- %.4f, change %+.4f +- %.4f" % (r["n_window"], r["sem_window"], r["difference"], r["difference_sem"]), flush=True)
    return rows


def stage(file, cases_of, names, count=COUNT):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name = name.replace("_", " ")
            out[name] = follow(name, file[:-5], cases_of(name), pool, count)
    before = O.load(RESULTS, file)["clouds"] if os.path.exists(os.path.join(RESULTS, file)) else {}
    O.save(RESULTS, file, dict(count=count, clouds={**before, **out}))


def offsets(names=CLOUDS):
    stage("offsets.json", lambda name: [dict(offset_G=1e-3 * b) for b in OFFSETS_MG[CL.kind(name)]], names)


def swing_phase(name, side):
    """the phase of the mains at the start of the cooling for which the field of this cloud grows (side 1) or falls (side -1) and is back at its value at the end"""
    return None if side is None else float(-0.5 * np.pi * side * np.sign(CL.design(name)[6]))


def mains(names=STRETCHED):
    stage("mains.json", lambda name: [dict(mains_G=1e-3 * b, mains_Hz=MAINS_HZ, mains_phase=swing_phase(name, side)) for side in SWINGS.values() for b in MAINS_MG], names)


def frequency(names=STRETCHED):
    stage("frequency.json", lambda name: [dict(mains_G=1e-3 * FREQUENCY_MG, mains_Hz=f) for f in FREQUENCIES_HZ], names, FREQUENCY_COUNT)


def white(names=CLOUDS):
    stage("white.json", lambda name: [dict(white=1e-6 * b) for b in WHITE_UG[CL.kind(name)]], names)


def lattice_field_G(name, circular):
    """the field that the vector light shift of the lattice equals at the mean depth of the atoms after the cooling, along the field of the cloud"""
    x = CL.design(name)
    tilt = np.deg2rad(x[7]) if CL.kind(name) == "stretched" else 0.0
    return float(circular * np.cos(tilt) * structure.circular_field_G(MEAN_DEPTH * trap.depth_MHz()))


MEAN_DEPTH = 0.67                                                  # of the axis, over the atoms still trapped after 10 ms (checks.py)


def lattice(names=CLOUDS):
    def cases(name):
        out = [dict(circular=c) for c in CIRCULAR[CL.kind(name)]]
        if CL.kind(name) == "stretched":
            out += [dict(circular=c, offset_G=-lattice_field_G(name, c)) for c in RESET]
        return out
    stage("lattice.json", cases, names)


# one atom at rest --------------------------------------------------------------------------------------------------------------------------------
def rate_matrix(name, tilt_deg=None):
    """the rates (1/s) between the ground sublevels (core.interference.rates) for the tones of a cloud on the axis, with the field at the angle tilt_deg in place of its own"""
    p, x = CL.problem(name), CL.design(name)
    if tilt_deg is not None:
        x[7] = tilt_deg
    s = p.settings(x)
    model = p.tilted(s.B_G, s.tilt) if CL.kind(name) == "stretched" else p.model_at(s.B_G)
    return 1e6 * IF.rates(model.S, s.tones(model)[0])


def rates():
    cases = (("D2 tone", None), ("D2 stretched", 0.0), ("D2 stretched", None), ("D1 stretched", None))
    O.save(RESULTS, "rates.json", dict(states=["%d,%+d" % g for g in structure.STATES], cases=[dict(cloud=n, tilt_deg=a, rates=rate_matrix(n, a).tolist()) for n, a in cases]))


PROBE_PATHS, PATHS_UM = (((1, -1), (0, 0)), ((1, -1), (1, 0))), (0.0, 6.0)          # the transitions of the probe of the clock pair that its dark state does not protect


def _still(job):
    """<n> after 10 ms of an atom at rest at the distance r from the axis, without the transitions off"""
    name, r_um, off = job
    p, x = CL.problem(name), CL.design(name)
    p.coherent, d1.COUPLINGS_OFF = True, off
    try:
        site = cloud.Site(p, r_um)
        L = site.build(p.settings(np.array(x, float)), min(12, site.N), 4)
        return float(MF.occupation(L, L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=CL.home(name)), 1e4, order=8, tol=1e-7)))
    finally:
        d1.COUPLINGS_OFF = ()


def paths():
    cases = (("D2 tone", ()), ("D2 tone", PROBE_PATHS), ("D2 stretched", ()))
    jobs = [(name, r, off) for r in PATHS_UM for name, off in cases]
    with Pool(min(WORKERS, len(jobs))) as pool:
        n = keep.unit(UNITS, "paths", [PATHS_UM, [CL.design(name).tolist() for name, _ in cases]], lambda: pool.map(_still, jobs, chunksize=1))
    O.save(RESULTS, "paths.json", dict(rows=[dict(cloud=name, r_um=r, without_paths=bool(off), n_10ms=v) for (name, r, off), v in zip(jobs, n)]))


def _at(job):
    """<n> after 10 ms of an atom at rest on the axis, and the share of the atoms in the home sublevel, in the field and at the angle given, with the other coordinates of the cloud"""
    name, B, angle = job
    p, x = CL.problem(name), CL.design(name)
    x[6], x[7] = B, angle
    try:
        q = ST.on_axis(p, x, state=CL.home(name))
        return dict(cloud=name, B_G=B, angle_deg=angle, n=q["n_10ms"], home=q["ground"]["1,+1"])
    except (ValueError, ArithmeticError) as e:                     # two tones near a two-photon resonance that the model refuses, or a solve that fails
        return dict(cloud=name, B_G=B, angle_deg=angle, n=None, home=None, why=type(e).__name__)


def direction(names=STRETCHED):
    jobs = [(n.replace("_", " "), B, a) for n in names for B in FIELDS_G for a in ANGLES_DEG]
    with Pool(WORKERS) as pool:
        rows = keep.unit(UNITS, label("direction", *names), jobs, lambda: pool.map(_at, jobs, chunksize=1))
    O.save(RESULTS, "direction.json", dict(rows=rows))


OTHER_FIELDS = {"D2 stretched": ((-45.0, 10.0), (-60.0, 20.0), (-20.0, 4.0)), "D1 stretched": ((-20.0, 10.0), (-10.0, 10.0), (20.0, 10.0))}          # (field in G, angle in degrees)


def fields(names=STRETCHED):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name = name.replace("_", " ")
            points = [CL.design(name)]
            for B, angle in OTHER_FIELDS[name]:
                x = CL.design(name)
                x[6], x[7] = B, angle
                points.append(x)
            out[name] = [dict(B_G=float(x[6]), angle_deg=float(x[7]), **s) for x, s in zip(points, keep.unit(
                UNITS, label("fields", name), [[x.tolist() for x in points], COUNT], lambda: [CL.short(s, name) for s in EN.evaluate(
                    CL.problem(name), points, COUNT, CAMPAIGN, pool, state=CL.home(name), numerics=dict(CL.numerics(name), batch=COUNT // 2))]))]
            for r in out[name]:
                print(name, "%.0f G at %.0f degrees: <n> = %.4f +- %.4f, lost %.3f" % (r["B_G"], r["angle_deg"], r["n_window"], r["sem_window"], r["lost_10ms"]), flush=True)
    before = O.load(RESULTS, "fields.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "fields.json")) else {}
    O.save(RESULTS, "fields.json", dict(count=COUNT, clouds={**before, **out}))


def headline():
    """the stretched pair of the D2 line in a field that oscillates by 10 mG at 50 Hz with a random phase"""
    q = next(r for r in O.load(RESULTS, "mains.json")["clouds"]["D2 stretched"] if r["case"].get("mains_G") == 0.01 and r["case"].get("mains_phase") is None)
    O.save(RESULTS, "headline.json", dict(n_window=q["n_window"], sem=q["sem_window"], P0_10ms=q["P0"], label="%s at 10 mG", start="default", what="D2 line, stretched pair, in a field that oscillates by 10 mG at 50 Hz"))


STAGES = dict(rates=rates, paths=paths, offsets=offsets, mains=mains, frequency=frequency, white=white, lattice=lattice, direction=direction, fields=fields, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:                                           # one cloud of a stage: offsets:D2_stretched
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
