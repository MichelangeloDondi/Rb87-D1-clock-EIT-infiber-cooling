"""The checks of chapter 23, on the results that exist: the cross section against its limits and the published resonance, the collisions of the trajectories against their mean rate and
energy, the slopes of <n> against the response to one collision, the probe behind a cloud against a march through its atoms, the clouds with one atom in a site against the chapters before,
and the pages and figures (core.chapter.refinement).

    python checks.py
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
from core import chapter, collisions as CO, constants as C, optimize as O          # noqa: E402
from core.checks import report, finish                        # noqa: E402
import run                                                    # noqa: E402
import plots                                                  # noqa: E402

d, ref = plots.load("clouds", "response", "probe", "long"), 8 * np.pi * (CO.LENGTH_A0 * C.A0 * 1e6) ** 2
report("at low energy the cross section is 8 pi a^2", abs(CO.cross_section_um2(2.0) / ref - 1) < 0.03, "%.3f of it at 2 uK" % (CO.cross_section_um2(2.0) / ref))
E = CO.ENERGIES_UK
top = np.argmax(np.where(E > 150, CO.table()[0], 0))
report("the d wave has a resonance between 250 and 350 uK, with about four times this cross section", 250 <= E[top] <= 350 and 3.5 < CO.table()[0][top] / ref < 4.5,
       "%.0f uK and %.1f times" % (E[top], CO.table()[0][top] / ref))
other = CO.core_radius(18.15, 18.25)
report("another core with the same scattering length gives the same phase shifts", max(abs(a - b) for e in (100.0, 250.0, 400.0) for a, b in zip(CO.phase_shifts(e)[:2], CO.phase_shifts(e, other)[:2])) < 0.12)
rate, heat = plots.trajectory_test(100.0)
report("the trajectories collide at the mean rate of Eq. (23.2) and gain the mean energy", abs(rate - 1) < 0.08 and abs(heat - 1) < 0.10, "%.3f and %.3f of them" % (rate, heat))
if "response" in d:
    ratio = {n: plots.response_slope(q) / plots.slope(d["clouds"]["clouds"][n]) for n, q in d["response"]["clouds"].items()}
    report("the response to one collision gives the slopes of <n> by Eq. (23.3)", max(abs(r - 1) for r in ratio.values()) < 0.35, ", ".join("%s %.2f" % q for q in ratio.items()))
if "probe" in d:
    t = np.linspace(0.0, 10.0, 4001)
    G, flux, atoms, slices = plots.scattered(d, "D2 stretched"), plots.tone("D2 stretched")[1], 1e5, 400
    f = np.ones(len(t))
    for _ in range(slices):                                    # Eq. (A4), one slice of the cloud after the other
        tau = np.concatenate([[0.0], np.cumsum(0.5 * (f[1:] + f[:-1]) * np.diff(t))])
        f = f - np.gradient(G(tau), t) * atoms / slices / flux
    march, closed = np.interp((0.3, 1.0, 5.0), t, f), plots.behind(d, "D2 stretched", atoms, np.array([0.3, 1.0, 5.0]))[1]
    report("a march through the cloud gives the power of the probe of Eq. (23.4)", np.abs(march - closed).max() < 0.03, ", ".join("%.3f and %.3f" % q for q in zip(march, closed)))
for name, rows in d["clouds"]["clouds"].items():
    b, q = plots.before()[name], rows[0]
    report("%s: with one atom in a site the cloud agrees with that of its chapter within three standard errors" % plots.NAMES[name],
           abs(q["n_window"] - b["n_window"]) < 3 * np.hypot(q["sem_window"], b["sem_window"]), "%.4f and %.4f" % (q["n_window"], b["n_window"]))
held = {r["partners"]: (r["held"], r["held_sem"]) for r in O.load(os.path.join(os.path.dirname(HERE), "14_polarization", "results"), "occupied.json")["rows"] if r["name"] == run.FEW}
gap = [abs(r["n_window"] - held[r["partners"]][0]) / np.hypot(r["sem_window"], held[r["partners"]][1]) for r in O.load(plots.RESULTS, "few.json")["rows"]]
report("clouds with few and with many partners agree with those of chapter 14, whose random numbers differ, within three standard errors", max(gap) < 3, ", ".join("%.1f" % g for g in gap))
chapter.refinement(HERE, plots.page_content())
finish()
