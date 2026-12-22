"""The moving cloud of chapter 10 at many settings, for the chapters that follow it: the same quantum trajectories with fewer radii, fewer axial
levels and a longer time step (FAST), one job for each setting and batch, so that the jobs of a map keep every core busy.

evaluate() returns for each setting <n> after 10 ms with its standard error, the fraction lost and its causes, P0, the photons per atom, and the
joint record of the atoms still trapped: the population of every axial level for each ground sublevel and each interval of the distance from
the axis (RADII_UM). The Raman thermometry reads this record, since its pulse addresses one sublevel and its Rabi frequency depends on the
distance.

The trajectories are those of core.trajectories: the same atoms, the same starting levels and the same random numbers at every setting of a
campaign. FAST was chosen on the optimum of chapter 10, whose <n> it reproduces within its standard error (core/test_ensemble.py)."""
import time

import numpy as np

from . import d1, keep, orbits as OB, trajectories as TR, trap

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
    clouds hold the whole tensor light shift of 5P3/2 unless tensor is "diagonal", the block model of chapter 11"""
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
    sites = TR.sites_for(p, x, numerics["nodes"], numerics["levels"], numerics["step_us"])
    r = TR.follow(sites, pos, vel, levels, times, seeds, sublevels=states, window_us=WINDOW_US if times[-1] >= WINDOW_US[1] else None)
    names = [None] * (len(sites.n) * max(sites.n))
    for (kind, g), (b, i) in sites.where.items():
        if kind == "ground":
            names[b * max(sites.n) + i] = g
    return dict(n=r["n"], window=r["window"], lost_us=r["lost_us"], cause=r["cause"], photons=r["photons"], P0=r["P0"], axial=r["axial"], R=r["R"][-1],
                internal=r["internal"].reshape(len(pos), -1), names=names, cpu=time.process_time() - t)


def summary(cld, res, times):
    """the numbers of one setting from the joined batches"""
    k = TR.at_10ms(times)
    mean, sem, kept = TR.stratified(res["n"], cld.atom, cld.weights, cld.counts)
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    P0, P0_sem, _ = TR.stratified(res["P0"][None, :], cld.atom, cld.weights, cld.counts)
    late, late_sem, _ = TR.stratified(res["window"][None, :], cld.atom, cld.weights, cld.counts) if np.isfinite(res["window"]).any() else (mean[k:], sem[k:], 0)
    here = np.isfinite(res["n"][k])
    joint, w = {}, per * here
    ring = np.clip(np.digitize(np.where(here, res["R"], 0.0), RADII_UM) - 1, 0, len(RADII_UM) - 1)
    axial = np.where(here[:, None], res["axial"], 0.0)
    for j, g in enumerate(res["names"]):
        if g is not None:
            q = (w * res["internal"][:, j])[:, None] * axial
            joint["%d,%+d" % g] = np.array([q[ring == a].sum(axis=0) for a in range(len(RADII_UM))]) / w.sum()
    level = np.arange(axial.shape[1])
    ground = {g: dict(pop=float(q.sum()), n=float((q @ level).sum() / q.sum()) if q.sum() > 0 else None) for g, q in joint.items()}
    lost = {name: float(per @ ((res["cause"] == c) & (res["lost_us"] <= TR.AFTER_US)) / per.sum()) for c, name in ((1, "wall"), (2, "spill"), (3, "recoil"))}
    return dict(n_10ms=float(mean[k]), sem=float(sem[k]), n_window=float(late[0]), sem_window=float(late_sem[0]), lost_10ms=float(1 - kept[k]), lost_by_10ms=lost, P0=float(P0[0]), P0_sem=float(P0_sem[0]),
                photons=float(per @ res["photons"] / per.sum()), n_t=mean.tolist(), sem_t=sem.tolist(), kept_t=kept.tolist(), trajectories=len(cld),
                ground=ground, joint={g: q.tolist() for g, q in joint.items()}, cpu_s=float(res["cpu"]))


def evaluate(p, points, count, campaign, pool, state=(1, -1), times=None, numerics=None, keep=False, start="default"):
    """the summary of each point of points, coordinates of the problem p or pairs (problem, coordinates), from count trajectories of the
    campaign, on the pool of processes, from the temperatures of the start (config.STARTS). With keep, also the arrays of the trajectories, for a paired difference (paired)"""
    times = np.array([100.0, 300.0, 1e3, 2e3, 3e3, 5e3, 7e3, 1e4]) if times is None else np.asarray(times, float)
    if numerics is None:                                       # FAST_TENSOR for the coherent model, FAST for the others. All points hold the same atoms
        kinds = {getattr(q[0] if isinstance(q, tuple) else p, "tensor", "diagonal") for q in points}
        if len(kinds) > 1:
            raise ValueError("points with and without the whole tensor light shift need numerics that name one set of atoms")
        numerics = FAST_TENSOR if kinds == {"full"} else FAST
    cld = cloud(count, campaign, numerics["levels"], start)
    states = sublevels(state, len(cld), campaign)
    jobs, owner = [], []
    for i, q in enumerate(points):
        prob, x = q if isinstance(q, tuple) else (p, q)
        size = numerics.get("batch", BATCH)
        for a in range(0, len(cld), size):
            c = np.arange(a, min(a + size, len(cld)))
            jobs.append((prob, np.asarray(x, float), numerics, cld.pos[c], cld.vel[c], cld.levels[c], times, TR.seeds("default", c, 1, campaign),
                         [states[k] for k in c]))
            owner.append(i)
    parts = pool.map(_job, jobs, chunksize=1)
    out = []
    for i in range(len(points)):
        mine = [q for q, o in zip(parts, owner) if o == i]
        res = {key: np.concatenate([q[key] for q in mine], axis=-1 if key == "n" else 0) for key in mine[0] if key not in ("names", "cpu")}
        res["names"], res["cpu"] = mine[0]["names"], sum(q["cpu"] for q in mine)
        s = summary(cld, res, times)
        s["times_us"] = times.tolist()
        out.append((s, res) if keep else s)
    return out


def paired(cld, b, a, times, window=False):
    """the difference of <n> after 10 ms of two runs of the same trajectories, b less a, and its standard error (core.trajectories.contrast);
    with window, that of the mean over WINDOW_US"""
    c = cld.contrast(b["window"], a["window"]) if window else cld.contrast(b["n"][TR.at_10ms(times)], a["n"][TR.at_10ms(times)])
    return c["difference"], c["difference_sem"]
