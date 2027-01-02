"""The checks of chapter 37, on the results that exist: the conditions of both methods, the order of the two methods, the heating by the noise of the lattice against its closed form, the pulses after EIT cooling
against the pulses alone, and the pages and figures (core.chapter.refinement).

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np                                            # noqa: E402
from core import chapter, free as F, raman_cooling as RC, raman_schemes as RS          # noqa: E402
from core.checks import finish, report                        # noqa: E402
from core.level_rates import Estimate                         # noqa: E402
import plots                                                  # noqa: E402

d = plots.load()
t = plots.table(d)
every = [(s, dB, mG) for s in plots.STARTS for dB in plots.PURITIES for mG in plots.SCATTERS]
missing = [(n, c) for n in ("end", "m = 0", "D2 clock") for c in every if c not in t[n]]
report("the pulses and the clock pair have a cloud for every condition", not missing, "%d conditions" % len(every) if not missing else str(missing[:4]))
low = {f: np.array([plots.best_of(t, names, c)[1]["n_window"] for c in every]) for f, names in plots.FAMILIES}
report("the best pulses end below the best EIT cloud under every condition", (low["Raman pulses"] < low["EIT cooling"]).all(), "ratios from %.1f to %.1f" % ((low["EIT cooling"] / low["Raman pulses"]).min(), (low["EIT cooling"] / low["Raman pulses"]).max()))
# without light the noise alone heats an atom at rest on the axis: d<n>/dt = shaken (<n> + 1/2), Eq. (A37.1)
x, shaken, time_us = next(r for n, r in t["D2 clock"].items())["x"], 1e-4, 2e3
e = Estimate(F.FreeProblem(F.clock(int(next(c for c in d["light"] if "clock" in c)[-1])), "D2"), x, rest_um=0.0)
for v in (e.cooling, e.back, e.leave, e.heat_in, e.heat_out):
    v[:] = 0.0
e.shaken, e.n0 = shaken, np.array([0.0])
n = float(e.levels((time_us,))[0, 0] @ np.arange(e.levels((time_us,)).shape[2]))
want = 0.5 * (np.exp(shaken * time_us) - 1)
report("the noise of the lattice depth alone heats an atom from n = 0 as its closed form", abs(n / want - 1) < 0.01, "%.4f and %.4f after 2 ms" % (n, want))
e.shaken, e.pushed = 0.0, 1e-4                                     # d<n>/dt = pushed, Eq. (A37.2)
n = float(e.levels((time_us,))[0, 0] @ np.arange(e.levels((time_us,)).shape[2]))
report("the shaking of the lattice alone heats an atom from n = 0 as its closed form", abs(n / (e.pushed * time_us) - 1) < 0.01, "%.4f and %.4f after 2 ms" % (n, e.pushed * time_us))
if "after" in d:
    alone = t["end"]["default", None, 0.0]
    last = [(r["case"], r["eit_us"], r["n"][-1]) for r in d["after"]["rows"]]
    report("2 ms of pulses after EIT cooling end below the EIT cloud at their start", all(r["n"][-1] < 0.5 * r["n"][0] for r in d["after"]["rows"]), ", ".join("%s %g ms: %.4f" % (c, 1e-3 * u, v) for c, u, v in last) + "; pulses alone %.4f" % alone["n_window"])
if "shared" in d and "removal" in d and "collisions" in d:                          # the clouds stand between 7 and 10 ms, before the steady state, and lose the hottest atoms
    v = plots.page_values(d)
    both = {k: (float(v["per_partner_" + k]), float(v["sum_" + k])) for k in ("end", "stretched", "clock")}
    report("the rise of <n> per partner is that of the sum over the levels after a collision within a third", all(0.67 < x / y < 1.33 for x, y in both.values()), ", ".join("%s: %.4f and %.4f" % ((k,) + q) for k, q in both.items()))
single = {}                                                        # the pulses of a further laser and EIT cooling with one EOM, in units of the errors of both: under each single condition and under all of them
for case, _ in plots.CASES:
    if case != "sets":
        eit, pulse = (min(d["methods"][n][case] for n in names if case in d["methods"][n]) for names in plots.SOURCES[2][1:])
        single[case] = (eit[0] - pulse[0]) / np.hypot(eit[1], pulse[1])
report("the pulses of a further laser end lower than EIT cooling with one EOM under each single condition, and within two errors of it under all of them", min(v for k, v in single.items() if k != "all") > 2 and abs(single["all"]) < 2,
       ", ".join("%s %.1f" % q for q in single.items()))
if "released" in d:                                                # the plane lattice, read as its paper reads it
    from core import lattice_eit as LE
    rows, thermal = d["released"]["rows"], (0.07 / 1.07) ** np.arange(22) / 1.07
    again = [LE.released(np.array(r["levels"]))["n"] / r["colder"]["n"] - 1 for r in rows]
    report("the colder part of the velocities of the plane lattice follows from the stored levels, and the reading returns a thermal distribution through a blurred momentum", max(map(abs, again)) < 1e-3 and abs(LE.released(thermal, 1.0)["n"] - 0.07) < 0.005,
           "%d rows, 0.07 read as %.3f" % (len(rows), LE.released(thermal, 1.0)["n"]))
chapter.refinement(HERE, plots.page_content())
finish()
