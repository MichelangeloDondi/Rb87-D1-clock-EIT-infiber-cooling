"""Tests of the random numbers of the trajectories (core/trajectories.py) and of the saved work of the chapter. Without streams one generator
per trajectory serves every draw; with streams each trajectory has one generator per purpose, seeded with its seed followed by the index of
the purpose, so that the draws of one purpose do not depend on how many the others make. Each campaign draws the starting levels and the
seeds of its trajectories from a stream named by its label, so that two campaigns share no random numbers while the runs of one campaign
draw the same ones; a trajectory draws the same numbers whatever the size of the batches and the number of processes. A saved batch of the
validation, and the record of the search, are used again only for the same inputs: the same trajectories with other settings, force, step,
output times or seeds give another fingerprint, a batch of another fingerprint is not loaded, and a search of other inputs keeps its record
in another file. The search compares the difference of the two means, each over its own atoms still trapped."""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import tempfile
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import trajectories as TR                                                  # noqa: E402
from core.checks import report, finish                                               # noqa: E402

seeds = TR.seeds("default", [0, 1, 7], TR.VALIDATION_MODE)

plain = TR.generators(seeds)
report("without streams the four purposes share one generator per trajectory",
       len(plain) == len(TR.STREAMS) and all(plain[k][j] is plain[0][j] for k in range(len(TR.STREAMS)) for j in range(len(seeds))))
report("without streams a trajectory draws the numbers of its own seed", plain[0][1].random() == np.random.default_rng(seeds[1]).random())

split = TR.generators(seeds, streams=True)
first = [[g.random() for g in gens] for gens in split]
expected = [[np.random.default_rng(tuple(sd) + (k,)).random() for sd in seeds] for k in range(len(TR.STREAMS))]
report("with streams each purpose draws from the seed of the trajectory followed by the index of the purpose", first == expected)
report("with streams the purposes of one trajectory draw different numbers", len(set(row[0] for row in first)) == len(TR.STREAMS))

a, b = TR.generators(seeds, streams=True), TR.generators(seeds, streams=True)
for _ in range(17):                                           # one run draws more channels than the other, as a shorter step would
    a[1][0].random()
report("with streams the thresholds do not depend on the number of channels drawn",
       [a[0][0].random() for _ in range(5)] == [b[0][0].random() for _ in range(5)])

# the streams of the campaigns
named = {c: TR.seeds("default", [0, 1, 7], TR.VALIDATION_MODE, c) for c in TR.CAMPAIGNS}
draw = lambda sd: np.random.default_rng(sd).random()
report("each campaign adds its own code to the seeds, and its trajectories draw other numbers than those of any other campaign",
       len(set(TR.campaign_code(c) for c in TR.CAMPAIGNS)) == len(TR.CAMPAIGNS)
       and all(named[c][j] == seeds[j] + (TR.campaign_code(c),) for c in TR.CAMPAIGNS for j in range(len(seeds)))
       and len(set(draw(named[c][0]) for c in TR.CAMPAIGNS) | {draw(seeds[0])}) == len(TR.CAMPAIGNS) + 1)

validation = TR.Cloud(None, "default", 2000, campaign="validation")
optimum = TR.Cloud(None, "default", 2000, campaign="optimum")
larger = TR.Cloud(None, "default", 4000, campaign="validation")
bare = TR.Cloud(None, "default", 2000)
first_of = lambda c: np.array([c.levels[np.searchsorted(c.atom, a)] for a in range(len(c.weights))])    # the first level of each atom
P = validation.populations / validation.populations.sum(axis=1, keepdims=True)
chance = float(np.mean(np.sum(P * P, axis=1)))
same = float(np.mean(first_of(validation) == first_of(optimum)))
report("the clouds of two campaigns draw independent starting levels: the first levels of their atoms agree as often as chance gives",
       abs(same - chance) < 0.1 and not np.array_equal(validation.levels, optimum.levels), "%.3f of the atoms, chance %.3f" % (same, chance))
