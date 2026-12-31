"""One run of the experiment with the same atoms in every step (experiment.py, docs/TESTING.md).

    loaded      the moving lattice carries the atoms of the molasses into the core, with a stray reflection of one beam (core.transport)
    cooled      10 ms of EIT cooling of the clock pair in the light of one laser with an EOM and an AOM, a quarter of which returns (core.trajectories)
    collected   the first drive of the EOM is off, so that the control and the pump collect the atoms in |1,-1>
    counted     a sweep of the modulator in one lattice beam over the red or the blue sideband moves atoms to F = 2 (core.lattice_raman, core.raman_cooling)
    analyzed    <n> of the sidebands without the heating, from runs that sweep at once and after a wait

A step hands over the position and the velocity of every atom across the core, with one ground sublevel and one axial level drawn from the populations of its state. A run holds GROUP atoms and has a field of its own. The wave plate
that makes one lattice beam elliptical stands still from the start to the end. During the cooling the noise of the lattice phase heats the atoms, they scatter photons of the lattice, and those that share a site collide.

Every process calls prepare() before it computes a step, since the sites of the lattice and the light depend on it."""
import json
import os
from functools import lru_cache

import numpy as np
from scipy.linalg import expm
from scipy.special import jv

import config
from . import structure

SCHEME, CIRCULAR, RETURNED = "D2 clock, EOM", 0.34, 0.25           # the light of the design, the circular part of the lattice light during the cooling, and the returned light over the forward light
RATIO, INDEX = float(np.sin(np.radians(20.0))), 0.42               # the ratio of the axes of the ellipse in the modulated lattice beam, and the modulation index (chapter 45)
FIRST_KHZ, LAST_KHZ, SWEEP_US, EDGE, CENTER = 405.0, 145.0, 2600.0, 0.1, 0.57          # a sweep: its frequencies below or above the middle of the sidebands, its length, its edges, and the profile of the mode where it stands on the carrier
SPEED, START_US, STOP_US, INSIDE_UM, REFLECTED = 0.7, 1e4, 200.0, 6e3, 1e-4          # of the transport of chapter 20: the speed (um/us), its smooth start and stop, the end of the way below the tip, and the reflected power
TIMES_US = np.array([100.0, 300.0, 600.0, 1e3, 1.5e3, 2e3, 3e3, 4e3, 5e3, 6e3, 7e3, 8e3, 9e3, 1e4])          # of <n> during the cooling
COLLECT_US, WAIT_MS, CROSSED = 220.0, 10.0, 0.003                  # the light that collects the atoms, the wait of a part of the runs, and the share of the atoms in F = 1 that is counted as F = 2
GROUP, LOADED, LEVELS, SWEPT_LEVELS, NODES, DRAWN, STEP_MG = 96, 120, 16, 10, 96, 8, 5.0          # the atoms of a run and those that the transport begins with, the axial levels of the cooling and of the sweeps, the radii of the
                                                                   # sweeps, the draws from the state of each atom, and the grid of the fields of the sweeps
STATES = structure.STATES
SETTINGS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "chapters", "45_lattice_light", "results", "quarter.json")          # the light for each extinction ratio, from the stage quarter of chapter 45


def prepare():
    """the polarization of the lattice light and the returned light, for the process that calls it"""
    from . import optima as OPT
    config.LATTICE_CIRCULAR, OPT.R = CIRCULAR, float(np.log10(RETURNED))


@lru_cache(maxsize=None)
def settings(purity_dB):
    """the settings of the light (core.optima.box) at an extinction ratio"""
    with open(SETTINGS, encoding="utf-8") as f:
        return next(r["y"] for r in json.load(f)["rows"] if r["extinction_dB"] == purity_dB)


