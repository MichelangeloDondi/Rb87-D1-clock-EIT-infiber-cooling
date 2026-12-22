#!/usr/bin/env python3
"""The optics of the cooling light for one atom on the fiber axis (docs/OPTICS.md): the searches of the four configurations of
core/optics.py in the model of chapter 7, the evaluations at their optima, and the figures of the page.

    python tools/optics.py --search CONFIG       the search of one configuration from chapter 7's optimum (1 to 9.5 h on 2 processes)
    python tools/optics.py --restart CONFIG      the same search started at the optimum it found, which must end where it began
    python tools/optics.py --evaluate [CONFIG]   the evaluations at each optimum (UNITS), on RUN_WORKERS processes (default 1)
    python tools/optics.py --collect             images/optics.json from the results, and the figures drawn from it
    python tools/optics.py --draw                the figures again from images/optics.json
    python tools/optics.py --summary             one line per evaluation on disk
    python tools/optics.py --self-test           the tones of every evaluation against their definitions, on passing and failing cases (seconds)

Every search and every evaluation is written to tools/optics_results/CONFIG/ as soon as it ends, and an evaluation already there is
skipped, so that a stopped run resumes from disk. The configurations are those of core.optics: present, present_pump, split and
split_pump. Each configuration with the pump is read against its matched control, the same optics without the pump searched from the same
start (core.optics.CONTROL_OF).

The evaluations at each optimum (units):

  check          <n> after 10 ms through core.optics.evaluate, the computation of the search. It must give the search's <n> to 1e-9
  start          the same at the start of the search, against the first point of its path, to 1e-9
  times          <n> on the times of the curves of the chapters (core.optimize.CURVE_TIMES_US) and in the stationary state, the
                 population and the <n> of each ground sublevel after 1, 3, 5 and 10 ms and in the stationary state, and the internal
                 populations after 10 ms (the populations of the level scheme)
  rates          the rate at which each tone empties each ground sublevel and the light shift it gives it, through the couplings that the
                 model eliminates, and the leakage of the pump out of |1,-1> through F' = 2. No evolution
  zero_pump      the configurations with the pump: <n> after 10 ms at their optimum with the pump at zero, which separates the gain of the
                 pump from the move of the other settings
  frozen:B       <n> after 10 ms at the axial field B (G), with the laboratory frequencies and the Rabi frequencies of the optimum held. The
                 pump follows its transition |1,0> -> |1',-1>, from which it is set
  recal:B        <n> after 10 ms at the field B with the settings recalibrated: the optimum's coordinates with the field replaced
  rf:E           <n> after 10 ms with the radio-frequency power of the EOM's tone that makes the probe off by the fraction E, the laser
                 power and the frequencies held: every index scales by (1 + E)^1/2. In the split optics the carrier of the EOM, removed at
                 the first zero of J0, comes back
  pump_power:E   the configurations with the pump: the pump's power off by the fraction E. With the second tone on the EOM it is the power of
                 that tone, which also changes the depletion of the carrier and so the control and the probe
  pump_freq:D    the configurations with the pump: the pump's frequency moved by D (MHz), every other frequency held. With the second tone
                 on the EOM that tone moves by D
  orders         <n> after 10 ms with more orders of each EOM: |n| <= ORDERS_MORE in the split optics, and the lines above FLOOR_MORE with
                 the two-tone EOM, against core.optics.ORDERS and core.optics.FLOOR in the searches
  extinction     <n> after 10 ms with the opposite circular polarization added to every tone EXTINCTION_DB below it in power, as an
                 incoherent tone, with the rate at which each added tone empties the clock states. The pairs it forms near a two-photon
                 resonance are recorded, since the model treats them incoherently: the coherent couplings of an elliptical polarization
                 are beyond this model (planned chapter 23)"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

for _k in ("VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402
from scipy.special import jv  # noqa: E402
from core import optics as OP, manifold as MF, d1, optimize as O, structure, parameters, constants  # noqa: E402

OUT = os.path.join(ROOT, "tools", "optics_results")
IMAGES = os.path.join(ROOT, "images")
SUMMARY = os.path.join(IMAGES, "optics.json")
HIGH_FIELDS_G = (5.0, 10.0, 20.0, 30.0, 33.0, 36.0, 40.0, 45.0, 50.0, 55.0, 60.0, 80.0)   # recal:B beyond the clock field, through the
                                                  # fields where the Zeeman energy of the excited level matches the detuning (chapter 7's
                                                  # optimum at high field, 30 G for its 42.7 MHz). A unit refused there leaves a gap
FIELDS_G = (0.001, 0.003, 0.01, 0.02, 0.03, 0.04, 0.05, 0.07, 0.1, 0.15, 0.2, 0.3, 0.5, 1.0, 2.0, 3.23)   # 1 mG to 3.23 G, the field
                                         # at which the clock transition of the free atom is stationary in the field
RF_ERRORS = (-0.1, -0.03, 0.03, 0.1)
PUMP_POWER_ERRORS = (-0.3, -0.1, 0.1, 0.3)
PUMP_DETUNINGS_MHZ = (-1.0, -0.3, 0.3, 1.0)
ORDERS_MORE = 5
FLOOR_MORE = 1e-4
EXTINCTION_DB = 10.0
SUBLEVEL_TIMES_US = (1000.0, 3000.0, 5000.0, 10000.0)
AGREE = 1e-9                             # the relative difference allowed between the check and the search at the optimum
AGREE_LOG = 1e-4                         # the move that core.manifold.pattern_search accepts must lower log <n> by more than this
WORKERS_SEARCH = 2
NAMES = {"present": "one EOM", "present_pump": "present optics with the pump", "split": "split beams",
         "split_pump": "split optics with the pump"}


# the searches -------------------------------------------------------------------------------------------------------------------------------
def _plain(x):
    """a numpy scalar or array as the JSON number or list it holds (the extinction unit's count of pairs is a numpy integer)"""
    if isinstance(x, np.generic):
        return x.item()
    if isinstance(x, np.ndarray):
        return x.tolist()
    raise TypeError("%r is not JSON serializable" % (x,))


def _write(path, record):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as f:
        json.dump(record, f, indent=1, default=_plain)
        f.write("\n")
    os.replace(path + ".tmp", path)


def _read(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def optimum(config):
    """the record of the search of a configuration (tools/optics_results/CONFIG/optimum.json): x, <n> after 10 ms and the search"""
    return _read(os.path.join(OUT, config, "optimum.json"))


def search(config, restart=False):
    """core.manifold.pattern_search with the steps four times smaller than a first search and expand 8, as chapter 7's own refinement,
    from chapter 7's optimum (core.optics.start_of), or with restart from the optimum the search found. The state is written after every
    iteration, and a search started again with the same code continues from it"""
    P = OP.OpticsProblem(config)
    x0 = np.array(optimum(config)["x"] if restart else OP.start_of(config), float)
    name = "restart" if restart else "search"
    workers = int(os.environ.get("RUN_WORKERS", str(WORKERS_SEARCH)))
    t0 = time.time()
    print("%s of %s, %d processes" % (name, config, workers), flush=True)
    with Pool(workers) as pool:
        x, fx, info = MF.pattern_search(P, x0, "default", pool, max_iterations=100, scale=0.25, expand=8.0,
                                        state=os.path.join(OUT, config, name + "_state.json"))
    seconds = time.time() - t0
    if restart:
        n0 = optimum(config)["n_10ms"]
        moved = [i for i in range(len(x0)) if x[i] != x0[i]]
        same = not moved or abs(fx - np.log(n0)) <= AGREE_LOG
        r = dict(config=config, x0=x0.tolist(), x=list(map(float, x)), n_10ms=float(np.exp(fx)), search_n_10ms=n0, moved_coordinates=moved,
                 ends_where_it_began=bool(same), seconds=round(seconds, 1), **info)
        _write(os.path.join(OUT, config, "restart.json"), r)
        print("%s %s: <n> %.6g against the search's %.6g, coordinates moved %s" % ("PASS" if same else "FAIL", config, np.exp(fx), n0,
                                                                                  moved), flush=True)
        return 0 if same else 1
    r = OP.evaluate(P, x)
    r.update(search=dict(n_10ms=float(np.exp(fx)), seconds=round(seconds, 1), max_iterations=100, **info), start=x0.tolist(),
             settings=P.describe(P.settings(x)))
    _write(os.path.join(OUT, config, "optimum.json"), r)
    print("%s: <n> after 10 ms %.6g after %d iterations" % (config, np.exp(fx), info["iterations"]), flush=True)
    return 0


# the evaluations at the optima --------------------------------------------------------------------------------------------------------------
def units(config):
    """the evaluations of a configuration, the longest first"""
    out = ["times", "check", "start", "rates", "frozen:opt"] + ["frozen:%g" % B for B in FIELDS_G] + ["recal:%g" % B for B in FIELDS_G]
    out += ["recal:%g" % B for B in HIGH_FIELDS_G]
    out += ["rf:%g" % E for E in RF_ERRORS] + ["orders", "extinction"]
    if config in OP.PUMPED_CONFIGS:
        out += ["zero_pump"] + ["pump_power:%g" % E for E in PUMP_POWER_ERRORS] + ["pump_freq:%g" % D for D in PUMP_DETUNINGS_MHZ]
    return out


def nominal(P, x):
    """the settings at x and their tones, the model at the optimum's field"""
    s = P.settings(np.asarray(x, float))
    tones, probe, control = s.tones(P.model)
    return s, list(tones), probe, control


def unit_tones(config, P, x, unit):
    """(model, tones, probe, control, details) of an evaluation other than check, times, rates, zero_pump and recal"""
    s, tones, probe, control = nominal(P, x)
    kind, _, arg = unit.partition(":")
    model, details = P.model, {}
    two_tone = config in OP.TWO_TONE_CONFIGS
    if kind == "frozen":
        B = s.B_G if arg == "opt" else float(arg)
        model = P.model_at(B, getattr(P, "transverse_G", 0.0))
        details = dict(B_G=B)
        if config == "split_pump":
            tones = OP.with_pump(tones, f=OP.pump_frequency(model, s))
        elif two_tone:
            tones, probe, control = OP.two_tone_variant(s, tones, OP.pump_frequency(model, s))
    elif kind == "rf":
        E = float(arg)
        details = dict(rf_error=E)
        if two_tone:
            tones, probe, control = OP.two_tone_variant(s, tones, OP.pump_frequency(model, s), E1=E)
        else:
            tones, probe, control = OP.split_variant(s, tones, E)
    elif kind == "pump_power":
        E = float(arg)
        details = dict(pump_power_error=E)
        if config == "split_pump":
            tones = OP.with_pump(tones, scale=np.sqrt(1.0 + E))
        else:
            tones, probe, control = OP.two_tone_variant(s, tones, OP.pump_frequency(model, s), E2=E)
    elif kind == "pump_freq":
        D = float(arg)
        details = dict(pump_moved_MHz=D)
        if config == "split_pump":
            tones = OP.with_pump(tones, f=OP.pump_frequency(model, s) + D)
        else:
            tones, probe, control = OP.two_tone_variant(s, tones, OP.pump_frequency(model, s) + D)
    elif kind == "orders":
        if two_tone:
            tones, probe, control = OP.two_tone_variant(s, tones, OP.pump_frequency(model, s), floor=FLOOR_MORE)
            details = dict(floor=FLOOR_MORE, searched_floor=OP.FLOOR)
        else:
            tones, probe, control = OP.split_variant(s, tones, orders=ORDERS_MORE)
            details = dict(orders=ORDERS_MORE, searched_orders=OP.ORDERS)
    elif kind == "extinction":
        tones = OP.with_extinction(tones, EXTINCTION_DB)
        details = dict(extinction_dB=EXTINCTION_DB)
    else:
        raise ValueError("unknown evaluation %s" % unit)
    return model, tones, probe, control, details


def _evolve(P, L):
    xx = L.evolve(P.initial(L, "default"), [MF.TIME_US], gamma=0.1 * MF.TIME_US)[0]
    return MF.occupation(L, xx), 1 - float(np.real(L.trace(xx)))


def _rates(P, s):
    """the rates and light shifts of every tone on every ground sublevel, and the pump's leakage out of |1,-1> by excited level"""
    tones, probe, control = s.tones(P.model)
    rates, shifts = OP.pump_rates(P.model, tones, probe, control, structure.STATES[:3] + structure.STATES[3:])
    key = lambda g: "%d,%+d" % g
    out = dict(rates_per_s={key(g): v for g, v in rates.items()}, shifts_kHz={key(g): v for g, v in shifts.items()})
    if any(t.name == "dark-state pump" for t in tones):
        out["pump_on_1m1_per_s"] = {str(F): v for F, v in OP.pump_rates_by_level(P.model, tones, probe, control, (1, -1),
                                                                                 "dark-state pump").items()}
        out["pump_on_1_0_per_s"] = {str(F): v for F, v in OP.pump_rates_by_level(P.model, tones, probe, control, (1, 0),
                                                                                 "dark-state pump").items()}
        out["pump_on_1p1_per_s"] = {str(F): v for F, v in OP.pump_rates_by_level(P.model, tones, probe, control, (1, 1),
                                                                                 "dark-state pump").items()}
    out["optics"] = P.describe(s)["optics"]
    out["tones"] = len(tones)
    return out


def run_unit(job):
    config, unit = job
    opt = optimum(config)
    x = np.array(opt["x"], float)
    P = OP.OpticsProblem(config)
    t0 = time.time()
    out = dict(config=config, unit=unit, x=x.tolist(), search_n_10ms=opt["search"]["n_10ms"])
    if unit == "check":
        r = OP.evaluate(P, x)
        out.update(n_10ms=r.get("n_10ms"), lost_10ms=r.get("lost_10ms"), ground=r.get("ground"), pairs=r["pairs"], refused=r.get("refused"))
    elif unit == "start":
        x0, logn0 = opt["search"]["path"][0]
        r = OP.evaluate(P, np.array(x0, float), populations=False)
        out.update(x=list(map(float, x0)), n_10ms=r.get("n_10ms"), path_n_10ms=float(np.exp(logn0)), refused=r.get("refused"))
    elif unit.startswith("recal:"):
        y = x.copy()
        y[6] = float(unit.split(":")[1])
        r = OP.evaluate(P, y)
        out.update(B_G=float(y[6]), n_10ms=r.get("n_10ms"), lost_10ms=r.get("lost_10ms"), ground=r.get("ground"), pairs=r["pairs"],
                   refused=r.get("refused"))
    elif unit == "times":
        s, tones, probe, control = nominal(P, x)
        L = P.build(s, P.N)
        times = sorted(set(O.CURVE_TIMES_US.tolist()) | set(SUBLEVEL_TIMES_US))
        states = L.evolve_many(P.initial(L, "default"), times, per_decade=1, m=40, tol=1e-5)
        out["times_us"] = times
        out["n_t"] = [MF.occupation(L, xx) for xx in states]
        at = {t: xx for t, xx in zip(times, states)}
        out["lost_10ms"] = 1 - float(np.real(L.trace(at[10000.0])))
        out["by_sublevel"] = {"%g" % t: OP.by_sublevel(P, L, at[t]) for t in SUBLEVEL_TIMES_US}
        out["internal_10ms"] = [np.real(v).tolist() for v in MF.internal_populations(L, at[10000.0])]
        Ls = P.build(s, MF.N_STATIONARY)
        xs = Ls.stationary(P.initial(Ls, "default"), MF.SHIFT_US)
        out["n_ss"] = MF.occupation(Ls, xs)
        out["ss_by_sublevel"] = OP.by_sublevel(P, Ls, xs)
    elif unit == "rates":
        out.update(_rates(P, P.settings(x)))
    elif unit == "zero_pump":
        s = P.zero_pump(x)
        L = P.build(s, P.N)
        out["n_10ms"], out["lost_10ms"] = _evolve(P, L)
    else:
        model, tones, probe, control, details = unit_tones(config, P, x, unit)
        out.update(details)
        pairs = OP.raman_pairs(model, tones, probe, control)
        out["pairs"] = dict(pairs, near=pairs["near"][:12])
        out["tones"] = len(tones)
        near = pairs["near"]
        if unit == "extinction":
            impurity = [t.name for t in tones if t.name.endswith(" impurity")]
            rates, _ = OP.pump_rates(model, tones, probe, control, [d1.G1, d1.G2])
            out["impurity_rates_per_s"] = {"%d,%+d" % g: {k: v for k, v in r.items() if k in impurity} for g, r in rates.items()}
            out["impurity_pairs_above"] = int(sum(p["raman_ratio"] > OP.RAMAN_MAX for p in near))
        if unit != "extinction" and near and near[0]["raman_ratio"] > OP.RAMAN_MAX:
            out["refused"] = "a pair %.3g of the probe and control's coupling, %.4f MHz from two-photon resonance" % (
                near[0]["raman_ratio"], near[0]["detuning_MHz"])
        else:
            P.model = model
            L = model.build(tones, probe, control, P.N, secular=False)
            out["n_10ms"], out["lost_10ms"] = _evolve(P, L)
    out["seconds"] = round(time.time() - t0, 1)
    return out


def target(config, unit):
    return os.path.join(OUT, config, "units", unit.replace(":", "_") + ".json")


def evaluate(configs, wanted=None):
    jobs = [(c, u) for c in configs for u in units(c) if (wanted is None or u in wanted) and not os.path.exists(target(c, u))]
    jobs.sort(key=lambda j: (j[1] != "times", units(j[0]).index(j[1])))
    workers = int(os.environ.get("RUN_WORKERS", "1"))
    print("%d evaluations on %d processes, %s" % (len(jobs), workers, time.strftime("%H:%M:%S")), flush=True)
    failed = 0
    with Pool(workers) as pool:
        for r in pool.imap_unordered(run_unit, jobs):
            _write(target(r["config"], r["unit"]), r)
            n = r.get("n_10ms", r["n_t"][-1] if "n_t" in r else None)
            print("%-13s %-15s <n> 10 ms %s  %.0f s%s" % (r["config"], r["unit"], n, r["seconds"],
                  "  refused: " + r["refused"] if r.get("refused") else ""), flush=True)
            if r["unit"] in ("check", "start"):
                ref = r["search_n_10ms"] if r["unit"] == "check" else r["path_n_10ms"]
                ok = isinstance(n, float) and abs(n / ref - 1) <= AGREE
                failed += not ok
                print("%s %s %s: <n> %.10g against the search's %.10g, to %g" % ("PASS" if ok else "FAIL", r["config"], r["unit"], n, ref, AGREE),
                      flush=True)
    return 1 if failed else 0


def summary():
    for config in OP.CONFIGS:
        for unit in units(config):
            t = target(config, unit)
            if os.path.exists(t):
                r = _read(t)
                n = r.get("n_10ms", r["n_t"][-1] if "n_t" in r else None)
                print("%-13s %-15s <n> 10 ms %s%s  %.0f s" % (config, unit, "%.4e" % n if isinstance(n, float) else n,
                      "  refused: " + r["refused"][:60] if r.get("refused") else "", r["seconds"]))


# the figures ---------------------------------------------------------------------------------------------------------------------------------
SCHEME_CONFIG = "present_pump"           # the level scheme of the page: the present optics with the dark-state pump
REFS = {"control": (d1.G2, d1.E0), "probe": (d1.G1, d1.E0), "F = 1 repumper": d1.REP1_REFERENCE, "F = 2 repumper": d1.REP2_REFERENCE,
        "dark-state pump": OP.PUMPED}


def scheme_drawing(config=SCHEME_CONFIG, internal=None):
    """(fig, dr): the D1 manifold at the optimum of a configuration with the present optics, with its four tones and the dark-state pump
    through core.level_scheme, the settings of the EOM's two drives above it, and with the internal populations after 10 ms (internal) the
    population of every sublevel. The table of the transitions stands under the scheme with the Rabi frequency and the detuning of every
    drawn transition (core.level_scheme.compact_table). The other lines of the EOM are not drawn: every transition drawn or listed must have
    the Rabi frequency and the detuning of the model's own couplings of the drawn tones"""
    from core import level_scheme as LS, figures
    P = OP.OpticsProblem(config)
    s = P.settings(np.array(optimum(config)["x"], float))
    S = P.model.S
    drawn = sorted((t for t in s.tones(P.model)[0] if t.name in REFS), key=lambda t: list(REFS).index(t.name))
    lv = LS.levels(S.B_G, S.U_MHz, blocks=P.model.coherent)
    tones = [LS.Tone(t.name, t.f_MHz, {t.q: 1.0}, t.rabi0_MHz, REFS[t.name]) for t in drawn]
    mod = s.modulators(P.model)
    settings = dict(eom_MHz=mod["eom_MHz"], beta=mod["beta"], aom_MHz=s.aom_MHz, R=s.R, split=True)
    if mod["second_beta"] > 0:
        settings.update(second_MHz=mod["second_tone_MHz"], second_beta=mod["second_beta"])
    populations = None if internal is None else figures.scheme_populations(P, s, internal)
    fig, dr = LS.figure(lv, tones, S.B_G, S.U_MHz, sidebands=True, populations=populations, settings=settings,
                        pop_label="the population of each sublevel after 10 ms at the optimum", separate_table=True)
    model = {(j, g, e): (abs(Om) / d1.TWO_PI, D / d1.TWO_PI) for j, g, e, Om, D in P.model.couplings(drawn)}
    shown = {(a.tone, (a.g.F, a.g.m), (a.e.F, a.e.m)): (a.rabi, a.detuning) for a in dr.arrows + dr.outside}
    if set(shown) != set(model) or any(abs(shown[k][0] - model[k][0]) > 1e-9 * model[k][0] or abs(shown[k][1] - model[k][1]) > 1e-9
                                       for k in model):
        raise AssertionError("the level scheme does not show the couplings of the model at these settings")
    return fig, dr


def scheme_figure(config=SCHEME_CONFIG):
    """Fig. 1: the level scheme at the optimum of the present optics with the dark-state pump, with the populations after 10 ms"""
    from core import figures
    internal = _read(target(config, "times"))["internal_10ms"]
    fig, dr = scheme_drawing(config, internal)
    figures.save(fig, IMAGES, "optics_scheme", [os.path.join(OUT, config, "optimum.json"), target(config, "times"), SUMMARY],
                 scheme_drawing=dr)


# images/optics.json -------------------------------------------------------------------------------------------------------------------------
GROUND = ["1,-1", "1,+0", "1,+1", "2,-2", "2,-1", "2,+0", "2,+1", "2,+2"]


def _n(config, unit):
    r = _read(target(config, unit))
    if r.get("refused"):
        raise ValueError("%s %s was refused: %s" % (config, unit, r["refused"]))
    return r["n_10ms"]


def collect():
    """images/optics.json from the searches, the restarts and the evaluations of the four configurations: every number of docs/OPTICS.md
    and of its figures. It refuses an evaluation missing or refused, an evaluation made at other coordinates than the optimum (the start
    of the search for the unit start) or for another search (its x and search_n_10ms), a check or a start that does not give the search's <n> to AGREE, and a pump that is not the
    tone that empties |1,0>"""
    G = d1.GAMMA / d1.TWO_PI
    out = dict(gamma_MHz=G, configs={}, names=NAMES, control_of=OP.CONTROL_OF, agree=AGREE, extinction_dB=EXTINCTION_DB,
               chapter7=dict(n_10ms=OP.chapter7_optimum()[1], x=OP.chapter7_optimum()[0]), floor=OP.FLOOR, floor_more=FLOOR_MORE,
               orders=OP.ORDERS, orders_more=ORDERS_MORE, raman_max=OP.RAMAN_MAX, secular_min_MHz=d1.SECULAR_MIN_MHZ, search_workers=WORKERS_SEARCH, shift_MHz=OP.SHIFT_MHZ, b0=OP.B0, r_split_max=OP.R_SPLIT_MAX,
               clock_field_G=float(parameters.CLOCK_FIELD_G), ground_hfs_MHz=constants.GROUND_HFS_MHZ,
               excited_hfs_MHz=constants.EXCITED_HFS_MHZ)
    if abs(FIELDS_G[-1] - parameters.CLOCK_FIELD_G) > 5e-3:
        raise ValueError("the last field of FIELDS_G is not the clock field %.4f G" % parameters.CLOCK_FIELD_G)
    for config in OP.CONFIGS:
        missing = [u for u in units(config) if not os.path.exists(target(config, u))]
        if missing:
            raise FileNotFoundError("%s: evaluations missing: %s" % (config, ", ".join(missing)))
        opt, restart = optimum(config), _read(os.path.join(OUT, config, "restart.json"))
        at = lambda u: opt["start"] if u == "start" else opt["x"]          # the unit start evaluates the start of the search
        stale = [u for u in units(config) if not np.allclose(_read(target(config, u))["x"], at(u), rtol=1e-12, atol=1e-12)
                 or abs(_read(target(config, u))["search_n_10ms"] / opt["search"]["n_10ms"] - 1) > 1e-12]
        if stale:
            raise ValueError("%s: evaluations of another optimum, to be computed again: %s" % (config, ", ".join(stale)))
        check, start, t = _read(target(config, "check")), _read(target(config, "start")), _read(target(config, "times"))
        if (abs(check["n_10ms"] / opt["search"]["n_10ms"] - 1) > AGREE or abs(start["n_10ms"] / start["path_n_10ms"] - 1) > AGREE
                or abs(_n(config, "frozen:opt") / check["n_10ms"] - 1) > AGREE):
            raise ValueError("%s: the evaluation does not give the search's <n> to %g" % (config, AGREE))
        st = opt["settings"]
        rates = _read(target(config, "rates"))
        c = dict(x=opt["x"], n_10ms=check["n_10ms"], lost_10ms=check["lost_10ms"], start_n_10ms=start["n_10ms"], n_ss=t["n_ss"],
                 times_us=t["times_us"], n_t=t["n_t"],
                 by_sublevel=t["by_sublevel"], ss_by_sublevel=t["ss_by_sublevel"], lost_times=t["lost_10ms"],
                 settings={k: st[k] for k in ("Delta_MHz", "ratio", "delta_eff_kHz", "aom_MHz", "R", "B_G", "Omega_c_MHz", "Omega_p_MHz")},
                 optics=rates["optics"], tones=rates["tones"], eit_limit=(G / (4 * st["Delta_MHz"])) ** 2,
                 search={k: opt["search"][k] for k in ("iterations", "evaluations", "seconds", "converged")},
                 restart={k: restart[k] for k in ("x", "n_10ms", "search_n_10ms", "moved_coordinates", "ends_where_it_began")},
                 frozen=[[float(B), _n(config, "frozen:%g" % B)] for B in FIELDS_G],
                 recal=[[float(B), _n(config, "recal:%g" % B)] for B in FIELDS_G],
                 recal_high=[[float(B), _read(target(config, "recal:%g" % B)).get("n_10ms")] for B in HIGH_FIELDS_G],
                 refused_high=[float(B) for B in HIGH_FIELDS_G if _read(target(config, "recal:%g" % B)).get("refused")],
                 frozen_opt=_n(config, "frozen:opt"), rf={"%g" % E: _n(config, "rf:%g" % E) for E in RF_ERRORS},
                 orders=_n(config, "orders"), pairs=check["pairs"])
        x = _read(target(config, "extinction"))
        c["extinction"] = dict(n_10ms=x["n_10ms"], pairs_above=x["impurity_pairs_above"], strongest=x["pairs"]["near"][:3],
                               rates_per_s=x["impurity_rates_per_s"])
        c["rates"] = {g: rates["rates_per_s"][g] for g in ("1,-1", "1,+0", "1,+1", "2,-2")}
        if config in OP.PUMPED_CONFIGS:
            c["pump_on_1m1_per_s"], c["pump_on_1_0_per_s"] = rates["pump_on_1m1_per_s"], rates["pump_on_1_0_per_s"]
            rest = {g: max(v for k, v in rates["rates_per_s"][g].items() if k != "dark-state pump") for g in ("1,+0",)}
            if not rates["rates_per_s"]["1,+0"]["dark-state pump"] > 10 * rest["1,+0"]:
                raise ValueError("%s: the pump is not the tone that empties |1,0>" % config)
            c["zero_pump"] = _n(config, "zero_pump")
            c["pump_rabi0_MHz"] = 10 ** opt["x"][7]
            P = OP.OpticsProblem(config)
            s, tones, _, _ = nominal(P, opt["x"])
            j = [t.name for t in tones].index("dark-state pump")
            c["pump_line_MHz"] = tones[j].f_MHz
            # the second drive against Eq. (1) of the page, f2 = (omega_hfs - omega'_hfs) / 2 pi - Delta: the pump and the control are
            # tuned on their transitions in the field and the trap light, which move it by the field alone and by the trap light alone
            moved = lambda B, U: (d1.Structure(B, U).transition_MHz(*OP.PUMPED) - d1.Structure(B, U).transition_MHz(d1.G2, d1.E0)
                                  - d1.Structure().transition_MHz(*OP.PUMPED) + d1.Structure().transition_MHz(d1.G2, d1.E0))
            c["f2_field_kHz"], c["f2_trap_kHz"] = 1e3 * moved(st["B_G"], 0.0), 1e3 * moved(0.0, P.U_MHz)
            c["pump_rabi_MHz"] = [abs(Om) / d1.TWO_PI for jj, g, e, Om, D in P.model.couplings(tones)
                                  if jj == j and tuple(g) == OP.PUMPED[0] and tuple(e) == OP.PUMPED[1]][0]
            c["pump_power"] = {"%g" % E: _n(config, "pump_power:%g" % E) for E in PUMP_POWER_ERRORS}
            c["pump_freq"] = {"%g" % D: _n(config, "pump_freq:%g" % D) for D in PUMP_DETUNINGS_MHZ}
        out["configs"][config] = c
    _write(SUMMARY, out)
    return out


# the figures of the results -----------------------------------------------------------------------------------------------------------------
PANELS = (("present", "present_pump", "one EOM"), ("split", "split_pump", "split beams"))
WITH, WITHOUT = dict(lw=1.2, ls="-"), dict(lw=1.0, ls=None)            # with the pump and without it (the dashes of core.style)
SHOWN_SHARE = 0.02                       # Fig. 2c names a sublevel that carries this share of the stationary <n> in one configuration


def _sources():
    return [SUMMARY] + [os.path.join(OUT, c, "optimum.json") for c in OP.CONFIGS]


def time_figure(out):
    """Fig. 2: (a, b) <n>(t) at the optimum of each configuration, with the pump (solid) and without it (dashed), the stationary values
    dotted; (c) the stationary <n> of each configuration as the sum over the ground sublevels of their population times the <n> of their
    atoms, in the colors of the sublevels of core.figures, with the EIT limit (Gamma/4 Delta)^2 of each optimum"""
    import matplotlib
    from matplotlib.lines import Line2D
    from core import style, figures
    ME = style.COLOR["master equation"]
    fig, axs = style.figure("two", 7.4, ncols=3)
    for ax, (x0, w) in zip(axs, ((0.07, 0.25), (0.39, 0.25), (0.775, 0.215))):     # the names of panel (c) need the wider gap
        ax.set_position((x0, 0.165, w, 0.585))
    lo = min(min(out["configs"][c]["n_t"]) for c in OP.CONFIGS)
    for ax, (bare, pumped, title), letter in zip(axs[:2], PANELS, "ab"):
        for c, kw in ((pumped, WITH), (bare, dict(WITHOUT, ls=style.DASHED))):
            r = out["configs"][c]
            ax.plot(np.array(r["times_us"]) * 1e-3, r["n_t"], color=ME, **kw)
            ax.axhline(r["n_ss"], color=ME, lw=0.8, ls=style.DOTTED)
        ax.set(yscale="log", xlim=(0, 10), ylim=(0.5 * lo, 3.0), xticks=range(0, 11, 2), xlabel="time (ms)", ylabel="⟨n⟩")
        ax.text(0.96, 0.95, title, transform=ax.transAxes, ha="right", va="top", fontsize=style.LABEL_PT)
        style.panel(ax, letter)
    ax = axs[2]
    rows = list(OP.CONFIGS)
    colors = {"%d,%+d" % k: (label, color) for k, label, color in figures.SUBLEVEL_COLORS}
    share = lambda r, g: (r["ss_by_sublevel"][g]["pop"] * r["ss_by_sublevel"][g]["n"]
                          if g in r["ss_by_sublevel"] and r["ss_by_sublevel"][g]["n"] is not None else 0.0)
    shown = [g for g in GROUND if any(share(out["configs"][c], g) > SHOWN_SHARE * out["configs"][c]["n_ss"] for c in rows)]
    for i, c in enumerate(rows):
        r = out["configs"][c]
        parts = [(colors[g][1], share(r, g)) for g in shown] + [(style.LIGHT, sum(share(r, g) for g in GROUND if g not in shown))]
        left = 0.0
        for color, w in parts:
            ax.barh(i, 1e3 * w, left=left, height=0.62, color=color, edgecolor="white", lw=0.4)
            left += 1e3 * w
        ax.plot([r["eit_limit"] * 1e3] * 2, [i - 0.42, i + 0.42], color=ME, lw=1.2)
    ax.set(yticks=range(len(rows)), yticklabels=["one EOM", "one EOM,\nwith pump", "split beams", "split beams,\nwith pump"],
           ylim=(len(rows) - 0.5, -0.5), xlabel="stationary ⟨n⟩ (10$^{-3}$)", ylabel="configuration", xlim=(0, None))
    style.panel(ax, "c")
    handles = [Line2D([], [], color=ME, **WITH), Line2D([], [], color=ME, lw=1.0, ls=style.DASHED),
               Line2D([], [], color=ME, lw=0.8, ls=style.DOTTED), Line2D([], [], color=ME, lw=0, marker="|", ms=8, mew=1.2)]
    labels = ["with the dark-state pump", "without it", "stationary", "(c) EIT limit (Γ/4Δ)²"]
    handles += [matplotlib.patches.Patch(color=colors[g][1]) for g in shown] + [matplotlib.patches.Patch(color=style.LIGHT)]
    labels += ["(c) %s" % colors[g][0] for g in shown] + ["(c) the other sublevels"]
    fig.legend(handles, labels, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.0), handlelength=2.0, columnspacing=1.0)
    figures.save(fig, IMAGES, "optics_time", _sources())


def field_figure(out):
    """Fig. 3: <n> after 10 ms against the axial field at the optimum of each configuration, (a) the present optics and (b) the split
    optics, with the pump (solid) and without it (dashed); filled circles with the laboratory frequencies and powers of the optimum held,
    open squares with the settings recalibrated at each field, both through the optimum at its own field. The optimum's field and the clock
    field are marked"""
    from matplotlib.lines import Line2D
    from core import style, figures
    colors = {True: style.OKABE_ITO["blue"], False: style.OKABE_ITO["vermilion"]}       # with the pump and without it
    fig, axs = style.figure("two", 7.0, ncols=2)
    fig.subplots_adjust(left=0.08, right=0.98, bottom=0.17, top=0.79, wspace=0.28)
    B_opt = out["configs"]["present"]["settings"]["B_G"]
    if any(abs(out["configs"][c]["settings"]["B_G"] - B_opt) > 1e-9 for c in OP.CONFIGS):
        raise ValueError("Fig. 3 marks one field of the optima, and the optima lie at different fields")
    high = lambda r: [[B, v] for B, v in r.get("recal_high", []) if v is not None]
    allv = [v for c in OP.CONFIGS for k in ("frozen", "recal") for _, v in out["configs"][c][k]]
    allv += [v for c in OP.CONFIGS for _, v in high(out["configs"][c])]
    for ax, (bare, pumped, title), letter in zip(axs, PANELS, "ab"):
        for c, ls, pump in ((pumped, "-", True), (bare, style.DASHED, False)):
            r = out["configs"][c]
            at_opt = [[B_opt, r["frozen_opt"]]]               # at the optimum's own field both are the optimum
            f, q = (np.array(sorted(r[k] + at_opt)) for k in ("frozen", "recal"))
            q = np.array(sorted(q.tolist() + high(r)))
            ax.plot(f[:, 0], f[:, 1], color=colors[pump], lw=1.0, ls=ls, marker="o", ms=2.6)
            ax.plot(q[:, 0], q[:, 1], color=colors[pump], lw=0.8, ls=ls, marker="s", ms=2.6, mfc="white")
        ax.axvline(B_opt, color=style.LIGHT, lw=0.8, zorder=0)
        ax.axvline(out["clock_field_G"], color=style.LIGHT, lw=0.8, ls=style.DOTTED, zorder=0)
        ax.set(xscale="log", yscale="log", xlabel="axial field B (G)", ylabel="⟨n⟩ after 10 ms", xlim=(8e-4, 120.0),
               ylim=(0.6 * min(allv), 1.8 * max(allv)))
        ax.text(0.04, 0.95, title, transform=ax.transAxes, ha="left", va="top", fontsize=style.LABEL_PT)
        style.panel(ax, letter)
    gray = style.MUTED
    handles = [Line2D([], [], color=colors[True], lw=1.0), Line2D([], [], color=colors[False], lw=1.0, ls=style.DASHED),
               Line2D([], [], color=gray, lw=1.0, marker="o", ms=2.6, ls="none"), Line2D([], [], color=gray, marker="s", ms=2.6, mfc="white", ls="none"),
               Line2D([], [], color=style.LIGHT, lw=0.8), Line2D([], [], color=style.LIGHT, lw=0.8, ls=style.DOTTED)]
    labels = ["with the dark-state pump", "without it", "tones held at the optimum, the pump on its transition", "tones placed anew at each field",
              "field of the optima, %.4f G" % B_opt, "clock field, %.2f G" % out["clock_field_G"]]
    fig.legend(handles, labels, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.0), handlelength=2.0, columnspacing=1.0)
    figures.save(fig, IMAGES, "optics_field", _sources())


