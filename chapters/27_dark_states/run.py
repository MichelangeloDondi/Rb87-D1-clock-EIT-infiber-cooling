"""The computations of chapter 27. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py states        results/states.json     the rates at which the light excites the eight ground states that it shifts and mixes, across the core, for the four clouds of
                                                          core.clouds and for the stretched pair of the D2 line without its weak line
    python run.py resonances    results/resonances.json the two-photon detunings of every pair of couplings that the models hold incoherent
    python run.py standing      results/standing.json   the four clouds with a part of the control that runs back along the fiber at its own frequency
    python run.py rest          results/rest.json       an atom at rest in this standing wave against its phase
    python run.py scaled        results/scaled.json     the same atom without this light, with a stronger and with a weaker control
    python run.py impure        results/impure.json     the slow states of the stretched pair on the D2 line in impure light, and its clouds there as they are, without the coherence of a
                                                          second Lambda system, and with a further weak line
    python run.py other         results/other.json      the emptying of |1,0> in the stretched pair of the D1 line in impure light
    python run.py headline      results/headline.json   the clouds that the first page quotes

The standing wave has another phase at every site of the lattice. The atoms are dealt among PHASES phases, and the tones keep the settings that they have without it. Every cloud is stored
in units/ and read back by a run that was stopped. A stage runs for one cloud as standing:D2_tone. RUN_WORKERS sets the number of processes (default 10)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from dataclasses import replace
from functools import partial
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import json                                                        # noqa: E402
import numpy as np                                                 # noqa: E402
from core import cloud, clouds as CL, d1, ensemble as EN, keep, lattices, manifold as MF, optimize as O, parameters as par, structure, stretched as ST          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
CAMPAIGN = "chapter 27"
CLOUDS = ("D2 tone", "D1", "D2 stretched", "D1 stretched")
WITHOUT = "D2 stretched, no weak line"
RADII_UM = np.arange(0.0, 16.1, 0.25)
SHARES = (1e-3, 3e-3, 1e-2, 3e-2)                                  # of the power of the control, running back
PHASES = 6                                                         # of the standing wave at the center of a site, evenly over a turn
COUNT = 2200


def problem(name):
    return ST.StretchedProblem("along", "D2") if name == WITHOUT else CL.problem(name)


def design(name):
    return CL.design(name.split(",")[0])


def slow_states(name, r_um, p=None):
    """the eight slow eigenstates of the effective Hamiltonian of an atom at the distance r_um from the axis whose photons give no recoil: the rate (1/s) at which each one is excited, and the
    shares of the ground sublevels in it, in the order of core.structure.STATES"""
    p = p or problem(name)
    site = cloud.Site(p, float(r_um))
    L = site.build(p.settings(design(name)), 1, 4)
    H = L.Heff if isinstance(L.Heff, list) else [L.Heff]
    where = {(b, i): k for k, g in enumerate(structure.STATES) for b, i in (site._model.where[("ground", g)],)}
    out = []
    for b, h in enumerate(H):
        value, vector = np.linalg.eig(np.asarray(h))
        for q, v in zip(value, vector.T):
            w = np.abs(v) ** 2 / np.sum(np.abs(v) ** 2)
            share = np.zeros(len(structure.STATES))
            for i, x in enumerate(w):
                if (b, i) in where:
                    share[where[b, i]] = x
            if share.sum() > 0.5:                                  # the others are the excited sublevels
                out.append((float(-2e6 * q.imag), share.tolist()))
    return sorted(out)


def second_detuning(name="D2 stretched"):
    """the two-photon detuning (MHz) between |1,0> and |2,+2> under the control and the probe, on the axis, from the slow eigenvalues that hold them"""
    p = problem(name)
    site = cloud.Site(p, 0.0)
    value, vector = np.linalg.eig(np.asarray(site.build(p.settings(design(name)), 1, 4).Heff))
    at = [value[int(np.argmax(np.abs(vector[site._model.where[("ground", g)][1]]) ** 2 / np.sum(np.abs(vector) ** 2, axis=0)))].real for g in ((1, 0), (2, 2))]
    return float((at[0] - at[1]) / (2 * np.pi))


def states():
    out = {name: [slow_states(name, r) for r in RADII_UM] for name in CLOUDS + (WITHOUT,)}
    O.save(RESULTS, "states.json", dict(r_um=RADII_UM.tolist(), sublevels=[list(g) for g in structure.STATES], second_MHz=second_detuning(),
                                        clouds={n: dict(rate_per_s=[[q[0] for q in row] for row in v], shares=[[q[1] for q in row] for row in v]) for n, v in out.items()}))
    for name, rows in out.items():
        print("%-28s on the axis: " % name + "  ".join("%.0f %s" % (rate, structure.STATES[int(np.argmax(share))]) for rate, share in rows[0][:4]), flush=True)


def beat(m, tones, probe, control):
    """the interference of the control with the strongest returned tone: their difference frequency (MHz), the amplitude of the light shift (MHz) that oscillates at it on each ground
    sublevel, and the phase (rad) by which it turns the two sublevels of the pair against each other"""
    back = max((j for j, t in enumerate(tones) if t.direction == -1), key=lambda j: tones[j].rabi0_MHz)
    by = {(j, g, e): (Om, D) for j, g, e, Om, D in m.couplings([tones[control], tones[back]])}
    f = abs(tones[control].f_MHz - tones[back].f_MHz)
    shift = {g: sum(by[0, g, e][0] * by[1, g, e][0] / 4 * (1 / by[0, g, e][1] + 1 / by[1, g, e][1]) for e in m.S.excited if (0, g, e) in by and (1, g, e) in by) / (2 * np.pi) for g in structure.STATES}
    return dict(f_MHz=f, shift_MHz={"%d,%+d" % g: float(v) for g, v in shift.items()})


def resonances():
    """the pairs of couplings of raman_detunings of the main tones, by the two tones and the two ground sublevels, with their two-photon detunings on the axis, and the interference of the
    two beams"""
    out, beats, main = {}, {}, {"control", "probe", "F = 1 repumper", "F = 2 repumper", "dark-state pump", "dark-state pump, returned"}
    for name in CLOUDS:
        p = problem(name)
        s = p.settings(design(name))
        m = p.model_at(s.B_G)
        if hasattr(p, "tilted"):
            m = p.tilted(s.B_G, s.tilt)
        tones, probe, control = s.tones(m)
        beats[name] = beat(m, list(tones), probe, control)
        seen = {}
        for a, b, g, g2, e, d in m.raman_detunings(list(tones), probe, control):
            seen[(a, b, g, g2)] = float(d)
        out[name] = [dict(tones=[a, b], sublevels=[list(g), list(g2)], detuning_MHz=d) for (a, b, g, g2), d in sorted(seen.items(), key=lambda q: abs(q[1])) if {a, b} <= main]
        near = out[name][0]
        print("%-14s %d pairs of all the tones, the nearest one of the main tones: %s, %s, %+.1f MHz" % (name, len(seen), near["tones"], near["sublevels"], near["detuning_MHz"]), flush=True)
        a, b = (beats[name]["shift_MHz"]["%d,%+d" % g] for g in (CL.home(name), (2, 1)))
        beats[name]["phase_rad"] = abs(a - b) / beats[name]["f_MHz"]
        print("%-14s the two beams beat at %.0f MHz, and shift |2,+1> by %.3f MHz" % ("", beats[name]["f_MHz"], b), flush=True)
    O.save(RESULTS, "resonances.json", dict(clouds=out, beats=beats))


def phases():
    return [2 * np.pi * (k + 0.5) / PHASES for k in range(PHASES)]


def standing(names=CLOUDS):
    out = {}
    with Pool(WORKERS) as pool:
        for name in names:
            x = CL.design(name)
            numerics = dict(CL.numerics(name), batch=COUNT)

            def follow(share):
                p = [CL.standing(name, share, f) for f in phases()] if share else [CL.problem(name)] * PHASES
                s = EN.evaluate(None, [(p, x)], COUNT, CAMPAIGN, pool, state=CL.home(name), numerics=numerics)[0]
                return dict(CL.short(s, name), ground=s["ground"])
            out[name] = []
            for share in (0.0,) + SHARES:
                s = keep.unit(UNITS, "standing_%s_%g" % (name.replace(" ", "_"), share), [x.tolist(), share, PHASES, COUNT], lambda: follow(share))
                out[name].append(dict(share=share, **s))
                print("%-13s share %.0e  <n> = %.4f +- %.4f, lost %.3f" % (name, share, s["n_window"], s["sem_window"], s["lost_10ms"]), flush=True)
    before = O.load(RESULTS, "standing.json")["clouds"] if os.path.exists(os.path.join(RESULTS, "standing.json")) else {}
    O.save(RESULTS, "standing.json", dict(count=COUNT, phases=PHASES, clouds={**before, **out}))


REST_UM, REST_PHASES = (0.0, 8.0), 24


def _times(factor, tone):
    """the tone, the control with factor times its amplitude"""
    return replace(tone, rabi0_MHz=factor * tone.rabi0_MHz) if tone.name == "control" else tone


def _rest(job):
    """<n> after 10 ms of an atom at rest in the standing wave, or with the amplitude of the control multiplied by a factor in its place"""
    name, share, phase, r = job
    if phase is None:
        p = CL.altered(name, partial(_times, share), [share])
    else:
        p = CL.standing(name, share, phase) if share else CL.problem(name)
    site = cloud.Site(p, r)
    L = site.build(p.settings(CL.design(name)), 10, 4)
    return float(MF.occupation(L, L.evolve_quick(site._model.start(L, par.STARTS["default"][1], state=CL.home(name)), 1e4, order=8, tol=1e-6)))


def rest(share=1e-2):
    phase = (2 * np.pi * np.arange(REST_PHASES) / REST_PHASES).tolist()
    jobs = [(name, s, f, r) for name in CLOUDS for r in REST_UM for s, f in [(0.0, 0.0)] + [(share, f) for f in phase]]
    with Pool(WORKERS) as pool:
        n = np.array(pool.map(_rest, jobs, chunksize=1)).reshape(len(CLOUDS), len(REST_UM), -1)
    O.save(RESULTS, "rest.json", dict(share=share, phase=phase, r_um=list(REST_UM), clouds={c: [dict(without=float(row[0]), n=row[1:].tolist()) for row in n[i]] for i, c in enumerate(CLOUDS)}))
    for c, rows in zip(CLOUDS, n):
        print(c, "  ".join("r = %g um: %.4f, %.4f to %.4f" % (r, row[0], row[1:].min(), row[1:].max()) for r, row in zip(REST_UM, rows)), flush=True)


def scaled(share=1e-2):
    """the same atoms without light running back, at the control that they see at the two extreme phases of the standing wave"""
    factors = [1 + share ** 0.5, 1 - share ** 0.5]
    with Pool(WORKERS) as pool:
        n = np.array(pool.map(_rest, [(name, f, None, REST_UM[1]) for name in CLOUDS for f in factors], chunksize=1)).reshape(len(CLOUDS), -1)
    O.save(RESULTS, "scaled.json", dict(share=share, r_um=REST_UM[1], factors=factors, clouds={c: row.tolist() for c, row in zip(CLOUDS, n)}))
    print({c: np.round(row, 4).tolist() for c, row in zip(CLOUDS, n)}, flush=True)


# the second Lambda system of the stretched pair in impure light ---------------------------------------------------------------------------------------
PURITIES_DB, ELLIPSES_DEG = (20.0, 15.0), (0.0, 180.0)
FURTHER = ((1, 0), (1, 1), -10.0, 0.4)                             # a line on |1,0> -> |1',+1>, as strong as the weak line of the cloud
CASES = ("as it is", "without the second coherence", "with a further line")
IMPURE_COUNT = 1100


def impure_problem(dB, phase, further=False, rabi_MHz=FURTHER[3]):
    return ST.StretchedProblem("along", "D2", extinction_dB=dB, phase_deg=phase, pump=(CL.WEAK_LINE, FURTHER[:3] + (rabi_MHz,)) if further else CL.WEAK_LINE)


def impure_case():
    """one cloud, in a process of its own"""
    q, name = lattices.case(), "D2 stretched"
    if q["case"] == CASES[1]:                                      # the sigma- light of the control on |2,+2>, which meets the probe on |1,0> at |F',+1>, as a rate and a light shift alone
        held = d1.CoherentModel.coherent_coupling
        d1.CoherentModel.coherent_coupling = lambda model, j, g, e, probe, control: held(model, j, g, e, probe, control) and not (j == control and g == (2, 2) and e[1] == 1)
    p, x = impure_problem(q["dB"], q["phase"], q["case"] == CASES[2], q["rabi_MHz"]), CL.design(name)
    p.secular = q["case"] != CASES[1]                              # the model would refuse this resonance as incoherent
    tag = "impure_%s_%g_%d" % ("pure" if q["dB"] is None else "%g" % q["dB"], q["phase"], CASES.index(q["case"])) + ("" if q["rabi_MHz"] == FURTHER[3] else "_%g" % q["rabi_MHz"])
    s = keep.unit(UNITS, tag, [x.tolist(), IMPURE_COUNT, repr(FURTHER)], lambda: (lambda s: dict(CL.short(s, name), ground=s["ground"]))(
        EN.evaluate(p, [x], IMPURE_COUNT, CAMPAIGN + " impure", lattices.Serial(), state=CL.home(name), numerics=dict(CL.numerics(name), batch=IMPURE_COUNT))[0]))
    print("%s dB, phase %3.0f, %-26s %.1f MHz <n> = %.4f +- %.4f, |1,0> %.3f" % (q["dB"], q["phase"], q["case"], q["rabi_MHz"], s["n_window"], s["sem_window"], s["ground"]["1,+0"]["pop"]))
    print(json.dumps(dict(q, cloud=s)))


STRONG_MHZ = 0.8                                                   # the further line that cools best at 15 dB, followed at every purity, and one twice as strong
STRONGER = [(dB, phase, STRONG_MHZ) for dB in (20.0, 15.0, 10.0) for phase in ELLIPSES_DEG] + [(None, 0.0, STRONG_MHZ)] + [(dB, 0.0, 2 * STRONG_MHZ) for dB in (15.0, 10.0, None)]


def impure_states(dB, phase, further):
    """the slow states of the stretched pair of the D2 line across the core in impure light"""
    p = impure_problem(dB, phase, further, STRONG_MHZ)
    return [slow_states("D2 stretched", r, p) for r in RADII_UM]


def impure():
    name, x = "D2 stretched", CL.design("D2 stretched")
    jobs = [dict(dB=dB, phase=phase, case=case, rabi_MHz=FURTHER[3]) for dB in PURITIES_DB for phase in ELLIPSES_DEG for case in CASES]
    jobs += [dict(dB=dB, phase=phase, case=CASES[2], rabi_MHz=rabi) for dB, phase, rabi in STRONGER]
    clouds = lattices.farm(__file__, [(1064.0, 0.5, None, q) for q in jobs], WORKERS, "impure_case")
    rows = []
    for dB in PURITIES_DB:
        for phase in ELLIPSES_DEG:
            for further in (False, True):
                q = impure_states(dB, phase, further)
                rows.append(dict(dB=dB, phase=phase, further=further, rate_per_s=[[a[0] for a in row] for row in q], shares=[[a[1] for a in row] for row in q]))
    O.save(RESULTS, "impure.json", dict(x=x.tolist(), count=IMPURE_COUNT, r_um=RADII_UM.tolist(), states=rows, clouds=clouds))


def other():
    """the rate at which the light excites the state with the largest share of |1,0> in the stretched pair of the D1 line, in pure and in impure light"""
    k, name, rows = structure.STATES.index((1, 0)), "D1 stretched", []
    for dB in (None,) + PURITIES_DB:
        for phase in ELLIPSES_DEG if dB else (0.0,):
            p = ST.StretchedProblem("along", "D1", extinction_dB=dB, phase_deg=phase)
            q = [slow_states(name, r, p) for r in OTHER_UM]
            rows.append(dict(dB=dB, phase=phase, rate_per_s=[max(row, key=lambda a: a[1][k])[0] for row in q]))
            print("%s dB, phase %3.0f: |1,0> is excited at %s 1/s" % (dB, phase, np.round(rows[-1]["rate_per_s"]).tolist()), flush=True)
    O.save(RESULTS, "other.json", dict(cloud=name, r_um=OTHER_UM, rows=rows))


OTHER_UM = [0.0, 4.0, 8.0, 12.0]


def headline():
    """the clouds that other pages quote: the stretched pair of the D2 line at 20 dB with a further weak line and without it, and the design of chapter 13 in a standing wave of the control"""
    rows = [r for r in O.load(RESULTS, "impure.json")["clouds"] if (r["dB"], r["phase"]) == (20.0, 0.0)]
    q = {CASES[0]: next(r["cloud"] for r in rows if r["case"] == CASES[0]), CASES[2]: next(r["cloud"] for r in rows if r["case"] == CASES[2] and r["rabi_MHz"] == STRONG_MHZ)}
    waves = {r["share"]: r["n_window"] for r in O.load(RESULTS, "standing.json")["clouds"]["D2 tone"]}
    c = q[CASES[2]]
    O.save(RESULTS, "headline.json", dict(n_10ms=c["n_10ms"], sem=c["sem"], P0_10ms=c["P0"], label="%s at 20 dB", start="default", what="D2 line, stretched pair with a further weak line, at an extinction ratio of 20 dB",
                                          n_window=c["n_window"], without_line=q[CASES[0]]["n_window"], share_10=q[CASES[0]]["ground"]["1,+0"]["pop"],
                                          standing={"%g" % (100 * k): n for k, n in waves.items()}))


STAGES = dict(states=states, resonances=resonances, standing=standing, rest=rest, scaled=scaled, impure=impure, other=other, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    if sys.argv[1:] == ["impure_case"]:
        impure_case()
    else:
        for name in sys.argv[1:] or list(STAGES):
            print(name, flush=True)
            if ":" in name:
                name, arg = name.split(":")
                STAGES[name]((arg.replace("_", " "),))
            else:
                STAGES[name]()