# the transport -----------------------------------------------------------------------------------------------------------------------------------------------------
def loaded(runs):
    """the atoms of several runs in the core, for each run a dict: position and velocity of each atom across the fiber and its axial level, with the share of the molasses that the moving lattice captures, the share of these atoms that
    arrives, and their mean energies (uK)"""
    from . import transport as TP, trap
    H, P, sigma = 1e3 * config.LOADING_HEIGHT_MM, config.TRAP_POWER_W, 1e3 * trap.molasses_sigma_mm()
    first = [TP.capture(LOADED, H, sigma, config.MOLASSES_TEMPERATURE_UK, P, 700 + run, "lattice") for run in runs]
    s, end = TP.glide(H + INSIDE_UM, SPEED, START_US, STOP_US)
    p, v, ok, _ = TP.carry(*(np.concatenate([q[i] for q in first]) for i in (0, 1)), (s, end), P, 200.0, (np.sqrt(REFLECTED), 1.0))
    energy, D, level, out = TP.energies(p, v, s(end), P), TP.depth(np.hypot(p[:, 0], p[:, 1]), p[:, 2], P)[0], np.full(len(ok), LEVELS), []
    level[ok] = TP.quanta(energy["axial"][ok], D[ok])
    for k, (_, _, volume) in enumerate(first):
        own = np.arange(k * LOADED, (k + 1) * LOADED)
        into, here = own[level[own] < LEVELS][:GROUP], own[ok[own]]
        out.append(dict(pos=p[into, :2].tolist(), vel=v[into, :2].tolist(), level=level[into].tolist(), captured=float(volume / ((2 * np.pi) ** 1.5 * sigma ** 3)), carried=float(ok[own].mean()), time_ms=1e-3 * float(end),
                        across_uK=float(energy["kinetic"][here].mean()), along_uK=float(energy["axial"][here].mean())))
    return out


# the cooling and the light that collects the atoms -------------------------------------------------------------------------------------------------------------------
class Heating:
    """the noise of the relative phase of the two lattice beams: a random displacement of the axial state of every atom, which adds rate quanta per second"""

    def __init__(self, seed, rate, every=5):
        self.rng, self.rate, self.every, self.k, self.turn = np.random.default_rng((77,) + tuple(int(v) for v in seed)), rate, every, 0, None

    def step(self, sites, psi, node, pos, vel, alive, dt, block):
        self.k += 1
        if self.k % self.every:
            return []
        if self.turn is None:                                      # the eigenvectors of a + a^dagger
            a = np.diag(np.sqrt(np.arange(1.0, sites.N)), 1)
            self.turn = np.linalg.eigh(a + a.T)
        lam, V = self.turn
        kick = np.sqrt(1e-6 * self.rate * self.every * dt) * self.rng.standard_normal(len(psi))
        A = psi.reshape(len(psi), -1, sites.N) @ V
        A *= np.exp(1j * kick[:, None, None] * lam)
        psi[:] = (A @ V.T).reshape(len(psi), -1)
        return []


class Last:
    """several events in turn, and the state of the atoms after the last step"""

    def __init__(self, events, end_us):
        self.events, self.end, self.t = events, end_us, 0.0

    def step(self, sites, psi, node, pos, vel, alive, dt, block):
        gone = [k for e in self.events for k in e.step(sites, psi, node, pos, vel, alive, dt, block)]
        self.t += dt
        if self.t > self.end - 0.5 * dt:
            self.state = dict(psi=psi.copy(), node=node.copy(), pos=pos.copy(), vel=vel.copy(), alive=alive.copy())
        return gone

    def populations(self, sites):
        """of every ground sublevel with every axial level for each atom (atoms x sublevels x levels), zero for an atom lost"""
        q = self.state
        out, where = np.zeros((len(q["psi"]), len(STATES), sites.N)), {g: i for (kind, g), (_, i) in sites.where.items() if kind == "ground"}
        for j in np.unique(q["node"][q["alive"]]):
            rows = np.nonzero(q["alive"] & (q["node"] == j))[0]
            p = np.abs(sites.bare(q["psi"][rows], int(j), 0)) ** 2
            p = p.reshape(len(rows), -1, sites.N)
            for g, i in where.items():
                out[rows, STATES.index(g)] = p[:, i]
            out[rows] /= out[rows].sum(axis=(1, 2), keepdims=True)
        return out


def field_mG(run, spread_mG):
    """the error of the field in a run"""
    return float(spread_mG * np.random.default_rng((78, run)).standard_normal())