def rates_figure(out, config=SCHEME_CONFIG):
    """the rate at which each tone excites the three sublevels of F = 1 at the optimum of config, through the couplings that the master equation eliminates; the lines of the EOM
    that carry no tone of the cooling are summed"""
    from core import style, figures
    rates = out["configs"][config]["rates"]
    named = ("dark-state pump", "control", "probe", "F = 1 repumper", "F = 2 repumper")
    rows = [(t, {g: rates[g].get(t, 0.0) for g in rates}) for t in named] + [("other lines of the EOM", {g: sum(v for k, v in rates[g].items() if k not in named) for g in rates})]
    looks = {"%d,%+d" % k: color for k, _, color in figures.SUBLEVEL_COLORS}
    fig, ax = style.figure("one", 5.6)
    fig.subplots_adjust(left=0.36, right=0.965, bottom=0.20, top=0.86)
    for g, marker, name, up in (("1,-1", "o", "|1,−1⟩", -0.2), ("1,+0", "s", "|1,0⟩", 0.0), ("1,+1", "D", "|1,+1⟩", 0.2)):
        shown = [(r[g], y + up) for y, (_, r) in enumerate(rows) if r[g] >= 0.02]
        ax.plot([x for x, _ in shown], [y for _, y in shown], ls="none", marker=marker, mfc=looks[g] if marker != "s" else "white", mec=looks[g], ms=4.6, label=name, zorder=3)
    figures.row_names(ax, range(len(rows)), [t for t, _ in rows])
    for y in range(1, len(rows)):
        ax.axhline(y - 0.5, color=style.LIGHT, lw=0.5, zorder=0)
    ax.set(xscale="log", xlim=(0.02, 3e4), ylim=(len(rows) - 0.4, -0.6), xlabel="excitation rate (s⁻¹)")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.66, 1.0), ncol=3, fontsize=style.TEXT_MIN_PT, handlelength=1.0, columnspacing=1.4)
    figures.save(fig, IMAGES, "optics_rates", _sources())


