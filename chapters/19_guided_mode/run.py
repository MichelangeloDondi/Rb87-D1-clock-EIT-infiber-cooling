"""The computations of chapter 19. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py shares        results/shares.json     four clouds against the share of the power in the LP02 mode, in the lattice beams, in the cooling light and in both
    python run.py optimized     results/optimized.json  the configurations of chapter 14 with one percent in the LP02 mode of every beam, at their settings and with every setting searched for this light
    python run.py returned      results/returned.json   two configurations of chapter 14 with several shares, when the returned light has the phase between the two modes of the other beams and when it has one of its own
    python run.py headline      results/headline.json   the cloud of the design to build now with this light, for the first page

A stage runs for one cloud as shares:D2_tone. The clouds are those of core.clouds, and the light that of core.modes. Every part is stored in units/ and read back by a run that
was stopped. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import clouds as CL, ensemble as EN, keep, modes as M, optima as OPT, optimize as O          # noqa: E402
from core.search import descent                                    # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 19"
CLOUDS = ("D2 tone", "D1", "D2 stretched", "D1 stretched")
SHARES = (0.003, 0.01, 0.03)                                       # of the power in the LP02 mode
WHERE = {"lattice": lambda s: (s, 0.0), "cooling light": lambda s: (0.0, s), "both": lambda s: (s, s)}
RETURNED, EVERY, FEW, MUCH = ("D2 clock, EOM", "D2 stretched, EOM"), (0.002, 0.01, 0.03), 0.01, 0.10          # of the stage returned: the configurations, the shares of every beam, and the share of the returned light beside that of the others
SEARCH_SHARE = 0.01                                                # of every beam in the stage optimized
COUNT, MANY, BATCHES = 2200, 6600, 10                              # atoms of a point, those of a cloud of the stage optimized, and the pairs of phases of the two modes that share them


def short(s, name):
    return dict(CL.short(s, name), kept=s["kept"], by_phase=s["by_phase"])


def follow(name, points, count, pool, tag):
    """the clouds of points, each (coordinates, light of the lattice, light of the cooling beams), in the model of the final clouds"""
    p = CL.problem(name)
    return keep.unit(UNITS, "%s_%s" % (tag, name.replace(" ", "_")), [[np.asarray(x).tolist(), repr(a), repr(b)] for x, a, b in points] + [count, BATCHES], lambda: [short(s, name) for s in M.evaluate(
        [(p, x, a, b) for x, a, b in points], count, CAMPAIGN, pool, CL.numerics(name), BATCHES, CL.home(name))])


def shares(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            name, x = name.replace("_", " "), CL.design(name.replace("_", " "))
            rows, base = {}, follow(name, [(x, 0.0, 0.0)], COUNT, pool, "pure")[0]
            print(name, "pure %.4f +- %.4f" % (base["n_window"], base["sem_window"]), flush=True)
            for where, light in WHERE.items():
                res = follow(name, [(x,) + light(s) for s in SHARES], COUNT, pool, where.replace(" ", "_"))
                rows[where] = [dict(share=s, **q) for s, q in zip(SHARES, res)]
                print(name, where, ["%g: %.4f +- %.4f, lost %.3f" % (r["share"], r["n_window"], r["sem_window"], r["lost_10ms"]) for r in rows[where]], flush=True)
            out[name] = dict(x=x.tolist(), pure=base, **rows)
    save("shares.json", out)


OPTIMIZED = ("D2 clock, EOM", "D2 stretched, EOM", "D2 clock, AOMs", "D2 stretched, AOMs")          # of chapter 14, the light of one laser and of independent tones on the D2 line


def _brief(s, home):
    own = s["ground"]["%d,%+d" % home]
    return dict({k: s[k] for k in ("n_window", "sem_window", "n_10ms", "sem", "lost_10ms", "P0", "photons", "n_t", "sem_t", "times_us", "by_phase")}, share_home=own["pop"], n_home=own["n"])


def _estimate(job):
    name, y, share = job
    try:
        p, x = OPT.point(name, y)
        if hasattr(p, "accepts") and not p.accepts(x):
            return np.nan
        return min(M.estimate(p, x, share), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def optimized(names=OPTIMIZED):
    """the configurations of chapter 14 with SEARCH_SHARE of every beam in the LP02 mode: at their settings for one mode, and with every setting searched for this light along the estimate of core.modes"""
    found = {q["name"]: q["y"] for q in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if q["extinction_dB"] is None}
    out, s = {}, SEARCH_SHARE
    with Pool(WORKERS) as pool:
        for name in (n.replace("_", " ") for n in names):
            _, lower, upper, steps = OPT.box(name)
            first, key = OPT.whole(name, found[name]), name.replace(", ", "_").replace(" ", "_")
            value = lambda points, share=s: np.array(pool.map(_estimate, [(name, [float(v) for v in y], share) for y in points], chunksize=1))
            y, n, record = keep.unit(UNITS, "optimized_" + key, [first, s], lambda: (lambda r: [r[0].tolist(), float(np.exp(r[1])), r[2]["evaluations"]])(
                descent(lambda points: np.log(value(points)), np.array(first), lower, upper, steps, rounds=20)))
            held, one = value([first])[0], value([first], 0.0)[0]
            p = OPT.point(name, first)[0]
            clouds = keep.unit(UNITS, "optimized_clouds_" + key, [first, y, s, MANY, BATCHES], lambda: [_brief(q, OPT.home(name)) for q in M.evaluate(
                [(p, OPT.point(name, z)[1], share, share) for z, share in ((first, 0.0), (first, s), (y, s))], MANY, CAMPAIGN, pool, EN.FAST_TENSOR, BATCHES, OPT.home(name))])
            out[name] = dict(y=first, y_two=y, estimates=dict(one=float(one), held=float(held), searched=n), clouds=dict(zip(("one", "held", "searched"), clouds)))
            print("%-20s estimate %.4f in one mode, %.4f with %g percent in LP02 and %.4f searched again. Clouds" % (name, one, held, 100 * s, n), ["%.4f +- %.4f" % (q["n_window"], q["sem_window"]) for q in clouds],
                  np.round(y, 2).tolist(), flush=True)
            before = O.load(RESULTS, "optimized.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "optimized.json")) else {}
            O.save(RESULTS, "optimized.json", dict(share=s, clouds={**before, **out}))


def save(name, out):
    """writes the clouds out into results/NAME beside those that this run did not compute"""
    before = O.load(RESULTS, name)["clouds"] if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, dict(count=COUNT, batches=BATCHES, clouds={**before, **out}))


def returned(names=RETURNED):
    """The light that cools leaves the fiber at the tip, passes the acousto-optic modulator and enters the core anew. The phase between its two modes is then not that of the forward beam. The clouds of some configurations at their
    settings for one mode, with the shares of EVERY in all beams, with FEW in the lattice and in the forward beam and MUCH in the returned light, and at the settings of the stage optimized"""
    found = {q["name"]: q["y"] for q in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "equal.json")["rows"] if q["extinction_dB"] is None}
    two, out = O.load(RESULTS, "optimized.json")["clouds"], {}
    with Pool(WORKERS) as pool:
        for name in (n.replace("_", " ") for n in ([names] if isinstance(names, str) else names)):
            (p, x), key = OPT.point(name, found[name]), name.replace(", ", "_").replace(" ", "_")
            rows = [dict(share=s, returned=s, own=own, light="one mode") for own in (False, True) for s in EVERY] + [dict(share=FEW, returned=MUCH, own=True, light="one mode")]
            rows += [dict(share=SEARCH_SHARE, returned=SEARCH_SHARE, own=True, light="two modes")] if name in two else []
            points = [(p, x if r["light"] == "one mode" else OPT.point(name, two[name]["y_two"])[1], r["share"], r["share"]) + ((r["returned"],) if r["own"] else ()) for r in rows]
            got = keep.unit(UNITS, "returned_" + key, [[np.asarray(q[1]).tolist(), *q[2:]] for q in points] + [COUNT, BATCHES],
                            lambda: [_brief(s, OPT.home(name)) for s in M.evaluate(points, COUNT, CAMPAIGN, pool, EN.FAST_TENSOR, BATCHES, OPT.home(name))])
            out[name] = [dict(r, **q) for r, q in zip(rows, got)]
            for r in out[name]:
                print("%-18s %g and %g percent, %s phase, light for %s: %.4f +- %.4f, by phase %.3f to %.3f" % (name, 100 * r["share"], 100 * r["returned"], "own" if r["own"] else "one", r["light"], r["n_window"], r["sem_window"], min(r["by_phase"]), max(r["by_phase"])), flush=True)
    before = O.load(RESULTS, "returned.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "returned.json")) else {}
    O.save(RESULTS, "returned.json", dict(count=COUNT, batches=BATCHES, clouds={**before, **out}))


def headline():
    q = O.load(RESULTS, "shares.json")["clouds"]["D2 tone"]["both"][SHARES.index(0.01)]
    O.save(RESULTS, "headline.json", dict(n_10ms=q["n_10ms"], sem=q["sem"], P0_10ms=q["P0"], label="%s at 1 percent", start="default", what="D2 line, one percent of the light in the LP02 mode"))


STAGES = dict(shares=shares, optimized=optimized, returned=returned, headline=headline)

if __name__ == "__main__":
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        if ":" in name:
            name, arg = name.split(":")
            STAGES[name]((arg,))
        else:
            STAGES[name]()
