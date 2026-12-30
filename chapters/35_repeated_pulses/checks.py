"""The checks of chapter 35: one cycle of the train on atoms at rest against the single pulses of core.raman, the levels that the train counts, the measurements against the true values, and the pages and
figures (core.chapter.refinement).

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
from core import chapter, raman as RA, raman_cooling as RC, shelving as SH          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402

d = plots.load(*plots.FILES)
T, M, APART_us = SH.Train(), 1500, 60.0                         # the time of the light between two pulses in this test, which leaves no coherence even where the light is off resonance
radii, levels, p, eta = RA.sites()
for r in (3.0, 9.0):
    i = int(np.argmin(np.abs(radii - r)))

    class Rest:
        pos, vel, levels = np.tile([radii[i], 0.0], (M, 1)), np.zeros((M, 2)), np.full(M, 1)
        __len__ = lambda self: M
    core = RC.Core(3.23, [RC.Pump(2, 3, T.shelve_from_axis_MHz, 1, 1, T.shelve_MHz)], [RC.Pulse(q, T.rabi_kHz, T.duration_us) for q in T.deltas_kHz], levels=10, nodes=128)
    force, RC.OB.acceleration = RC.OB.acceleration, lambda pos, s: np.zeros_like(pos)
    try:
        away = RC.follow(core, [s for k in range(3) for s in (("pulse", k), ("pump", APART_us))], Rest(), [3 * (T.duration_us + APART_us)], 7)["upper"][0]
    finally:
        RC.OB.acceleration = force
    A = 2e-3 * np.pi * T.rabi_kHz * 0.42 * T.duration_us
    stay = np.prod([1 - RA.finite_pulse(levels[i], eta[i], p[i], np.eye(RA.PULSE_LEVELS)[1][:len(levels[i])], A, [-q], tau_us=T.duration_us)[0] for q in T.deltas_kHz])
    s = np.sqrt(stay * (1 - stay) / M)
    report("one cycle on atoms at rest at %.0f um counts those in n = 1 as the single pulses do" % r, abs(away.mean() - (1 - stay)) < 3.5 * s + 0.01, "%.3f and %.3f, +- %.3f" % (away.mean(), 1 - stay, s))
q = d["train"]
k = q["cycles"].index(plots.READ)
report("the train counts at least 90 percent of every excited level and less than 0.2 percent of the ground level", min(r["cycles"][k] for r in q["levels"][1:]) > 0.90 and q["levels"][0]["cycles"][k] < 0.002,
       ", ".join("n = %d: %.4f" % (r["level"], r["cycles"][k]) for r in q["levels"]))
report("without the mixing of the excited sublevels by the lattice the train counts at least 98 percent", min(r["cycles"][k] for r in q["unmixed"]) > 0.98, ", ".join("%.4f" % r["cycles"][k] for r in q["unmixed"]))
report("on the carrier the train counts the atoms in n = 0 and in n = 1 alike and as many as those above the ground level on the red sidebands, within 0.04", np.ptp([r["cycles"][k] for r in q["carrier"] + q["levels"][1:]]) < 0.04,
       ", ".join("%.4f" % r["cycles"][k] for r in q["carrier"] + q["levels"][1:]))
c = {n: r["cases"] for n, r in d["trials"]["clouds"].items()}
report("the ratio of <n> to the reading spreads less for the train than for the sideband ratio", all(r["train, n"]["spread"] / r["train, n"]["median"] < r["spectrum, n"]["spread"] / r["spectrum, n"]["median"] for r in c.values()),
       ", ".join("%s %.2f and %.2f" % (n, r["train, n"]["spread"] / r["train, n"]["median"], r["spectrum, n"]["spread"] / r["spectrum, n"]["median"]) for n, r in c.items()))
inside = [a["inside"] for r in c.values() for a in r["train, n"]["atoms"]]
report("between 50 and 90 percent of the simulated measurements hold the true <n>", 0.5 < min(inside) and max(inside) < 0.9, "from %.2f to %.2f" % (min(inside), max(inside)))
chapter.refinement(HERE, plots.page_content())
finish()