LABELS = {"present": "one EOM", "present_pump": "one EOM, with the pump", "split": "split beams", "split_pump": "split beams, with the pump"}
LOOKS = {"present": ("o", (0, (4.0, 2.0)), False), "present_pump": ("o", "-", True), "split": ("s", (0, (4.0, 2.0)), False), "split_pump": ("s", "-", True)}   # core.style.DASHED


def tolerance_figure(out):
    """the change of <n> after 10 ms when one setting of an optimum changes and the others are held: (a) the radio-frequency power of the EOM, (b) the power of the pump and (c) its
    frequency"""
    from core import style, figures
    colors = {True: style.OKABE_ITO["blue"], False: style.OKABE_ITO["vermilion"]}
    fig, axs = style.figure("two", 6.2, ncols=3)
    fig.subplots_adjust(left=0.075, right=0.985, bottom=0.19, top=0.80, wspace=0.34)
    for ax, key, scale, label, letter in zip(axs, ("rf", "pump_power", "pump_freq"), (100, 100, 1), ("change of the RF power (%)", "change of the pump power (%)", "shift of the pump (MHz)"), "abc"):
        for c in OP.CONFIGS:
            r = out["configs"][c]
            if key not in r:
                continue
            marker, ls, pump = LOOKS[c]
            q = np.array(sorted([(scale * float(E), 100 * (v / r["n_10ms"] - 1)) for E, v in r[key].items() if v is not None] + [(0.0, 0.0)]))
            ax.plot(q[:, 0], q[:, 1], color=colors[pump], lw=1.0, ls=ls, marker=marker, ms=3.4, mfc="white" if marker == "s" else colors[pump], label=LABELS[c])
        ax.axhline(0, color=style.LIGHT, lw=style.FRAME_PT, zorder=0)
        ax.set(xlabel=label, ylabel="change of ⟨n⟩ (%)")
        style.panel(ax, letter, x=-0.10, y=1.03)
    axs[1].set(ylim=(-0.2, 1.2))
    axs[2].set(ylim=(-0.2, 1.2))
    fig.legend(*axs[0].get_legend_handles_labels(), loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.0), handlelength=2.0, columnspacing=1.4)
    figures.save(fig, IMAGES, "optics_tolerances", _sources())