@lru_cache(maxsize=2)
def _light(purity_dB, turn, collect):
    """the light of the cooling at every distance from the axis (core.trajectories.Sites) and the field, or the light that collects the atoms in |1,-1>: without the lines of the first drive, whose power the carrier takes back. The
    impure light has one pair of ellipses in the runs of even number (turn 0) and another one in the others. A process keeps both for its next run"""
    from dataclasses import replace
    from . import d1, ensemble as EN, optima as OPT, trajectories as TR
    y = settings(purity_dB)
    p, x = OPT.point(SCHEME, y, purity_dB, turn)
    s = p.settings(np.asarray(x, float))
    if collect:
        tones, probe, control = s.tones(p.model_at(s.B_G))
        if (probe, control) != (1, 0):
            raise ValueError("the control and the probe come first")
        first = lambda t: t.name in ("probe", "F = 1 repumper") or (t.name.startswith(("forward", "backward")) and "(+0" not in t.name)
        more = 1 / jv(0, max(OPT.parameters(SCHEME, y, purity_dB)["drives"])[1])
        tones = tuple(replace(t, rabi0_MHz=1e-6 if first(t) else more * t.rabi0_MHz) for t in tones)
        fixed = d1.FixedTones(*[getattr(s, k) for k in ("Delta_MHz", "placement", "ratio", "delta_eff_kHz", "aom_MHz", "R", "B_G")], tones)
        p.settings = lambda _: fixed
        p.altered = [float(v) for t in tones for v in (t.f_MHz, t.rabi0_MHz)]
    return TR.sites_for(p, x, EN.FAST_TENSOR["nodes"], LEVELS, EN.FAST_TENSOR["step_us"]), float(s.B_G)


def _followed(purity_dB, run, pos, vel, levels, states, times, collect, partners, heating, spread_mG):
    """the atoms of a run through the light: <n> of each at the times, and at the end its position, its velocity, the populations of its state and whether it is still trapped"""
    from . import trajectories as TR
    from .collisions import Collisions, Partners
    from .field_noise import FieldNoise
    from .lattice_photons import LatticePhotons
    (sites, B_G), seed = _light(purity_dB, run % 2, collect), (int(purity_dB), run, int(collect))
    sites.collisions = Collisions(Partners(partners, config.STARTS["default"][0]), seed) if partners and not collect else None
    sites.lattice_photons = LatticePhotons(seed, 1.0)
    sites.field_noise = last = Last([Heating(seed, heating), FieldNoise(seed, B_G=B_G, offset_G=1e-3 * field_mG(run, spread_mG))], times[-1])
    number = np.arange(run * GROUP, run * GROUP + len(pos))
    r = TR.follow(sites, pos, vel, levels, times, TR.seeds("default", number, 1, "one run clean" if collect else "one run"), sublevels=states)
    return dict(n_t=r["n"], pos=last.state["pos"], vel=last.state["vel"], alive=last.state["alive"], pop=last.populations(sites), photons=r["photons"], field_mG=field_mG(run, spread_mG))


def drawn(pop, alive, seed):
    """one sublevel and one axial level for each atom, from the populations of its state"""
    rng, flat, levels = np.random.default_rng((79,) + tuple(int(v) for v in seed)), pop.reshape(len(pop), -1), pop.shape[2]
    g, n = np.zeros(len(pop), int), np.zeros(len(pop), int)
    for k in np.nonzero(alive)[0]:
        g[k], n[k] = divmod(int(rng.choice(flat.shape[1], p=flat[k] / flat[k].sum())), levels)
    return g, n


