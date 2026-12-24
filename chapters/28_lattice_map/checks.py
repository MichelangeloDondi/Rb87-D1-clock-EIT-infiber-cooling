"""The checks of chapter 28, on the results that exist: the photons of the lattice, the clouds against their chapters, the lattices of the map, and the pages and figures
(core.chapter.refinement). core/test_lattice_photons.py tests the quantum jumps of these photons.

    python checks.py
"""
import os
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
q = d.get(("lattices", "200/30"))
if q:
    want = set(run.shown())
    report("the map holds every lattice for every cloud", all({(r["wavelength_nm"], r["power_W"]) for r in rows} == want for rows in q["clouds"].values()) and set(q["clouds"]) == set(run.CLOUDS), "%d lattices" % len(want))
    depth = max(abs(r["depth_uK"] / run.depth_uK(r["wavelength_nm"], r["power_W"]) - 1) for rows in q["clouds"].values() for r in rows)
    report("the depth of each lattice follows its power and the polarizability at its wavelength", depth < 1e-9, "%.1e" % depth)
    power = O.load(os.path.join(root, "16_light_powers", "results"), "power.json")["clouds"]
    pair = O.load(os.path.join(root, "17_stretched_pair", "results"), "lattice.json")["pairs"]["D2 along"]
    pairs = [(name, r["power_W"], r["searched"]) for name in ("D2 tone", "D1") for r in power[name]] + [("D2 stretched", r["power_W"], r["searched"]) for r in pair if "searched" in r]
    above = [(plots.best(plots.of(q["clouds"][name], run.STUDY_NM, W))["n_window"], s, name, W) for name, W, s in pairs]
    worst = max(above, key=lambda v: (v[0] - v[1]["n_window"]) / np.hypot(v[1]["sem_window"], 0.05 * v[0]))
    report("at 1064 nm no cloud of the map lies above the searched one of chapters 16 and 17 by more than three standard errors", (worst[0] - worst[1]["n_window"]) / np.hypot(worst[1]["sem_window"], 0.05 * worst[0]) < 3,
           "%s at %g W: %.4f and %.4f" % (worst[2], worst[3], worst[0], worst[1]["n_window"]))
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