def purity_figure(out):
    """<n> after 10 ms at the optimum of each configuration with pure tones and with an extinction ratio of extinction_dB in every tone, with the factor between the two"""
    from core import style, figures
    rows = list(OP.CONFIGS)
    fig, ax = style.figure("one", 4.6)
    fig.subplots_adjust(left=0.38, right=0.965, bottom=0.235, top=0.84)
    for y, c in enumerate(rows):
        r = out["configs"][c]
        a, b = r["n_10ms"], r["extinction"]["n_10ms"]
        ax.plot([a, b], [y, y], color=style.LIGHT, lw=2.2, zorder=1)
        ax.plot([a], [y], ls="none", marker="o", mfc=style.INK, mec=style.INK, ms=4.6, zorder=3, label="pure" if y == 0 else None)
        ax.plot([b], [y], ls="none", marker="D", mfc=style.OKABE_ITO["vermilion"], mec=style.OKABE_ITO["vermilion"], ms=4.6, zorder=3, label="%.0f dB" % out["extinction_dB"] if y == 0 else None)
        ax.text(1.25 * b, y, ("× %.1f" if b < 9.95 * a else "× %.0f") % (b / a), ha="left", va="center", fontsize=style.TEXT_MIN_PT)
    figures.row_names(ax, range(len(rows)), [LABELS[c] for c in rows])
    ax.set(xscale="log", xlim=(1e-3, 0.12), ylim=(len(rows) - 0.4, -0.6), xlabel="⟨n⟩ after 10 ms")
    fig.legend(*ax.get_legend_handles_labels(), loc="upper center", bbox_to_anchor=(0.66, 1.0), ncol=2, fontsize=style.TEXT_MIN_PT, handlelength=1.0, columnspacing=1.6)
    figures.save(fig, IMAGES, "optics_purity", _sources())