def cooled(purity_dB, run, atoms, partners=1.4, heating=28.0, spread_mG=10.0):
    """the atoms of loaded() through the cooling, which finds them in the sublevels of F = 2 alike, and then through the light that collects them in |1,-1>: the axial occupation of each during and after the cooling, whether it is still
    trapped, the atoms of |1,-1> in the ground level and above it at the end of the cooling, and the state that the sweep finds, as DRAWN sublevels and levels of each atom"""
    rng, upper, k = np.random.default_rng((76, run)), [g for g in STATES if g[0] == 2], np.arange(LEVELS)
    level = np.array(atoms["level"])
    first = _followed(purity_dB, run, np.array(atoms["pos"]), np.array(atoms["vel"]), level, [upper[i] for i in rng.integers(len(upper), size=len(level))], TIMES_US, False, partners, heating, spread_mG)
    ok = np.nonzero(first["alive"])[0]
    g, n = drawn(first["pop"], first["alive"], (int(purity_dB), run, 1))
    second = _followed(purity_dB, run, first["pos"][ok], first["vel"][ok], n[ok], [STATES[i] for i in g[ok]], np.array([COLLECT_US]), True, 0.0, heating, spread_mG)
    here, C, h = second["alive"], second["pop"][second["alive"]], STATES.index((1, -1))
    draws = [drawn(second["pop"], here, (int(purity_dB), run, 2 + d)) for d in range(DRAWN)]
    return dict(n_t=np.where(np.isfinite(first["n_t"]), first["n_t"], -1.0).tolist(), n=(first["pop"].sum(axis=1) @ k).tolist(), ground=first["pop"][:, :, 0].sum(axis=1).tolist(), trapped=first["alive"].tolist(),
                addressed=[float(first["pop"][:, h, 0].sum()), float(first["pop"][:, h, 1:].sum())], home=float(C[:, h].sum(axis=1).mean()), after=float((C.sum(axis=1) @ k).mean()), field_mG=field_mG(run, spread_mG), atom=ok[here].tolist(), pos=second["pos"][here].tolist(),
                vel=second["vel"][here].tolist(), sublevels=[d[0][here].tolist() for d in draws], levels=[d[1][here].tolist() for d in draws])


# the measurement ------------------------------------------------------------------------------------------------------------------------------------------------------
def heated(levels, time_ms, rate, rng):
    """the axial levels after a time in the lattice, which adds rate quanta per second"""
    k = np.arange(LEVELS)
    Q = np.diag(-(2.0 * k + 1)) + np.diag(k[1:].astype(float), -1) + np.diag(k[1:].astype(float), 1)
    Q[-1, -1] = -float(LEVELS - 1)                                 # no atom leaves the highest level
    P = np.maximum(expm(1e-3 * rate * time_ms * Q), 0)
    return np.array([rng.choice(LEVELS, p=P[:, v] / P[:, v].sum()) for v in levels])


def field_step(run, spread_mG):
    """the field of a run on the grid on which the runs share the propagators of a sweep"""
    return int(np.rint(field_mG(run, spread_mG) / STEP_MG))


def sweep(step, side, nodes=NODES):
    """the sweep over the red (side 1) or the blue sidebands (-1) for the runs of one step of the field: the core of core.raman_cooling with its propagators. The light of the lattice moves the line, and an error of the field moves it by
    -1.4 kHz/mG while the frequency of the drive stays"""
    from . import lattice_raman as L, raman_cooling as RC
    C, cross, phase, depth = L.ellipse(RATIO, INDEX)
    rabi = L.rabi_kHz(1e3 * config.TRAP_POWER_W * (cross * float(jv(1, INDEX))) ** 2)
    L.use(L.arm, phase_deg=phase, depth=depth)
    off = -1.4 * STEP_MG * step
    pulse = L.Sweep(side * FIRST_KHZ + off, rabi, SWEEP_US, side * LAST_KHZ + off, edge=EDGE, steady_kHz=-L.moved_kHz(C), follow=CENTER)
    return RC.Core(4.3, [RC.Pump(2, 3, -25.0, 1, -1, 12.0)], [pulse], home=(1, -1), other=(2, -1), levels=SWEPT_LEVELS, nodes=nodes)          # no pump acts during the sweep


def at_the_sweep(run, state, wait_ms, heating=28.0):
    """the sublevel and the axial level of every atom of cooled() and each of its draws at the sweep, which begins after the wait. The heating during the sweep acts at its middle"""
    n = heated(np.concatenate(state["levels"]), wait_ms + 0.5e-3 * SWEEP_US, heating, np.random.default_rng((80, run, int(wait_ms))))
    return np.concatenate(state["sublevels"]), np.minimum(n, SWEPT_LEVELS - 1)


def counted(core, run, state, wait_ms, heating=28.0):
    """for every atom of cooled() and each of its draws the probability to be in F = 2 after the sweep, and whether it is there before"""
    from . import lowering, raman_cooling as RC
    pos, vel = np.tile(state["pos"], (DRAWN, 1)), np.tile(state["vel"], (DRAWN, 1))
    g, n = at_the_sweep(run, state, wait_ms, heating)
    psi = np.zeros((len(n), RC.NG, SWEPT_LEVELS), complex)
    psi[np.arange(len(n)), g, n] = 1.0
    r = RC.follow(core, [("pulse", 0)], lowering.Atoms(pos, vel, n), [RC.clocked(SWEEP_US)], 45 + run, state=dict(pos=pos, vel=vel, psi=psi, alive=np.ones(len(n), bool)))
    return dict(up=[float(v) for v in np.where(np.isfinite(r["upper"][0]), r["upper"][0], -1.0)], before=[int(STATES[i][0] == 2) for i in g])


