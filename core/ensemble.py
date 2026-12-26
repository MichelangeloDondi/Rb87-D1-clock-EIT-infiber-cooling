"""The moving cloud of chapter 10 at many settings, for the chapters that follow it: the same quantum trajectories with fewer radii, fewer axial
levels and a longer time step (FAST), one job for each setting and batch, so that the jobs of a map keep every core busy.

evaluate() returns for each setting <n> after 10 ms with its standard error, the fraction lost and its causes, P0, the photons per atom, and the
joint record of the atoms still trapped: the population of every axial level for each ground sublevel and each interval of the distance from
the axis (RADII_UM). The Raman thermometry reads this record, since its pulse addresses one sublevel and its Rabi frequency depends on the
distance. The record is taken from the state of each trajectory, in which a sublevel and an axial level are correlated (core.trajectories.follow, joint).

The trajectories are those of core.trajectories: the same atoms, the same starting levels and the same random numbers at every setting of a
campaign. FAST was chosen on the optimum of chapter 10, whose <n> it reproduces within its standard error (core/test_ensemble.py)."""
import time

import numpy as np

from . import d1, keep, orbits as OB, search as SE, trajectories as TR, trap
from .collisions import Collisions
from .field_noise import FieldNoise
from .lattice_photons import LatticePhotons

FAST = dict(nodes=48, levels=20, step_us=2.0)              # radii up to the cut, axial levels, and time step, against 128, 32 and 1 us in chapter 10
FAST_TENSOR = dict(nodes=40, levels=16, step_us=2.0, batch=1100)      # the same for the clouds of the D2 line with the whole tensor light shift
BATCH = 2200                                               # trajectories of one job
WINDOW_US = (7.0e3, 1.0e4)                                 # the mean <n> of each trajectory over this window ranks the settings of a map or a search: it
                                                           # fluctuates less than <n> after 10 ms and follows it (n_window of summary)
RADII_UM = np.arange(0.0, 25.0, 2.5)                       # the edges of the joint record, the last interval open to the wall
EVEN = {g: 1.0 for g in d1.structure.STATES}               # the start spread evenly over the eight ground sublevels


TENSOR = dict(D1="diagonal", D2="full")                    # 5P1/2 has no tensor light shift. That of 5P3/2 mixes its sublevels, above all near zero field


def problem(line="D1", tensor=None, **numerics):
    """the problem of chapter 10 on the line, with the field within +-50 G, epsilon within +-500 kHz and the probe up to the control. On the D2 line the
    clouds hold the whole tensor light shift of 5P3/2, and the paths of a photon through its hyperfine levels interfere (core.d1.FieldProblem), unless tensor is "diagonal", the
    block model of chapter 11"""
    tensor = tensor or TENSOR[line]
    p = OB.OrbitProblem(trap.depth_MHz(), line=line, tensor=tensor, **numerics)
    p.sidebands, p.bounded, p.frozen, p.B_RANGE_G = True, (5,), (), 50.0
    p.upper[1], p.lower[2], p.upper[2], p.lower[6], p.upper[6] = 0.0, -500.0, 500.0, -50.0, 50.0
    if line == "D2":
        p.upper[0] = np.log10(150.0)                       # the control stays below F' = 3, 266.65 MHz above F' = 2
    p.steps = list(p.steps)
    p.steps[2] = 20.0
    return p


@keep.kept("orbits.py", "trajectories.py", *keep.SITE_SOURCES)
def _cloud(count, campaign, levels, start):
    return TR.Cloud(None, start, count, levels=levels, campaign=campaign)


def cloud(count, campaign, levels=None, start="default"):
    """core.trajectories.Cloud, kept between runs: its starting levels take most of a minute"""
    return _cloud(count, campaign, levels or FAST["levels"], start)


def sublevels(state, count, campaign):
    """the starting ground sublevel of each of count trajectories: that of state, one sublevel or a dict of weights (core.d1.start_weights),
    drawn in proportion to the weights for a mixture"""
    w = d1.start_weights(state)
    names = list(w)
    if len(names) == 1:
        return [names[0]] * count
    rng = np.random.default_rng((11, TR.campaign_code(campaign)))
    return [names[i] for i in rng.choice(len(names), size=count, p=[w[g] for g in names])]