report("the clouds of one campaign draw the same random numbers: the same first level of every atom for any number of trajectories",
       np.array_equal(first_of(validation), first_of(larger)))
P0 = bare.populations[0]
report("a cloud without a label draws the levels of the atom a from the seed (7, index of the start, a)",
       np.array_equal(bare.levels[bare.atom == 0], np.random.default_rng((7, 0, 0)).choice(len(P0), size=bare.counts[0], p=P0 / P0.sum())))


class Serial:
    """a pool of processes simulated in this process, which returns for each batch the first draws of every generator of its trajectories
    and their starting levels, in place of following them"""

    def __init__(self, processes):
        self._processes = processes

    def map(self, f, jobs, chunksize=1):
        out = []
        for args in jobs:
            gens = TR.generators(args[9], args[15])
            out.append(dict(n=np.array([[g.random() for g in purpose] for purpose in gens]), photons=np.asarray(args[7])))
        return out


for streams in (False, True):
    runs = [TR.Runner(Serial(w), None).run(cld=validation, x=[0.0], mode=TR.VALIDATION_MODE, streams=streams, batch=size)
            for w, size in ((1, TR.BATCH), (3, 7), (10, 333), (6, 5000))]
    report("%s, every trajectory draws the same numbers and starts on the same level for batches of 1000, 7, 333 and 5000 trajectories "
           "on 1, 3, 10 and 6 processes" % ("with streams" if streams else "without streams"),
           all(np.array_equal(r["n"], runs[0]["n"]) and np.array_equal(r["photons"], runs[0]["photons"]) for r in runs[1:])
           and np.array_equal(runs[0]["photons"], validation.levels), "%d trajectories" % runs[0]["n"].shape[1])


# the fingerprints of saved work
class Line:
    """a problem of one coordinate for the search, with a scale that its identity carries"""
    frozen = ()

    def __init__(self, scale=1.0):
        self.scale, self.model = scale, object()

    def clip(self, x):
        return np.asarray(x, float)


values = [1, 1.0, "1", [1], (1.0,), np.array([1]), np.array([1.0]), None, True, {"a": 1}, {"a": 1.0}]
report("the fingerprint distinguishes values that differ in type or content", len(set(TR.fingerprint(v) for v in values)) == len(values))
report("the identity of a problem follows its numbers and leaves out the objects that it caches",
       TR.problem_identity(Line(1.0)) == TR.problem_identity(Line(1.0)) and TR.problem_identity(Line(1.0)) != TR.problem_identity(Line(2.0)))
idx = np.arange(40, 90)


def job(cld=validation, x=(0.0, 1.0), force=TR.FORCE, step_us=TR.STEP_US, long=False, problem=Line(), mode=TR.VALIDATION_MODE):
    """the batch of the trajectories idx of cld, as the validation queues it"""
    return TR.Runner(None, problem).jobs(cld, x, idx, True, True, mode, TR.NODES, TR.OB.LEVELS, step_us, long, force, True, 1000)[0]


base = TR.batch_fingerprint(job(), "reference")
others = dict(settings=job(x=(0.0, 1.0 + 1e-12)), force=job(force="start"), step=job(step_us=0.5), times=job(long=True),
              problem=job(problem=Line(2.0)), seeds=job(mode=TR.VALIDATION_MODE + 1), campaign=job(cld=optimum))
changed = {key: TR.batch_fingerprint(j, "reference") != base for key, j in others.items()}
report("the same indices with other settings, force, step, output times, problem, seeds or campaign give another fingerprint, the same "
       "inputs the same", all(changed.values()) and TR.batch_fingerprint(job(), "reference") == base
       and TR.batch_fingerprint(job(), "nodes") != base, ", ".join(k for k, v in changed.items() if not v) or "every change detected")
folder = lambda prints: TR.validation_folder("results", "default", 120012, ["reference"], prints)[0]
report("a validation of other inputs takes another folder for its batches", folder([base]) != folder([TR.batch_fingerprint(others["step"])])
       and folder([base]) == folder([base]))

