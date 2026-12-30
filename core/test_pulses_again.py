"""The Raman pulses of core.raman_cooling against the second program core.pulses_again, for both pairs of 87Rb, in a steady field and with an error of the field: python core/test_pulses_again.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np                                                 # noqa: E402
from core import free as F, pulses_again as PA, raman_cooling as RC, raman_schemes as RS          # noqa: E402
from core.checks import finish, report                             # noqa: E402

decays = sum((A ** 2).sum(axis=1) for A in PA.amplitudes().values())
report("the decays of every excited sublevel sum to one in the second program", np.abs(decays - 1).max() < 1e-9, "within %.1e" % np.abs(decays - 1).max())
kept, RC.TENSOR = RC.TENSOR, dict(RC.TENSOR, D2="diagonal")        # the second program leaves out the mixing of the excited sublevels by the lattice
SETTINGS = {"end": [233.7, 17.4, 209.4, 2.0, 1.324, 0.151, -11.2], "m = 0": [231.2, 16.7, 235.0, 2.0, 1.402, 0.183, -9.0]}          # chapter 36, detuning, length and peak of the pulse, pumping
pairs = []
for name, x in SETTINGS.items():
    for error in (0.0, -30.0, 50.0):
        light, q = RS.light(name, x, F.Condition()), RS.pulse(name, x, F.Condition(), error)
        tones = [(t.F, t.excited, t.q, t.direction, t.rabi_MHz, t.detuning_MHz) for t in light]
        pairs.append((name, error, RS.estimate((name, F.Condition(), error, x)), PA.mean_n(RS.SCHEMES[name]["pair"], q.delta_kHz, q.rabi_kHz, len(q.steps()) * RC.STEP_US, x[3], tones)))          # a pulse is a whole number of time steps
RC.TENSOR = kept
report("both programs give <n> of the pulses within a factor of two", all(abs(np.log(a / b)) < np.log(2) for _, _, a, b in pairs), "; ".join("%s, %g mG: %.5f and %.5f" % r for r in pairs))
finish()