def _job(args):
    """one batch of one setting, reduced to what the summary needs"""
    p, x, numerics, pos, vel, levels, times, seeds, states = args
    t = time.process_time()
    make = p.sites if hasattr(p, "sites") else lambda *args: TR.sites_for(p, *args)          # light that changes during the cooling (core.ramps)
    sites = make(x, numerics["nodes"], numerics["levels"], numerics["step_us"])
    partners = getattr(p, "partners", None)                    # the atoms that share each site (core.collisions.Partners)
    sites.collisions = Collisions(partners, seeds[0]) if partners is not None else None
    scale = getattr(p, "lattice_photons", 0.0)                 # the photons scattered from the lattice, at scale times their rate (core.lattice_photons)
    sites.lattice_photons = LatticePhotons(seeds[0], scale) if scale else None
    noise = getattr(p, "field_noise", None)                    # the field that changes during the cooling: the arguments of core.field_noise.FieldNoise
    sites.field_noise = FieldNoise(seeds[0], **noise) if noise else None
    window = tuple(numerics.get("window_us", WINDOW_US))
    r = TR.follow(sites, pos, vel, levels, times, seeds, sublevels=states, window_us=window if times[-1] >= window[1] else None, joint=True)
    names = [None] * (len(sites.n) * max(sites.n))
    for (kind, g), (b, i) in sites.where.items():
        if kind == "ground":
            names[b * max(sites.n) + i] = g
    if len(sites.n) == 1:                                      # one block that holds every coherence: its ground sublevels come first, and the record leaves out the excited ones
        names = names[:sum(g is not None for g in names)]
        if None in names:
            raise ValueError("the ground sublevels do not come first")
    return dict(n=r["n"], window=r["window"], lost_us=r["lost_us"], cause=r["cause"], photons=r["photons"], P0=r["P0"], R=r["R"][-1],
                joint=r["joint"][:, :len(names)] if len(sites.n) == 1 else r["joint"], block=r["block"], names=names, cpu=time.process_time() - t)


def summary(cld, res, times):
    """the numbers of one setting from the joined batches, at 10 ms or at the end of a shorter run"""
    k = TR.at_10ms(times) if times[-1] >= TR.AFTER_US else len(times) - 1
    mean, sem, kept = TR.stratified(res["n"], cld.atom, cld.weights, cld.counts)
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    P0, P0_sem, _ = TR.stratified(res["P0"][None, :], cld.atom, cld.weights, cld.counts)
    late, late_sem, _ = TR.stratified(res["window"][None, :], cld.atom, cld.weights, cld.counts) if np.isfinite(res["window"]).any() else (mean[k:], sem[k:], 0)
    here = np.isfinite(res["n"][k])
    joint, w = {}, per * here
    ring = np.clip(np.digitize(np.where(here, res["R"], 0.0), RADII_UM) - 1, 0, len(RADII_UM) - 1)
    states, levels = res["joint"].shape[1:]
    for j, g in enumerate(res["names"]):
        if g is not None:
            b, i = divmod(j, states)
            q = np.where(res["block"] == b, w, 0.0)[:, None] * res["joint"][:, i]
            joint["%d,%+d" % g] = np.array([q[ring == a].sum(axis=0) for a in range(len(RADII_UM))]) / w.sum()
    level = np.arange(levels)
    ground = {g: dict(pop=float(q.sum()), n=float((q @ level).sum() / q.sum()) if q.sum() > 0 else None) for g, q in joint.items()}
    lost = {name: float(per @ ((res["cause"] == c) & (res["lost_us"] <= TR.AFTER_US)) / per.sum()) for c, name in ((1, "wall"), (2, "spill"), (3, "recoil"))}
    return dict(n_10ms=float(mean[k]), sem=float(sem[k]), n_window=float(late[0]), sem_window=float(late_sem[0]), lost_10ms=float(1 - kept[k]), lost_by_10ms=lost, P0=float(P0[0]), P0_sem=float(P0_sem[0]),
                photons=float(per @ res["photons"] / per.sum()), n_t=mean.tolist(), sem_t=sem.tolist(), kept_t=kept.tolist(), trajectories=len(cld),
                ground=ground, joint={g: q.tolist() for g, q in joint.items()}, cpu_s=float(res["cpu"]))


def evaluate(p, points, count, campaign, pool, state=(1, -1), times=None, numerics=None, keep=False, start="default", atoms=None):
    """the summary of each point of points, coordinates of the problem p or pairs (problem, coordinates), from count trajectories of the
    campaign, on the pool of processes, from the temperatures of the start (config.STARTS). A list of problems in a pair deals the atoms among them in turn, as sites at different
    phases of a standing wave. With keep, also the arrays of the trajectories, for a paired difference (paired). atoms takes the place of the cloud of the campaign (core.lowering.Atoms)"""
    times = np.array([100.0, 300.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4]) if times is None else np.asarray(times, float)
    several = lambda q: list(q[0]) if isinstance(q, tuple) and isinstance(q[0], (list, tuple)) else [q[0] if isinstance(q, tuple) else p]
    if numerics is None:                                       # FAST_TENSOR for the coherent model, FAST for the others. All points hold the same atoms
        kinds = {getattr(prob, "tensor", "diagonal") for q in points for prob in several(q)}
        if len(kinds) > 1:
            raise ValueError("points with and without the whole tensor light shift need numerics that name one set of atoms")
        numerics = FAST_TENSOR if kinds == {"full"} else FAST
    cld = cloud(count, campaign, numerics["levels"], start) if atoms is None else atoms
    states = sublevels(state, len(cld), campaign)
    jobs, owner = [], []
    for i, q in enumerate(points):
        problems, x = several(q), q[1] if isinstance(q, tuple) else q
        size = numerics.get("batch", BATCH)
        for n, prob in enumerate(problems):
            dealt = np.arange(n, len(cld), len(problems))
            for a in range(0, len(dealt), size):
                c = dealt[a:a + size]
                jobs.append((prob, np.asarray(x, float), numerics, cld.pos[c], cld.vel[c], cld.levels[c], times, TR.seeds("default", c, 1, campaign),
                             [states[k] for k in c]))
                owner.append((i, c))
    parts = pool.map(_job, jobs, chunksize=1)
    out = []
    for i in range(len(points)):
        mine = [q for q, o in zip(parts, owner) if o[0] == i]
        order = np.argsort(np.concatenate([o[1] for o in owner if o[0] == i]))                    # the atoms in the order of the cloud
        res = {key: np.take(np.concatenate([q[key] for q in mine], axis=-1 if key == "n" else 0), order, axis=-1 if key == "n" else 0) for key in mine[0] if key not in ("names", "cpu")}
        res["names"], res["cpu"] = mine[0]["names"], sum(q["cpu"] for q in mine)
        s = summary(cld, res, times)
        s["times_us"] = times.tolist()
        out.append((s, res) if keep else s)
    return out