def draw():
    out = _read(SUMMARY)
    scheme_figure()
    time_figure(out)
    field_figure(out)
    rates_figure(out)
    tolerance_figure(out)
    purity_figure(out)


# the self-test ------------------------------------------------------------------------------------------------------------------------------
def self_test():
    """the tones of each evaluation against their definitions, on passing and failing cases, without any evolution"""
    results = []

    def check(name, ok, detail=""):
        results.append(bool(ok))
        print("%s %s%s" % ("PASS" if ok else "FAIL", name, ": " + detail if detail and not ok else ""), flush=True)

    Tone = d1.Tone
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        _write(os.path.join(d, "u.json"), dict(count=np.int64(3), n=np.float64(0.5), v=np.arange(2)))
        check("a record with numpy numbers is written as plain JSON", _read(os.path.join(d, "u.json")) == dict(count=3, n=0.5, v=[0, 1]))
    x7, n7 = OP.chapter7_optimum()
    check("the searches start at chapter 7's optimum", len(x7) == 7 and abs(n7 - 5.1727e-3) < 1e-7)
    for config in OP.CONFIGS:
        P = OP.OpticsProblem(config)
        x = np.array(optimum(config)["x"], float) if os.path.exists(os.path.join(OUT, config, "optimum.json")) else np.array(
            OP.start_of(config), float)
        s, tones, probe, control = nominal(P, x)
        check("%s: the control first and the probe second" % config,
              (probe, control) == (1, 0) and tones[0].name == "control" and tones[1].name == "probe")
        model, t2, _, _, _ = unit_tones(config, P, x, "frozen:opt")
        diff = OP.same_tones(tones, t2)
        check("%s: held at the optimum's field, the tones are the optimum's" % config, diff is None and model is P.model, str(diff))
        pumps = [t for t in tones if t.name == "dark-state pump"]
        check("%s: a dark-state pump only with the pump, sigma- and forward on |1,0> -> |1',-1>" % config,
              (len(pumps) == 1) == (config in OP.PUMPED_CONFIGS) and all(
                  t.q == -1 and t.direction == 1 and abs(t.f_MHz - P.model.S.transition_MHz(*OP.PUMPED)) < 1e-9 for t in pumps))
        if config in OP.SPLIT_CONFIGS:
            t0, _, _ = OP.split_variant(s, tones, 0.0)
            check("%s: the EOM rebuilt at E = 0 gives the optimum's tones" % config, OP.same_tones(tones, t0) is None)
            bad = [Tone(t.name, t.f_MHz, t.q, t.direction, t.rabi0_MHz * (1 + 1e-6)) if t.name == "backward -1" else t for t in t0]
            check("%s: failing case, a line of the EOM 1e-6 too strong is told apart" % config, OP.same_tones(tones, bad) is not None)
            t1, _, _ = OP.split_variant(s, tones, 0.1)
            carrier = [t for t in t1 if t.name == "backward +0"]
            rp = tones[1].rabi0_MHz
            check("%s: 10 %% more RF power brings back the carrier at J0(B0 1.1^1/2) on the probe's scale" % config,
                  len(carrier) == 1 and abs(carrier[0].rabi0_MHz - rp / jv(1, OP.B0) * abs(jv(0, OP.B0 * np.sqrt(1.1)))) < 1e-12
                  and abs(t1[1].rabi0_MHz / rp - jv(1, OP.B0 * np.sqrt(1.1)) / jv(1, OP.B0)) < 1e-12)
            t5, _, _ = OP.split_variant(s, tones, orders=ORDERS_MORE)
            check("%s: orders |n| <= 5 add four lines to the EOM" % config, len(t5) == len(tones) + 4, "%d and %d" % (len(t5), len(tones)))
        else:
            f_pump = OP.pump_frequency(P.model, s)
            t0, _, _ = OP.two_tone_variant(s, tones, f_pump)
            check("%s: the EOM's two tones rebuilt at zero error give the optimum's tones" % config, OP.same_tones(tones, t0) is None)
            bad, _, _ = OP.two_tone_variant(s, tones, f_pump + 1e-6)
            check("%s: failing case, the pump 1 Hz off is told apart" % config, config == "present" or OP.same_tones(tones, bad) is not None)
            te, _, _ = OP.two_tone_variant(s, tones, f_pump, E1=1e-12, E2=1e-12)
            check("%s: an RF error of 1e-12 rebuilds the control and the probe to 1e-9" % config,
                  abs(te[0].rabi0_MHz / tones[0].rabi0_MHz - 1) < 1e-9 and abs(te[1].rabi0_MHz / tones[1].rabi0_MHz - 1) < 1e-9)
            tf, _, _ = OP.two_tone_variant(s, tones, f_pump, floor=FLOOR_MORE)
            check("%s: a floor of 1e-4 keeps more lines" % config, len(tf) > len(tones), "%d and %d" % (len(tf), len(tones)))
            m = s.modulators(P.model)
            check("%s: the four tones are the lines (0,0), (1,0) forward and (0,0), (1,0) backward of the EOM" % config,
                  [t.name for t in tones[:2]] == ["control", "probe"] and "F = 1 repumper" in [t.name for t in tones]
                  and "F = 2 repumper" in [t.name for t in tones] and abs(m["carrier_depletion"] - jv(0, m["second_beta"]) ** 2) < 1e-15)
        if config in OP.PUMPED_CONFIGS:
            z = P.zero_pump(x)
            tz = z.tones(P.model)[0]
            control_tones = OP.OpticsProblem(OP.CONTROL_OF[config]).settings(x[:7]).tones(P.model)[0]
            check("%s: the pump at zero gives the tones of its matched control at the same seven coordinates" % config,
                  OP.same_tones(tz, control_tones) is None, str(OP.same_tones(tz, control_tones)))
            _, tp, _, _, _ = unit_tones(config, P, x, "pump_freq:0.3")
            pump = [t for t in tp if t.name == "dark-state pump"][0]
            check("%s: the pump moved by 0.3 MHz sits 0.3 MHz above its transition" % config,
                  abs(pump.f_MHz - OP.pump_frequency(P.model, s) - 0.3) < 1e-9)
            lv = OP.pump_rates_by_level(P.model, tones, probe, control, (1, -1), "dark-state pump")
            check("%s: the pump reaches |1,-1> through F' = 2 alone (no |1',-2>)" % config, set(lv) == {2} and lv[2] > 0)
            lv0 = OP.pump_rates_by_level(P.model, tones, probe, control, (1, 0), "dark-state pump")
            check("%s: the pump empties |1,0> through F' = 1 far faster than it leaks |1,-1>" % config, lv0.get(1, 0.0) > 100 * lv[2])
        tx = OP.with_extinction(tones, EXTINCTION_DB)
        imp = [t for t in tx if t.name == "control impurity"][0]
        check("%s: the extinction doubles the tones, the control's impurity sigma+ at 10 dB" % config,
              len(tx) == 2 * len(tones) and imp.q == -tones[0].q and abs(imp.rabi0_MHz ** 2 / tones[0].rabi0_MHz ** 2 - 0.1) < 1e-12)
    print("%d of %d checks pass" % (sum(results), len(results)), flush=True)
    return 0 if all(results) else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--search", choices=OP.CONFIGS)
    ap.add_argument("--restart", choices=OP.CONFIGS)
    ap.add_argument("--evaluate", nargs="*", choices=OP.CONFIGS)
    ap.add_argument("--units", help="only these evaluations, separated by commas")
    ap.add_argument("--collect", action="store_true")
    ap.add_argument("--draw", action="store_true")
    ap.add_argument("--summary", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    if a.search:
        return search(a.search)
    if a.restart:
        return search(a.restart, restart=True)
    if a.evaluate is not None:
        return evaluate(a.evaluate or list(OP.CONFIGS), a.units.split(",") if a.units else None)
    if a.summary:
        summary()
        return 0
    if a.collect:
        collect()
        draw()
        return 0
    if a.draw:
        draw()
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
