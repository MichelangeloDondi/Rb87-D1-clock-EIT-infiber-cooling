"""Checks of core.d1 with the interference of the scattering paths against core.product_states, a program that shares only the measured constants with it: python core/test_product_states.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np                                                 # noqa: E402
from core import clouds as CL, interference as IF, product_states as PS, structure          # noqa: E402
from core.checks import finish, report                             # noqa: E402

for name in ("D2 stretched", "D1 stretched", "D2 tone", "D1"):
    p, x = CL.problem(name), CL.design(name)
    s = p.settings(x)
    tilt = getattr(s, "tilt", 0.0)
    model = p.tilted(s.B_G, tilt) if CL.kind(name) == "stretched" else p.model_at(s.B_G)
    tones, axis = s.tones(model)[0], np.array([-np.sin(tilt), 0.0, np.cos(tilt)])
    Eg, Ee = PS.ground(s.B_G * axis, p.U_MHz)[0], PS.excited(p.line, s.B_G * axis, p.U_MHz)[0]
    apart = max(np.abs(np.sort(model.S.Eg) - Eg).max(), np.abs(np.sort(model.S.Ee) - Ee).max())
    report("%s: the energies of the ground and of the excited sublevels agree" % name, apart < 1e-3, "within %.1e MHz" % apart)
    R, vg = PS.rates(p.line, s.B_G * axis, p.U_MHz, PS.tones(tones))
    order = [PS.names(vg, axis).index(g) for g in structure.STATES]
    a, b = 1e6 * IF.rates(model.S, tones), R[np.ix_(order, order)]
    report("%s: the rates between the ground sublevels agree" % name, np.abs(b - a).max() < 2e-3 * a.max() and np.abs(b[a > 10] / a[a > 10] - 1).max() < 2e-3,
           "within %.1e of the rate, for those above 10 1/s" % np.abs(b[a > 10] / a[a > 10] - 1).max())
q = IF.at_rest(lambda: CL.problem("D1 stretched"), CL.design("D1 stretched"), CL.home("D1 stretched"))
gap = {way: max(abs(q[way][g] - q["second program"][g]) for g in q["rates"]) for way in ("rates", "amplitudes")}
report("D1 stretched: the populations of the ground sublevels after 10 ms of cooling agree, with 5P kept in both programs", gap["amplitudes"] < 1e-4, "within %.1e, and %.1e with the paths added as rates" % (
    gap["amplitudes"], gap["rates"]))
finish()