with tempfile.TemporaryDirectory() as tmp:
    path = os.path.join(tmp, "reference_0000.npz")
    out = dict(n=np.array([0.1, np.nan, 0.3, 0.0]), photons=np.arange(4.0), cause=np.zeros(4, int), lost_us=np.full(4, np.nan))
    TR._save_batch(path, out, dict(count=4, wall=1.5), idx[:4], base)
    back = TR._load_batch(path, idx[:4], base)
    report("a saved batch of the validation is read back with its values and its cost",
           back is not None and np.array_equal(back[0]["n"], out["n"], equal_nan=True) and back[1] == dict(count=4, wall=1.5))
    report("a saved batch of other trajectories is not used", TR._load_batch(path, idx[:4] + 1, base) is None)
    report("a saved batch of the same trajectories with other inputs is not used",
           TR._load_batch(path, idx[:4], TR.batch_fingerprint(others["step"], "reference")) is None)
    bare_path = os.path.join(tmp, "nodes_0000.npz")
    np.savez(bare_path, idx=idx[:4], **out)
    report("a saved batch without a fingerprint is not used", TR._load_batch(bare_path, idx[:4], base) is None)
    report("an absent batch is computed", TR._load_batch(os.path.join(tmp, "absent.npz"), idx[:4], base) is None)

# the search: a neighbor whose surviving trajectories alone are lower, but whose atoms still trapped are higher, is not a move
k = TR.at_10ms(TR.output_times())
even = np.arange(len(validation)) % 2 == 0
center = np.where(even, 0.0, 0.02)
neighbor = np.where(even, np.nan, 0.019)                       # the atoms that were coldest are lost, the others slightly colder


class Runs:
    """the runs of the search, simulated: the center and the lower neighbor give the values center, the upper one neighbor"""

    def __init__(self):
        self.calls = 0

    def many(self, specs):
        self.calls += 1
        rows = len(TR.output_times())
        return [dict(n=np.tile(neighbor if spec["x"][0] > 0 else center, (rows, 1))) for spec in specs]


with tempfile.TemporaryDirectory() as tmp:
    runs = Runs()
    args = (np.array([0.0]), validation, tmp, "search.json", np.array([1.0]), np.array([0.6]))
    x, rec = TR.search(runs, Line(), *args)
    up = [p for p in rec["iterations"][0]["points"] if p["sign"] > 0][0]
    report("the search compares the difference of the two means: it stays at the center although the trajectories trapped in both are "
           "lower at the upper neighbor", not rec["iterations"][0]["moved"] and up["difference"] > 0 and up["common_difference"] < 0
           and rec["converged"] and x[0] == 0.0, "difference %+.4f, over the trajectories trapped in both %+.4f" % (up["difference"],
                                                                                                                up["common_difference"]))
    report("the record of the search carries the fingerprint of its inputs in its file name",
           os.listdir(tmp) == ["search_%s.json" % rec["fingerprint"][:16]] and rec["file"] == os.listdir(tmp)[0])
    calls = runs.calls
    TR.search(runs, Line(), *args)
    report("the search of the same inputs resumes from its record", runs.calls == calls)
    TR.search(runs, Line(2.0), *args)
    report("a search of other inputs keeps its record in another file and leaves the first in place",
           runs.calls > calls and len(os.listdir(tmp)) == 2 and rec["file"] in os.listdir(tmp))
    with open(os.path.join(tmp, rec["file"]), encoding="utf-8") as f:
        stored = json.load(f)
    stored["fingerprint"] = "0" * 64
    with open(os.path.join(tmp, rec["file"]), "w", encoding="utf-8", newline="\n") as f:
        json.dump(stored, f)
    try:
        TR.search(runs, Line(), *args)
        refused = False
    except RuntimeError:
        refused = True
    report("a record whose fingerprint does not match its inputs stops the search and is left in place",
           refused and os.path.exists(os.path.join(tmp, rec["file"])))
finish()