def search_rounds(problems, x, steps, searched, count, campaign, pool, numerics, limit=4, unit=lambda k, compute: compute(), accepts=lambda y: True, start="default",
                  state=(1, -1), evaluate_with=None):
    """rounds of a search of the moving cloud around the settings x: the two neighbors of each setting of searched, at the distances steps, and the joint step of
    core.search, all on the same atoms with the same random numbers. The value of a point is the mean <n> over WINDOW_US, averaged over problems, such as the
    orientations of an ellipse. A round moves to its lowest point when that lies below the center by more than the standard error of the paired difference. The search
    ends when it stays, or after limit rounds. unit(k, compute) stores and reads the round k. The points that accepts() refuses are left out. The atoms begin at the
    temperatures of start (config.STARTS), in the sublevel or the mixture state. evaluate_with(points, numerics) takes the place of evaluate for another cloud (core.modes),
    and returns the summaries with their trajectories and that cloud"""
    x, h, path = np.array(x, float), np.array(steps, float), []
    cld = cloud(count, campaign, numerics["levels"], start) if evaluate_with is None else None

    def follow(points, numerics=numerics):
        nonlocal cld
        points = [(p, y) for y in points for p in problems]
        if evaluate_with is None:
            res = evaluate(None, points, count, campaign, pool, numerics=numerics, keep=True, start=start, state=state)
        else:
            res, cld = evaluate_with(points, numerics)
        return [res[i:i + len(problems)] for i in range(0, len(res), len(problems))]

    mean = lambda group, key="n_window": float(np.mean([s[key] for s, _ in group]))
    error = lambda values: float(np.mean(values))                  # the problems hold the same atoms and random numbers, so that the mean of their errors is an upper limit
    for k in range(limit):
        def compute():
            every = [x] + [problems[0].clip(x + s * h[i] * np.eye(len(x))[i]) for i in searched for s in (-1, 1)]
            use = [j for j, y in enumerate(every) if accepts(y)]
            points = [every[j] for j in use]
            res = follow(points)
            v = {j: np.log(mean(q)) for j, q in zip(use, res)}
            d = np.zeros(len(x))
            for j, i in enumerate(searched):
                d[i] = SE.share(v[0], v.get(1 + 2 * j), v.get(2 + 2 * j))
            joint = [y for y in (problems[0].clip(x + a * d * h) for a in (1.0, 0.5)) if accepts(y)]
            res += follow(joint, dict(numerics, batch=max(1, numerics.get("batch", BATCH) // 3)))              # few points: smaller batches keep every process busy
            best = min(range(len(res)), key=lambda q: mean(res[q]))
            pairs = [paired(cld, b, a, s["times_us"], window=True) for (_, b), (s, a) in zip(res[best], res[0])]
            return dict(steps=h.tolist(), share=d.tolist(), best=best, difference=float(np.mean([q[0] for q in pairs])), difference_sem=error([q[1] for q in pairs]),
                        points=[dict(x=y.tolist(), **{key: mean(q, key) for key in ("n_10ms", "n_window", "lost_10ms", "P0")}, sem_window=error([s["sem_window"] for s, _ in q]))
                                for y, q in zip(points + joint, res)])
        q = unit(k, compute)
        path.append(q)
        if q["best"] == 0 or q["difference"] > -q["difference_sem"]:
            break
        x = np.array(q["points"][q["best"]]["x"])
    return dict(x=x.tolist(), rounds=path)


def paired(cld, b, a, times, window=False):
    """the difference of <n> after 10 ms of two runs of the same trajectories, b less a, and its standard error (core.trajectories.contrast);
    with window, that of the mean over WINDOW_US"""
    c = cld.contrast(b["window"], a["window"]) if window else cld.contrast(b["n"][TR.at_10ms(times)], a["n"][TR.at_10ms(times)])
    return c["difference"], c["difference_sem"]
