"""Quantum trajectories of the master equation (chapter 10), with the radial recoil of each spontaneous photon.

The generator of a chapter (core.lindblad.BlockLindblad) is unraveled into pure-state trajectories. The state of one atom is a vector psi
in one block b of the generator, of the internal sublevels of that block times the axial levels. Between jumps it evolves under the
non-Hermitian Hamiltonian H_b - i K_b / 2 of the block, propagated exactly through its eigendecomposition, and its squared norm decays at
the total rate <psi|K_b|psi>. When the norm falls to a uniform random number r, a jump happens: each jump term (target, A, kernel) of the
generator and each node k of its recoil kernel, with the weight w_k and the axial recoil operator M_k, is chosen with the probability
w_k ||(A (x) M_k) psi||^2 / <psi|K_b|psi>, the state becomes the normalized (A (x) M_k) psi in the target block, and the remaining
probability, that of a recoil above the kept axial levels, removes the atom. The ensemble average over trajectories reproduces the master
equation, which is the check of the unraveling.

Each kernel node is an emission direction of cosine u_k on the fiber axis (core.d1._kernels), so each jump gives the atom, besides the axial
recoil already in M_k, a transverse momentum hbar k (1 - u_k^2)^1/2; averaged over the direction of the radial motion, its radial energy
grows by E_R (1 - u_k^2), with E_R the recoil energy of one 795 nm photon. The absorbed photons travel along the axis and give no transverse
momentum. The radial energy of each trajectory is accumulated in this way.
"""
import os
import numpy as np
from scipy.special import roots_legendre
from . import constants as C, d1, motion as MO

def recoil_uK():
    """the recoil energy of one 795 nm photon, h^2 / (2 m lambda^2), in uK"""
    lam = C.D1["wavelength_nm"] * 1e-9
    return (C.H / lam) ** 2 / (2 * C.MASS) / C.KB * 1e6


class Unraveling:
    """the pure-state unraveling of a BlockLindblad L, built from the inputs it keeps"""

    def __init__(self, L, nodes=d1.EMISSION_NODES):
        self.L = L
        blocks, _, _, jumps, kernels, N = L.inputs
        self.N, self.n = N, blocks
        self.u = roots_legendre(nodes)[0]
        self.kernels = [(np.asarray(w, float), np.asarray(Ms, complex)) for w, Ms in kernels]
        self.channels = {}
        for t, s, A, q in jumps:
            self.channels.setdefault(s, []).append((t, np.atleast_2d(np.asarray(A, complex)), q))
        self.K = [np.asarray(Kb, complex) for Kb in L.inputs[2]]

    def propagate(self, b, psi, dt):
        lam, S, Si = self.L._eig[b]
        return S @ (np.exp(-1j * lam * dt) * (Si @ psi))

    def jump(self, b, psi, rng):
        """(target block, new state, cosine of the emitted photon) of a jump from psi in block b, or None for a loss"""
        total = float(np.real(np.vdot(psi, self.K[b] @ psi)))
        options, probs = [], []
        P = psi.reshape(self.n[b], self.N)
        for t, A, q in self.channels.get(b, []):
            w, Ms = self.kernels[q]
            AP = A @ P                                                   # (n_target, N)
            for kk in range(len(w)):
                phi = AP @ Ms[kk].T
                p = w[kk] * float(np.real(np.vdot(phi, phi)))
                if p > 0:
                    options.append((t, kk, phi))
                    probs.append(p)
        probs = np.array(probs) / total
        x = rng.random()
        c = np.cumsum(probs)
        i = int(np.searchsorted(c, x))
        if i >= len(options):
            return None
        t, kk, phi = options[i]
        v = phi.ravel()
        return t, v / np.linalg.norm(v), float(self.u[kk])

    def trajectory(self, b, psi, times, rng, max_jumps=100000):
        """<n> at the given times (nan after a loss), the number of jumps and the radial energy gained (in units of E_R)"""
        out = np.full(len(times), np.nan)
        t0, jumps, radial = 0.0, 0, 0.0
        r = rng.random()
        level = np.tile(np.arange(self.N), self.n[b])
        i = 0
        while i < len(times) and jumps < max_jumps:
            # the next grid time, or the jump before it
            phi = self.propagate(b, psi, times[i] - t0)
            if np.vdot(phi, phi).real > r:
                p = np.abs(phi) ** 2
                out[i] = float(p @ level / p.sum())
                i += 1
                continue
            lo, hi = 0.0, times[i] - t0
            for _ in range(60):                                          # the jump time, by bisection on the decaying norm
                mid = 0.5 * (lo + hi)
                v = self.propagate(b, psi, mid)
                if np.vdot(v, v).real > r:
                    lo = mid
                else:
                    hi = mid
            psi = self.propagate(b, psi, hi)
            t0 += hi
            res = self.jump(b, psi, rng)
            if res is None:
                return out, jumps, radial
            b, psi, u = res
            level = np.tile(np.arange(self.N), self.n[b])
            jumps += 1
            radial += 1 - u ** 2
            r = rng.random()
        return out, jumps, radial


