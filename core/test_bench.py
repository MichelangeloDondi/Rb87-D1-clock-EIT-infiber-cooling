"""Checks of core.bench: without errors the parameters return the tones of the designs, and each error moves the tones that Table 24.1 names.

    python core/test_bench.py"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import bench as BE, clouds as CL                                # noqa: E402
from core.checks import finish, report                                   # noqa: E402


def tones(name, errors):
    p = BE.bench(name, errors)
    s = p.settings(CL.design(name))
    return s.tones(p.model_at(s.B_G))[0]


for name in CL.OPTIMIZED + ("D2 tone", "D2 stretched"):
    here = tones(name, {})
    there = tones(name, {"laser power": 1e-12})                         # too small to matter, but it takes the way through the lines of the modulator
    report("%s: without errors the parameters return the tones" % name, len(here) == len(there)
           and max(abs(a.f_MHz - b.f_MHz) for a, b in zip(here, there)) < 1e-6 and max(abs(b.rabi0_MHz / a.rabi0_MHz - 1) for a, b in zip(here, there)) < 1e-9)
    f = {k: [b.f_MHz - a.f_MHz for a, b in zip(here, tones(name, {k: 1.0}))] for k in ("laser frequency", "first drive, frequency", "second drive, frequency")}
    report("%s: the laser moves every tone, and the drives keep the control" % name, np.allclose(f["laser frequency"], 1.0) and abs(f["first drive, frequency"][0]) < 1e-9
           and abs(f["second drive, frequency"][0]) < 1e-9 and abs(f["first drive, frequency"][1] - 1e-3) < 1e-9)
    ratio = [b.rabi0_MHz / a.rabi0_MHz for a, b in zip(here, tones(name, {"laser power": 21.0}))]
    report("%s: 21 percent more power raises every Rabi frequency by 10 percent" % name, np.allclose(ratio, 1.1))
finish()
