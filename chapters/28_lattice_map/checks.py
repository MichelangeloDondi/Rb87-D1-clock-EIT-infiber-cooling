"""The checks of chapter 28: the photons of the lattice, the clouds against their chapters, the lattices of every scheme, the light searched against the light held, and the pages and figures
(core.chapter.refinement). core/test_lattice_photons.py tests the quantum jumps of these photons.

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
from core import chapter, optimize as O, polarizability as PZ, trap          # noqa: E402
from core.checks import report, finish                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

d = plots.load()
root = os.path.dirname(HERE)
ratio = PZ.scattering(852.0, trap.depth_MHz())[0] / PZ.scattering(1064.0, trap.depth_MHz())[0]
near, far = (abs(1 / nm - 1 / 787.0) for nm in (852.0, 1064.0))
report("at the same depth the photons grow as the inverse of the detuning and as the cube of the frequency, within ten percent", abs(ratio / (far / near * (1064.0 / 852.0) ** 3) - 1) < 0.10, "%.2f" % ratio)
rows22 = {name: O.load(os.path.join(root, "22_trapping_wavelength", "results"), name + ".json")["rows"] for name in ("held", "deeper")}
held = {r["wavelength_nm"]: r["clouds"] for r in rows22["held"] if r["power_W"] == run.STUDY_W}
deeper = {name: c for r in rows22["deeper"] for name, c in r["clouds"].items()}
q = d.get(("photons", "200/30"))
if q:
    for nm, limit in ((1064.0, 3.0), (852.0, 4.0)):                # the clouds of chapter 22 have twice as many radii and half the time step
        pairs = [(plots.best(next(r for r in rows if (r["wavelength_nm"], r["photons"]) == (nm, 0.0))), held[nm][name] if nm == 1064.0 else min(held[nm][name], deeper[name], key=lambda c: c["n_window"]))
                 for name, rows in q["clouds"].items()]
        off = [abs(a["n_window"] - b["n_window"]) / np.hypot(a["sem_window"], b["sem_window"]) for a, b in pairs]
        report("%.0f nm: without the photons of the lattice the four clouds agree with those of chapter 22 within %.0f standard errors" % (nm, limit), max(off) < limit, ", ".join("%.1f" % v for v in off))
rows = {name: O.load(run.RESULTS, name + ".json")["rows"] for name in ("equal", "held", "pulses", "causes")}
near = lambda a, b: abs(a / b - 1) < 0.002                         # two powers that round to the same four digits
short = [name for name in run.CONFIGURATIONS for nm, W in run.lattices_of(name) if not any(r["name"] == name and r["wavelength_nm"] == nm and near(r["power_W"], W) for r in rows["equal"])]
off = max(abs(r["depth_uK"] / run.depth_uK(r["wavelength_nm"], r["power_W"]) - 1) for name in ("equal", "held", "pulses") for r in rows[name])
report("every configuration has its clouds in every lattice of its curves and of its map, at the depth of the power and of the polarizability", not short and off < 1e-9, "%d clouds, depth within %.0e" % (len(rows["equal"]), off))
found = {(r["name"], r["wavelength_nm"], "%.2g" % r["power_W"]): r for r in rows["equal"] + [r for r in rows["pulses"] if not r["held"]]}
pairs = [(r, found[r["name"], r["wavelength_nm"], "%.2g" % r["power_W"]]) for r in rows["held"] + [r for r in rows["pulses"] if r["held"]] if (r["name"], r["wavelength_nm"], "%.2g" % r["power_W"]) in found]
worst = max((b["n_window"] - a["n_window"]) / np.hypot(a["sem_window"], b["sem_window"]) for a, b in pairs)
report("no light searched in a lattice cools worse than the light of the study held there, by three standard errors", worst < 3, "%d pairs, %.1f at most" % (len(pairs), worst))
light = O.load(run.RESULTS, "optima.json")["rows"]
over = [r["n_window"] / light["%s|%g|%g" % (r["name"], r["wavelength_nm"], r["power_W"])]["n"] for r in rows["equal"]]
report("every cloud ends between 0.7 and 3 times the estimate that its search lowered", 0.7 < min(over) and max(over) < 3, "from %.2f to %.2f times" % (min(over), max(over)))
gap = max(abs(r["n"] / light["%s|%g|%g" % (r["name"], run.STUDY_NM, run.STUDY_W)]["n"] - 1) for r in rows["causes"] if r["case"] == "none" and r["name"] in run.CONFIGURATIONS)
report("with neither the axial frequency nor the lines changed the estimate is that of the search", gap < 1e-3, "%.0e" % gap)
q = d.get(("anchors", "200/30"))
if q:
    rise = [r["after"] / r["before"] for rows in q["clouds"].values() for r in rows]
    report("no search ends above its start", max(rise) <= 1, "from %.2f to %.2f times" % (min(rise), max(rise)))
q = d.get(("longer", "200/30"))
if q:
    off = max(plots.late(r["clouds"][0]) for rows in q["clouds"].values() for r in rows)
    report("from 10 to 50 ms no cloud changes its <n> by more than three standard errors", off < 3, "%.1f" % off)
q = d.get(("carried", "200/30"))
if q:
    here, there = plots.of(q["lattices"], run.STUDY_NM, run.STUDY_W), O.load(os.path.join(root, "20_transport", "results"), "cases.json")["rows"][0]
    off = [here[a] / there[b] - 1 for a, b in (("captured", "captured"), ("radial_uK", "T_radial_uK"), ("axial_uK", "T_axial_uK"))]
    report("the lattice of the study brings the atoms of chapter 20 into the core, their number and both temperatures within ten percent", max(map(abs, off)) < 0.10, ", ".join("%+.0f %%" % (100 * v) for v in off))
chapter.refinement(HERE, plots.page_content())
finish()
