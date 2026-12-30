"""The checks of chapter 36, on the results that exist: the time step and the axial levels of the clouds, the estimate of the search, the photons, and the pages and figures (core.chapter.refinement).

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
import config                                                 # noqa: E402
from core import chapter, constants as C, field_noise, parameters as par, raman_cooling as RC, raman_schemes as RS, structure, trap          # noqa: E402
from core.checks import finish, report                        # noqa: E402
import plots                                                  # noqa: E402
import run                                                    # noqa: E402

COUNT = 110

d = plots.load("final", "search")
scheme, start = "one frequency", "default"
x = d["final"]["%s; %s" % (scheme, start)]["x"]
light, pulses, cycle = run.sequence(scheme, x)


def cloud(levels=run.LEVELS[start], step=RC.STEP_US):
    """<n> from 7 to 10 ms and its standard error"""
    before, RC.STEP_US = RC.STEP_US, step
    q = RC.evaluate(RC.Core(par.CLOCK_FIELD_G, light, pulses, levels=levels), cycle, COUNT, run.CAMPAIGN, start, run.TIMES_US, 7)
    RC.STEP_US = before
    return q["n_window"], q["sem_window"]


a, b, c = cloud(), cloud(levels=run.LEVELS[start] + 4), cloud(step=0.5 * RC.STEP_US)
report("more axial levels leave <n> within three standard errors", abs(b[0] - a[0]) < 3 * np.hypot(a[1], b[1]), "%.4f and %.4f, +- %.4f" % (a[0], b[0], np.hypot(a[1], b[1])))
report("half the time step leaves <n> within three standard errors", abs(c[0] - a[0]) < 3 * np.hypot(a[1], c[1]), "%.4f and %.4f, +- %.4f" % (a[0], c[0], np.hypot(a[1], c[1])))
# Eq. (36.2) against the smallest gap of two states of F = 1 in a tilted field, with the gradient of the vector light shift along the fiber, times an oscillator
v, N, per_G = plots.degenerate(), 12, 1e3 * abs(field_noise.slopes(1.0, trap.depth_MHz())[structure.STATES.index((1, -1))])
Fz, Fx, a_ = np.diag([1.0, 0.0, -1.0]), np.array([[0, 1, 0], [1, 0, 1], [0, 1, 0]]) / np.sqrt(2), np.diag(np.sqrt(np.arange(1, N)), 1)
nz, tilt = trap.axial_frequency_kHz(), np.deg2rad(float(v["dr_tilt"]))
z0 = 1e6 * np.sqrt(C.HBAR / (2 * C.MASS * 2e3 * np.pi * nz))
g = per_G * abs(structure.circular_field_G(trap.depth_MHz())) * np.sin(np.deg2rad(float(v["dr_angle"]))) * 2e3 * np.pi / config.TRAP_WAVELENGTH_NM
levels = lambda B: np.linalg.eigvalsh(np.kron(-per_G * B * (np.cos(tilt) * Fz + np.sin(tilt) * Fx), np.eye(N)) + np.kron(np.eye(3), np.diag(nz * np.arange(N))) - g * np.kron(Fz, z0 * (a_ + a_.T)))
smallest = min((lambda E: E[2] - E[1])(levels(B)) for B in np.linspace(0.40, 0.46, 1201))
report("the coupling of Eq. (36.2) is the smallest gap of the two states in a diagonalization", abs(smallest / float(v["dr_rabi"]) - 1) < 0.03, "%s and %.2f kHz" % (v["dr_rabi"], smallest))
# two further beams of one frequency along the fiber: without the part of their light shift along the field the pulse is one of two resonant levels, whose share is the mean over the sites of sin^2 of half its area
area = 2 * np.pi * 1e-3 * 210.0 * 0.42 * 17.0 * 2 * trap.lamb_dicke() * RC.ETA_RATIO
share, free, held = float(np.mean(np.sin(0.5 * area * np.cos(np.linspace(0, 2 * np.pi, 400, endpoint=False))) ** 2)), RS.one_frequency(along=False), RS.one_frequency()
report("two beams of one frequency move the share of a resonant pulse within a fifth, and less than a tenth of it with their light shift along the field", abs(free / share - 1) < 0.2 and held < 0.1 * free, "%.2f against %.2f, and %.3f" % (free, share, held))
# the heat of the pumping light comes from the excitation of |1,-1> by its tone on F = 1
heat = plots.pump_test(d)
report("without the excitation of |1,-1> by the tone on F = 1 the clouds are colder at the same settings", heat[1] < 0.5 * heat[0], "%.5f and %.5f in the estimate, at the settings found" % heat)
gap = plots.estimate_gap(d)
report("the estimate of the search orders the schemes as the whole model within a factor of three", gap < 200, "largest difference %.0f percent" % gap)
report("every search ends below its start", all(q["whole"][-1]["n"] <= q["whole"][0]["start"] for q in d["search"].values()), "%d searches" % len(d["search"]))
if "motion" in d:                                             # both follow the same atoms, so that this error of their difference is an upper one
    apart = {n: np.max(np.abs(np.array(q["whole"]["n"]) - q["orbits"]["n"]) / np.hypot(q["whole"]["sem"], q["orbits"]["sem"])) for n, q in d["motion"]["schemes"].items()}
    report("the clouds of wave functions and of classical orbits agree within three standard errors at every time", max(apart.values()) < 3, "; ".join("%s: %.1f" % q for q in apart.items()))
if "published" in d:
    v = plots.page_values(d)
    report("the sidebands of the model with the published pulses read <n> on both sides of the measured one", float(v["read_high"]) < 0.25 < float(v["read_axis"]), "%s and %s against 0.25" % (v["read_high"], v["read_axis"]))
chapter.refinement(HERE, plots.page_content())
finish()
