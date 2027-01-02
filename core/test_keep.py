"""Checks of the stored parts of a stage (core/keep.py) and of the lock on config.py (core/trap.py): a part is computed again when an input or a constant of its chapter changes, and config.py cannot change after core has read it.
Run as python core/test_keep.py"""
import functools
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import tempfile
import types

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from core import keep                                              # noqa: E402
from core.checks import finish, report                             # noqa: E402

CHAPTER = """
import core.keep as MODULE
class Ring: pass
RADIUS_UM, WORKERS, SCALES, UNUSED, RING = 18.4, 8, dict(one=1.0), 1, Ring()
RING.width, RING.itself = 1.0, RING
def profile(x): return SCALES["one"] * RADIUS_UM * x * RING.width * bool(MODULE)
class Beam:
    def at(self, x): return profile(x)
def stage(unit, folder, x):
    def compute(): return Beam().at(x)
    return unit(folder, "part", [x], compute)
"""
chapter = types.ModuleType("chapter")
exec(compile(CHAPTER, "chapter", "exec"), chapter.__dict__)
with tempfile.TemporaryDirectory() as folder:
    first = chapter.stage(keep.unit, folder, 2.0)
    chapter.WORKERS, chapter.UNUSED = 2, 5
    chapter.profile_calls = 0
    kept = os.path.getmtime(os.path.join(folder, "part.json"))
    again = chapter.stage(keep.unit, folder, 2.0)
    report("a stored part is read back when nothing changes that its computation reads", again == first and os.path.getmtime(os.path.join(folder, "part.json")) == kept and not os.path.exists(os.path.join(folder, "part.old.json")), "%g" % again)
    chapter.RADIUS_UM = 16.8
    changed = chapter.stage(keep.unit, folder, 2.0)
    report("another beam radius, a constant that two calls lie apart from the computation, computes the part again", abs(changed - 33.6) < 1e-12 and os.path.exists(os.path.join(folder, "part.old.json")), "%g in place of %g" % (changed, first))
    chapter.SCALES = dict(one=2.0)
    report("so does another entry of a table of constants", abs(chapter.stage(keep.unit, folder, 2.0) - 67.2) < 1e-12)
    report("and so does another input", abs(chapter.stage(keep.unit, folder, 1.0) - 33.6) < 1e-12)
    found = keep.constants(chapter.profile)
    chapter.RING.width = 2.0
    report("an imported module is no constant, and a constant that holds itself is read once", sorted(found) == ["RADIUS_UM", "RING", "SCALES"] and keep.constants(chapter.profile)["RING"] != found["RING"], ", ".join(sorted(found)))
    bound = functools.partial(chapter.profile, 2.0)
    report("a function with its arguments bound reads the same constants, and its part is stored", keep.constants(bound) == keep.constants(chapter.profile) and abs(keep.unit(folder, "bound", [2.0], bound) - bound()) < 1e-12)

import config                                                      # noqa: E402
from core import structure, trap                                   # noqa: E402
depth, refused = trap.depth_uK(), []
for name, value in (("MODE_RADIUS_UM", 17.0), ("TRAP_POWER_W", 1.0), ("ISOTOPE", 85)):
    try:
        setattr(config, name, value)
    except RuntimeError:
        refused.append(name)
config.MODE_RADIUS_UM = config.MODE_RADIUS_UM                      # the same value again is no change
config.LATTICE_CIRCULAR = 0.34                                     # core has computed no level yet
turned = structure.eigenstates("5S1/2", 4.4, 11.2)[0]
try:
    config.LATTICE_CIRCULAR = 0.0
    changed = True
except RuntimeError:
    changed = False
report("the polarization of the lattice light can change until core computes the first level with it", not changed and abs(turned - structure.eigenstates("5S1/2", 4.4, 11.2, 0.34)[0]).max() < 1e-12 and
       abs(turned - structure.eigenstates("5S1/2", 4.4, 11.2, 0.0)[0]).max() > 1e-3)
report("config.py refuses another lattice or atom after core has read it", len(refused) == 3 and trap.depth_uK() == depth, ", ".join(refused))
finish()