def shares(counts, weight=None):
    """the shares of the atoms that are counted in F = 2 after the red sweep, after the blue one and without a sweep, from lists of (counted() of the red sweep, of the blue one) of the runs. weight holds the weight of every atom"""
    red, blue, before = (np.concatenate(v) for v in zip(*[(r["up"], b["up"], r["before"]) for r, b in counts]))
    w = np.ones(len(red)) if weight is None else weight
    return [float(np.average((v + CROSSED * (1 - v))[v >= 0], weights=w[v >= 0])) for v in (red, blue, before)]


def reading(at_once, waited):
    """<n>_R at the end of the cooling from the shares of the runs that sweep at once and after the wait: the straight line through both readings gives the one without the heating"""
    y = [(red - none) / (blue - red) for red, blue, none in (at_once, waited)]
    return y[0] - 1e-3 * (COLLECT_US + 0.5 * SWEEP_US) * (y[1] - y[0]) / WAIT_MS


def summary(runs, turns, at_once, waited, again=400):
    """what the atoms of several runs do and what their counts say. runs is a list of cooled(), turns the ellipses of the light of each (0 or 1), and at_once and waited hold for each of them the pair of counted() of the red and of the
    blue sweep. The two sidebands give <n> of a thermal distribution. odds is the number of atoms above the ground level over the number in it, which would be <n> as well. The atoms of a run share its field and its light. The errors
    therefore come from whole runs drawn again among those with the same ellipses, each with all its atoms and both of its sweeps, or from single atoms when there is one run of a kind"""
    rng, sizes = np.random.default_rng(1), np.array([len(q["n"]) for q in runs])
    n, ground, ok = (np.concatenate([q[k] for q in runs]) for k in ("n", "ground", "trapped"))
    t = np.concatenate([q["n_t"] for q in runs], axis=1)
    here, t = t >= 0, np.where(t < 0, 0.0, t)
    start, run = np.cumsum(np.append(0, sizes)), np.repeat(np.arange(len(runs)), sizes)
    atom = np.concatenate([np.tile(np.array(q["atom"]) + s, DRAWN) for q, s in zip(runs, start)])
    alike = [g for g in (np.nonzero(np.array(turns) == k)[0] for k in (0, 1)) if len(g)]
    few = min(len(g) for g in alike)

    def weights():
        if few < 2:
            return np.bincount(rng.integers(len(n), size=len(n)), minlength=len(n))
        return sum(np.bincount(rng.choice(g, len(g)), minlength=len(runs)) for g in alike)[run]

    def values(w):
        """<n> at the end and at the times, the excited over the ground level, the reading, and the reading over <n>"""
        mean, read = np.sum(w * n * ok) / np.sum(w * ok), reading(shares(at_once, w[atom]), shares(waited, w[atom]))
        return np.concatenate([[mean, np.sum(w * (1 - ground) * ok) / np.sum(w * ground * ok), read, read / mean], (t @ w) / (here @ w)])
    v = values(np.ones(len(n)))
    sem = np.std([values(weights()) for _ in range(again)], axis=0) * (np.sqrt(few / (few - 1)) if few > 1 else 1.0)          # a spread among few runs comes out too small
    return dict(atoms=len(n), runs=len(runs), trapped=float(ok.mean()), n=float(v[0]), sem=float(sem[0]), odds=float(v[1]), odds_sem=float(sem[1]), odds_addressed=float(np.divide(*np.sum([q["addressed"][::-1] for q in runs], axis=0))),
                times_us=TIMES_US.tolist(), n_t=v[4:].tolist(), sem_t=sem[4:].tolist(), home=float(np.mean([q["home"] for q in runs])), after=float(np.mean([q["after"] for q in runs])), at_once=shares(at_once), waited=shares(waited),
                reading=float(v[2]), reading_sem=float(sem[2]), over=float(v[3]), over_sem=float(sem[3]))
