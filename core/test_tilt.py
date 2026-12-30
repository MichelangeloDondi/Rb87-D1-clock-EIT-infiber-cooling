"""Tests of the description of a magnetic field tilted from the fiber axis (core/d1.py): the pairs of couplings that the block model treats
incoherently (Model.raman_detunings) at the stored optima and at a transverse field, the choice of the model by FieldProblem, the coherent
model (CoherentModel) against the block model with the field along the axis, against an independent assembly of its generator, and at the
transverse fields of chapter 7 against the stationary <n> with which it was validated."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import json
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.special import roots_legendre
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from core import d1, structure, trap, manifold as MF  # noqa: E402
from core.checks import report, finish  # noqa: E402

U = trap.depth_MHz()
FOLDERS = {3: "03_d1_manifold", 4: "04_eom_aom", 5: "05_stark_zeeman", 6: "06_second_dark_state", 7: "07_f1_interference"}
BLOCKS = {6: (d1.CLOCK_BLOCK, d1.SECOND_BLOCK), 7: (d1.CLOCK_F1_BLOCK, d1.SECOND_F1_BLOCK)}


def problem(chapter, transverse_G=0.0):
    """the problem of a chapter as its run.py builds it, and the settings of its stored optimum"""
    if chapter in BLOCKS:
        p = d1.FieldProblem(U, blocks=BLOCKS[chapter])
        p.transverse_G = transverse_G
    elif chapter == 5:
        p = d1.CombProblem(d1.Model(d1.Structure(structure.clock_field(U), U)))
    elif chapter == 4:
        p = d1.CombProblem(d1.Model(d1.Structure(0.0, 0.0)))
    else:
        p = d1.IndependentProblem(d1.Model(d1.Structure(0.0, 0.0)))
    x = json.load(open(os.path.join(ROOT, "chapters", FOLDERS[chapter], "results", "optimum.json"), encoding="utf-8"))["refinement"]["x"]
    return p, p.settings(np.array(x))


def stationary(L, start):
    rho = L.stationary(start, MF.SHIFT_US)
    return MF.occupation(L, rho), rho


# 1. with the field along the axis, the pairs of one tone and of the probe and the control that the extension adds lie about a ground
# hyperfine splitting from resonance, so that every stored optimum is accepted and its smallest detuning is that of the pairs of different
# tones, which the pages quote
for chapter in FOLDERS:
    p, s = problem(chapter)
    tones, probe, control = s.tones(p.model)
    pairs = p.model.raman_detunings(tones, probe, control)
    names = {tones[probe].name, tones[control].name}
    added = [abs(r[-1]) for r in pairs if r[0] == r[1] or {r[0], r[1]} == names]
    other = [abs(r[-1]) for r in pairs if not (r[0] == r[1] or {r[0], r[1]} == names)]
    report("chapter %d optimum, field along the axis: the added pairs lie beyond 6 GHz and the smallest detuning is that of different tones"
           % chapter, min(added) > 6000.0 and min(abs(r[-1]) for r in pairs) == min(other),
           "added pairs from %.1f MHz, smallest of all %.3f MHz" % (min(added), min(abs(r[-1]) for r in pairs)))

# 2. a transverse field of 10 mG: the block model refuses the optimum of chapters 6 and 7, the coherent model, which FieldProblem then
# uses, accepts it
for chapter in BLOCKS:
    p, s = problem(chapter, 0.01)
    tones, probe, control = s.tones(p.model)
    block = d1.Model(p.model.S, block=BLOCKS[chapter][0], extra_blocks=BLOCKS[chapter][1:])
    try:
        block.build(tones, probe, control, N=2)
        refused = ""
    except d1.SecularError as err:
        refused = str(err)
    near = min(abs(r[-1]) for r in p.model.raman_detunings(tones, probe, control))
    report("chapter %d optimum with 10 mG across the axis: the block model refuses it, FieldProblem uses the coherent model, which accepts it"
           % chapter, refused != "" and isinstance(p.model, d1.CoherentModel) and near > d1.SECULAR_MIN_MHZ,
           "%s; smallest detuning of the coherent model %.1f MHz" % (refused.split(": ", 1)[-1], near))
p, s = problem(7)
report("FieldProblem uses the block model with the field along the axis", type(p.model) is d1.Model)

# 3. along the axis the coherent model holds the blocks and keeps the couplings of the single ground sublevels in the Hamiltonian, which the
# block model eliminates: the two agree within 0.2 percent
for chapter in BLOCKS:
    p, s = problem(chapter)
    tones, probe, control = s.tones(p.model)
    Lb = p.build(s, 6)
    nb, _ = stationary(Lb, p.initial(Lb, "default"))
    cm = d1.CoherentModel(p.model.S, block=BLOCKS[chapter][0], extra_blocks=BLOCKS[chapter][1:])
    Lc = cm.build(tones, probe, control, 6)
    nc, rho = stationary(Lc, cm.start(Lc, 30.0))
    groups = MF.internal_populations(Lc, rho)
    report("chapter %d optimum, field along the axis: stationary <n> of the coherent and the block model agree within 0.2 percent (N = 6)"
           % chapter, abs(nc / nb - 1) < 2e-3, "%.6e against %.6e, %+.3f percent" % (nc, nb, 100 * (nc / nb - 1)))
    inside = {g for blk in cm.coherent for g in blk["ground"]}
    singles = [g for g in structure.STATES if g not in inside]
    report("chapter %d: the internal populations of the coherent model fall into the groups of the block model, then the excited "
           "sublevels outside the blocks, and sum to one" % chapter,
           [len(g) for g in groups] == [2 + len(blk["excited"]) for blk in cm.coherent] + [1] * len(singles) + [8 - sum(
               len(blk["excited"]) for blk in cm.coherent)] and abs(sum(g.sum() for g in groups) - 1) < 1e-12, "%d groups" % len(groups))


# 4. the generator of the coherent model against an independent assembly, as a sparse matrix on rho.ravel() from Kronecker products and
# solved directly, at the chapter 7 optimum with 10 and 50 mG across the axis, N = 3. Each eliminated tone acts through its excited
# amplitudes c_g = (Omega_g / 2) / (D_g + i (Gamma^2 + 2 Omega_g^2)^(1/2) / 2) from the ground sublevels g of one hyperfine level that it
# drives into one excited sublevel: the light shift [Omega_g^* c_g' + c_g^* Omega_g'] / 4, the decay Gamma c_g^* c_g', and the jumps
# sqrt(Gamma) A_q[e, g''] sum_g c_g |g''><g| with the recoil
def assembled(model, tones, probe, control, N, eta=d1.T.ETA, nodes=8):
    S, mo, states, i = model.S, model.motion, structure.STATES, model.S.g
    n, d = 16, 16 * N
    held = {e[0] for blk in model.coherent for e in blk["excited"]}
    u, w = roots_legendre(nodes)
    pattern = {0: 0.75 * (1 - u ** 2), 1: 0.375 * (1 + u ** 2)}
    ket = lambda a, b: sp.csr_matrix(([1.0], ([a], [b])), shape=(n, n))
    ref = S.Ee[i[model.block["excited"][0]]]
    f = {1: tones[probe].f_MHz, 2: tones[control].f_MHz}
    level = 2 * np.pi * np.array([S.Eg[i[g]] + f[g[0]] - ref for g in states] + [S.Ee[i[e]] - ref for e in states])
    H = sp.kron(sp.diags(level), sp.identity(N)) + sp.kron(sp.identity(n), sp.diags(mo.energies(N)))
    K, jumps, groups = np.zeros((n, n), complex), [], {}

    def emit(source, e, kick):
        """source: {ground or excited index: amplitude}; the jumps into every ground sublevel"""
        for q in (-1, 0, 1):
            for g2 in states:
                b = S.A[q][i[e], i[g2]] ** 2
                if b > 1e-12:
                    A = sum(np.sqrt(b) * c * ket(i[g2], k) for k, c in source.items())
                    jumps.extend(np.sqrt(wk) * sp.kron(A, mo.recoil(N, (kick - uk) * eta)) for uk, wk in zip(u, w * pattern[abs(q)]))
    for j, t in enumerate(tones):
        for g in states:
            for e in states:
                a = S.L[t.q][i[e], i[g]]
                if abs(a) < 1e-12:
                    continue
                Om, D = 2 * np.pi * t.rabi0_MHz * a, 2 * np.pi * (t.f_MHz - S.Ee[i[e]] + S.Eg[i[g]])
                if ((j == probe and g[0] == 1) or (j == control and g[0] == 2)) and e[0] in held:
                    V = sp.kron(ket(8 + i[e], i[g]), 0.5 * Om * mo.recoil(N, t.direction * eta))
                    H = H + V + V.conj().T
                else:
                    groups.setdefault((j, e, g[0]), {})[i[g]] = (Om, 0.5 * Om / (D + 0.5j * np.sqrt(d1.GAMMA ** 2 + 2 * Om ** 2)))
    for (j, e, F), amp in groups.items():
        for ga, (Oa, ca) in amp.items():
            for gb, (Ob, cb) in amp.items():
                H = H + sp.kron(ket(ga, gb), (np.conj(Oa) * cb + np.conj(ca) * Ob) / 4 * sp.identity(N))
                K[ga, gb] += d1.GAMMA * np.conj(ca) * cb
        emit({k: np.sqrt(d1.GAMMA) * c for k, (O, c) in amp.items()}, e, tones[j].direction)
    for e in states:
        K[8 + i[e], 8 + i[e]] = d1.GAMMA
        emit({8 + i[e]: np.sqrt(d1.GAMMA)}, e, 0)
    Heff = sp.csr_matrix(H - 0.5j * sp.kron(sp.csr_matrix(K), sp.identity(N)))
    Id = sp.identity(d)
    G = (-1j * (sp.kron(Heff, Id) - sp.kron(Id, Heff.conj()))).tocoo()
    parts = [G] + [sp.kron(J, J.conj(), format="coo") for J in jumps]
    rows, cols, vals = (np.concatenate([getattr(m, k) for m in parts]) for k in ("row", "col", "data"))
    return sp.csc_matrix((vals, (rows, cols)), shape=(d * d, d * d))


for Bt in (0.01, 0.05):
    p, s = problem(7, Bt)
    tones, probe, control = s.tones(p.model)
    N = 3
    L = p.model.build(tones, probe, control, N)
    n_model, rho = stationary(L, p.model.start(L, 30.0))
    lu = spla.splu(assembled(p.model, tones, probe, control, N))
    x = np.eye(16 * N, dtype=complex).ravel()
    for _ in range(6):
        x = lu.solve(x)
        x = x / np.trace(x.reshape(16 * N, 16 * N))
    r = x.reshape(16 * N, 16 * N)
    pops = np.real(np.diag(r)).reshape(16, N)
    n_direct = float(pops.sum(axis=0) @ np.arange(N) / pops.sum())
    ground = np.abs(np.real(np.diag(rho)).reshape(16, N).sum(axis=1) / np.real(np.trace(rho)) - pops.sum(axis=1) / pops.sum()).max()
    off = np.abs(p.model.shift_matrix - np.diag(np.diag(p.model.shift_matrix))).max() / (2 * np.pi) * 1e3
    report("chapter 7 optimum with %g mG across the axis: the coherent model against an independent assembly of its generator (N = 3)"
           % (1e3 * Bt), abs(n_model / n_direct - 1) < 1e-6 and ground < 1e-9,
           "<n> %.8e against %.8e, sublevel populations within %.1e; largest off-diagonal light shift %.2f kHz" % (n_model, n_direct, ground, off))
    # the decay matrix is the sum of J^dagger J over the jumps of the eliminated scattering and of the spontaneous decay
    Kint = (1j * 2 * (L.Heff - L.H))[::N, ::N]
    JJ = sum(wk * A.conj().T @ A for As, wts, Ms, _ in L.channels for A in As for wk in wts)
    report("chapter 7 optimum with %g mG across the axis: the decay matrix of the model is the sum of J^dagger J over its jumps" % (1e3 * Bt),
           np.abs(Kint - JJ).max() < 1e-12 * np.abs(Kint).max(), "largest difference %.1e of %.1e" % (np.abs(Kint - JJ).max(), np.abs(Kint).max()))
    kinds = p.model.classify(tones, probe, control)
    report("chapter 7 optimum with %g mG across the axis: every coupling is classified, retained exactly where the probe or the control drives "
           "its own Lambda leg to a level that the blocks hold" % (1e3 * Bt),
           len(kinds) == len(p.model.couplings(tones)) and all((k == "retained") == ((j == probe and g[0] == 1) or (j == control and g[0] == 2))
                                                               for (j, g, e), k in kinds.items()),
           "%d retained, %d eliminated" % (sum(k == "retained" for k in kinds.values()), sum(k == "eliminated" for k in kinds.values())))

# 5. at the chapter 7 optimum, N = 6: with the light shifts and the decay of the eliminated tones diagonal, the model reproduces the explicit
# construction of the sixteen sublevels in one frame against which it was validated; their off-diagonal light shifts alone change the
# stationary <n> by the factors 0.98 (10 mG) and 0.51 (50 mG) that a construction with the mean of the two detunings gives; and the stationary
# <n> of the model, with the off-diagonal light shift and decay
for Bt, diagonal, hermitian, full in ((0.01, 5.19437e-03, 0.98, 4.863927e-03), (0.05, 7.88463e-02, 0.51, 3.614051e-02)):
    p, s = problem(7, Bt)
    tones, probe, control = s.tones(p.model)
    n = {}
    for parts in p.model.PARTS:
        L = p.model.build(tones, probe, control, 6, parts=parts)
        n[parts], _ = stationary(L, p.model.start(L, 30.0))
    report("chapter 7 optimum with %g mG across the axis: stationary <n> (N = 6) with diagonal eliminated tones, with their off-diagonal light "
           "shifts, and of the model" % (1e3 * Bt), abs(n["diagonal"] / diagonal - 1) < 3e-4 and abs(n["hermitian"] / n["diagonal"] - hermitian) < 5e-3
           and abs(n["full"] / full - 1) < 3e-4, "%.6e against %.5e, factor %.4f against %.2f, %.6e against %.6e"
           % (n["diagonal"], diagonal, n["hermitian"] / n["diagonal"], hermitian, n["full"], full))
    held = p.held(p.coordinates(s), s.B_G)
    report("FieldProblem.held keeps the model and the transverse field of the problem", p.model.S.tilt > 0 and p.transverse_G == Bt
           and isinstance(p.model, d1.CoherentModel), "tilt %.3f rad after held" % p.model.S.tilt)

# 6. a checkpoint of core.manifold._resumable carries the fingerprint of its jobs (core.manifold.fingerprint): one written for the blocks of
# chapter 6 is rejected for those of chapter 7, for the same jobs, and accepted for its own; and a change of the code, of the parent
# settings, of the start, of the basis or of the sampler of the noise changes the key, so that its checkpoint is rejected as well
import tempfile  # noqa: E402
p6, s6 = problem(6)
p7, s7 = problem(7)
x7 = p7.coordinates(s7)
jobs6, jobs7 = [(p6, x7, 0.0, 0.01)], [(p7, x7, 0.0, 0.01)]
k6, k7 = MF.checkpoint_key(jobs6), MF.checkpoint_key(jobs7)
with tempfile.TemporaryDirectory() as tmp:
    MF.O.save(tmp, "partial.json", dict(key=k6, values={"0": 1.25e-3}))
    path = os.path.join(tmp, "partial.json")
    report("a checkpoint written for another model is rejected, and accepted for its own", k6 != k7 and MF.checkpoint_values(path, k7) == {}
           and MF.checkpoint_values(path, k6) == {0: 1.25e-3}, "configurations %s and %s" % (MF.configuration(p6)["blocks"][0]["excited"],
                                                                                            MF.configuration(p7)["blocks"][0]["excited"]))
fp = MF.fingerprint(jobs7)
changed = {}
saved = (MF.code_hash, MF.NOISE_SAMPLER, dict(MF.O.par.STARTS))
try:
    MF.code_hash = lambda files=MF.CODE: "0" * 40
    changed["code"] = MF.checkpoint_key(jobs7)
    MF.code_hash = saved[0]
    MF.NOISE_SAMPLER = saved[1] + " (another)"
    changed["sampler"] = MF.checkpoint_key(jobs7)
    MF.NOISE_SAMPLER = saved[1]
    MF.O.par.STARTS["default"] = (200.0, 31.0)
    changed["start"] = MF.checkpoint_key(jobs7)
finally:
    MF.code_hash, MF.NOISE_SAMPLER = saved[:2]
    MF.O.par.STARTS.clear()
    MF.O.par.STARTS.update(saved[2])
y7 = np.array(x7, float)
y7[3] += 1.0
changed["parent"] = MF.checkpoint_key([(p7, y7, 0.0, 0.01)])
p7.tilted_levels = 30
changed["basis"] = MF.checkpoint_key([(p7, x7, 0.0, 0.01)])
p7.tilted_levels = None
report("the fingerprint of a checkpoint holds the code, the model, the parent settings, the start, the basis and the sampler, and a change "
       "of each changes the key", set(fp) >= {"code", "configuration", "parents", "start", "sampler"} and len(fp["code"]) == 40
       and all(k != k7 for k in changed.values()) and len(set(changed.values())) == len(changed) and MF.checkpoint_key(jobs7) == k7,
       "keys changed by %s" % ", ".join(sorted(changed)))
# 7. the levels option of run_field and run_field_fixed (tilted_again): the entries of the stored field.json computed across the axis are
# replaced by tilted values times the zero-tilt ratio at their axial field, and every other entry is kept; checked with prescribed values,
# 2e-3 for every tilted node and a zero-tilt ratio of 1.5, without computing or writing anything
import copy  # noqa: E402
directory = os.path.join(ROOT, "chapters", FOLDERS[7], "results")
p, s = problem(7)
stored = MF.O.load(directory, "field.json")
for fixed in (False, True):
    sets, entries, jobs, keys = MF.tilted_plan(p, directory, 20, fixed=fixed)
    values = {k: 2e-3 if k[0] == "tilted" else (1.5e-3 if k[3] is None else 1e-3) for k in keys}
    field = MF.tilted_rescaled(copy.deepcopy(stored), p, 20, entries, values, fixed)
    new, old = (field["fixed"], stored["fixed"]) if fixed else (field, stored)
    tilted = [r for r in new["transverse"] if r["B_t_mG"] > 0]
    averages = new["averages"] if fixed else [a for q in new["noise"].values() for a in q["averages"]]
    before = old["averages"] if fixed else [a for q in old["noise"].values() for a in q["averages"]]
    kept = all(a["axial"] == b["axial"] for a, b in zip(averages, before)) and [r for r in new["transverse"] if r["B_t_mG"] == 0] == \
        [r for r in old["transverse"] if r["B_t_mG"] == 0] and (fixed or all(field[k] == stored[k] for k in ("wide", "fine", "finest")))
    report("the levels option%s: every tilted entry is its value times the zero-tilt ratio and carries its levels, every other entry is kept"
           % (" of run_field_fixed" if fixed else " of run_field"),
           all(abs(r["n_10ms"] - 3e-3) < 1e-15 and r["levels"] == 20 for r in tilted) and all(abs(a["isotropic"] - 3e-3) < 1e-15 and
           a["isotropic_levels"] == 20 for a in averages) and kept and new["tilted"]["levels"] == 20 and len(jobs) == len(keys),
           "%d tilted transverse points, %d averages, %d evaluations" % (len(tilted), len(averages), len(jobs)))

# the pages and the field figure show the entries across the axis only when tilted_again has recorded the coherent model for both
# protocols (core.pages.tilt_coherent): the study of chapter 7 with the record for both protocols passes, and the same study with
# the record for one protocol or for none fails
from core import pages  # noqa: E402
import copy  # noqa: E402
stored7 = json.load(open(os.path.join(ROOT, "chapters", FOLDERS[7], "results", "field.json"), encoding="utf-8"))
plain = {k: v for k, v in stored7.items() if k != "tilted"}
plain["fixed"] = {k: v for k, v in stored7["fixed"].items() if k != "tilted"}
marked = copy.deepcopy(plain)
marked["tilted"], marked["fixed"]["tilted"] = dict(levels=20), dict(levels=20)
half = copy.deepcopy(plain)
half["tilted"] = dict(levels=20)
report("tilt_coherent admits a field study only with the record of the coherent model for both protocols",
       not pages.tilt_coherent(plain) and pages.tilt_coherent(marked) and not pages.tilt_coherent(half))
n7 = json.load(open(os.path.join(ROOT, "chapters", FOLDERS[7], "results", "optimum.json"), encoding="utf-8"))["n_10ms"]
report("the README clause on the field noise is along the fiber without the record and in each of the three directions with it",
       "along the fiber" in pages.noise_clause(plain, n7) and "in each of the three directions" in pages.noise_clause(marked, n7),
       pages.noise_clause(marked, n7))
held_plain, held_marked = pages.held_difference(plain), pages.held_difference(marked)
report("the comparison of the two protocols leaves out the transverse scan without the record and compares it with it",
       "transverse" not in held_plain and "transverse" in held_marked)
finish()