def initial(L, model, T_axial_uK, rng, motion=None):
    """a pure initial state drawn from the thermal start: |1,-1> and an axial level drawn from the thermal distribution"""
    b, i = model.where[("ground", (1, -1))]
    p = MO.thermal(motion or model.motion, L.N, T_axial_uK)
    n = int(rng.choice(L.N, p=p))
    psi = np.zeros(L.n[b] * L.N, complex)
    psi[i * L.N + n] = 1.0
    return b, psi


COUNT, CHUNKS = 400, 10        # trajectories per orbit and start, in chunks run in parallel


def _chunk(args):
    problem, start, k, x, times, count, seed = args
    from . import parameters as par
    orbit = problem.cloud[start]["sites"][k]
    s = problem.settings(np.asarray(x))
    L = orbit.build(s)
    U = Unraveling(L)
    rng = np.random.default_rng(seed)
    p = orbit.thermal(par.STARTS[start][1])
    b, i = orbit._model.where[("ground", (1, -1))]
    out = []
    for _ in range(count):
        psi = np.zeros(L.n[b] * L.N, complex)
        psi[i * L.N + int(rng.choice(L.N, p=p / p.sum()))] = 1.0
        out.append(U.trajectory(b, psi, times, rng))
    return out


def run_trajectories(problem, previous, directory, count=COUNT, chunks=CHUNKS, workers=None, starts=None):
    """count trajectories of each orbit of each start whose optimum exists in the results folder previous (core.cloud.OrbitProblem), at that optimum,
    with the master-equation <n>(t) of the same orbit; written to trajectories.json"""
    from multiprocessing import Pool
    from . import manifold as MF, optimize as O, parameters as par
    times = np.array([t for t in O.CURVE_TIMES_US if t > 0])
    out = dict(times_us=times.tolist(), recoil_uK=recoil_uK(), starts={})
    with Pool(workers or MF.WORKERS) as pool:
        for start in [st for st in (starts or par.STARTS) if os.path.exists(os.path.join(previous, O.filename("optimum", st)))]:
            x = O.load(previous, O.filename("optimum", start))["refinement"]["x"]
            c = problem.cloud[start]
            jobs = [(problem, start, k, x, times, count // chunks, 1000 * k + j + 100000 * list(par.STARTS).index(start))
                    for k in range(len(c["sites"])) for j in range(chunks)]
            results = pool.map(_chunk, jobs, chunksize=1)
            master = pool.starmap(MF.evolution, [(orbit, problem.settings(np.asarray(x)), list(times), start, True) for orbit in c["sites"]])
            orbits = []
            for k, orbit in enumerate(c["sites"]):
                rows = [r for part in results[k * chunks:(k + 1) * chunks] for r in part]
                n = np.array([r[0] for r in rows])
                kept = ~np.isnan(n)
                mean = np.array([np.nanmean(n[:, j]) for j in range(len(times))])
                sem = np.array([np.nanstd(n[:, j]) / np.sqrt(max(kept[:, j].sum(), 1)) for j in range(len(times))])
                orbits.append(dict(E_uK=orbit.E_uK, N=orbit.N, mean=mean.tolist(), sem=sem.tolist(), master=list(map(float, master[k][0])),
                                   kept=kept.mean(axis=0).tolist(),
                                   lost=float(1 - kept[:, -1].mean()), jumps=[int(r[1]) for r in rows], radial=[float(r[2]) for r in rows],
                                   final=[float(v) for v in n[:, -1]], samples=n[:5].tolist()))
            # the cloud is the mean over the atoms still trapped, as in core.manifold.after and evolution: each orbit weighted by its
            # initial weight times the fraction of its trajectories (or of its master-equation trace) still trapped at each time
            w = np.asarray(c["weights"], float)
            kept_traj = np.array([o["kept"] for o in orbits])
            kept_master = np.array([master[k][3] for k in range(len(orbits))])
            share = w[:, None] * kept_traj / (w[:, None] * kept_traj).sum(axis=0)
            share_m = w[:, None] * kept_master / (w[:, None] * kept_master).sum(axis=0)
            out["starts"][start] = dict(weights=list(map(float, w)), orbits=orbits,
                                        mean=list(np.einsum("kt,kt->t", share, np.array([o["mean"] for o in orbits]))),
                                        sem=list(np.sqrt(np.einsum("kt,kt->t", share ** 2, np.array([o["sem"] for o in orbits]) ** 2))),
                                        master=list(np.einsum("kt,kt->t", share_m, np.array([o["master"] for o in orbits]))))
    O.save(directory, "trajectories.json", out)
