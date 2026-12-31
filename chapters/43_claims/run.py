"""The computations of chapter 43. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py mapping    results/mapping.json   the speeds of the atoms of each axial level after the lattice is lowered around them, for several times of the ramp and temperatures across the core
    python run.py held       results/held.json      the atoms that the guide of one beam holds, and the share of the excited atoms among them over that of all the atoms
    python run.py pulse      results/pulse.json     the share of the atoms that a swept Raman pulse moves against their velocity, for several powers at the atom, and what it counts of each level
    python run.py reading    results/reading.json   what this measurement reads of the clouds of the study, with errors of the ramp, of the pulse and of its frequency and with the noise of the lattice
    python run.py known      results/known.json     the share of the excited atoms from the reading of the cloud and of the same cloud after a known step of the lattice, with the same errors
    python run.py estimators results/estimators.json the reading of five estimators over the true value in the 64 apparatus of chapter 35
    python run.py limits     results/limits.json    the uncertainty of the share of the excited atoms from the train of chapter 35, from the velocities and from both, against the number of atoms
    python run.py order      results/order.json     the error of a difference between two settings in a laboratory that drifts, for four orders of the runs
    python run.py tone       results/tone.json      the design with a further tone that shifts the two sublevels of its pair apart, while only the frequency of the probe is set again: the moving cloud and an atom at rest
    python run.py free       results/free.json      the lowest estimate of every other setting while the further tone holds the shift of the pair at zero, and the moving clouds there
    python run.py again      results/again.json     three of these lights on an atom held at three distances from the axis, in core.d1 and in the independent core.product_states
    python run.py headline   results/headline.json  the uncertainty of the share of the excited atoms with 1e5 atoms, for the map of the chapters

Every part is stored in units/ and read back by a run that was stopped. RUN_WORKERS sets the number of processes (default 8)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from functools import lru_cache
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import numpy as np                                                 # noqa: E402
from core import band_mapping as B, keep, level_rates as LR, optimize as O, shelving as SH, storage, trap          # noqa: E402

RESULTS, UNITS = os.path.join(HERE, "results"), os.path.join(HERE, "units")
OTHERS = os.path.dirname(HERE)
WORKERS = int(os.environ.get("RUN_WORKERS", "8"))
LEVELS, RAMPS_US, CUTS = 6, (500.0, 1000.0, 2000.0, 3000.0, 5000.0), (1.0, 1.1, 1.25, 1.4, 1.6, 1.8)
PATHS, PARTS, ACROSS_UK = 2400, 24, (120.0, 160.0, 200.0, 240.0, 280.0)          # the atoms of each lowering, in parts of their own, and their temperatures across the core
EDGE = np.linspace(0.0, 8.0, 321)                                  # the bins of the velocities, in recoils
# the two windows of the reading: the speeds (recoils) between which the frequency sweeps, the peak Rabi frequency (kHz) and the time (us) of a pulse. The first one counts the atoms of n = 1 and the second one those of n = 2 and
# above. In each window one pulse takes the atoms that move up and a second one those that move down
WINDOWS = ((1.6, 1.92, 1.0, 6000.0), (2.15, 5.5, 2.5, 6000.0))
RAMP_US = 2000.0


def folder(number):
    return os.path.join(OTHERS, next(f for f in sorted(os.listdir(OTHERS)) if f.startswith("%d_" % number)), "results")


def _histogram(job):
    """the speeds of the atoms of each level after the lowering, summed over the atoms of one part that the guide holds, and the number of these atoms. Without a temperature the atom stays on the axis"""
    time_us, T_uK, part = job
    H, rng = np.zeros((LEVELS, len(EDGE) - 1)), np.random.default_rng([43, part])
    if T_uK is None:
        steps = int(round(time_us / B.CORE_STEP_US))
        paths, q = [B.exponential((np.arange(steps) + 0.5) / steps)], 80
    else:
        seen, r = B.falling(PATHS // PARTS, time_us, T_uK=T_uK, seed=430 + part, guide="constant")
        paths, q = list(seen[:, r < trap.core_radius_um()].T), 8
    for seen in paths:
        v, w = B.along(seen, LEVELS, q, 0.5 if T_uK is None else rng.random())
        H += np.stack([np.histogram(np.abs(v), EDGE, weights=x)[0] for x in w])
    return H.tolist(), len(paths)


def mapping():
    cases = [(time, None) for time in RAMPS_US] + [(time, 200.0) for time in RAMPS_US] + [(RAMP_US, T) for T in ACROSS_UK if T != 200.0]
    jobs = [(time, T, part) for time, T in cases for part in range(PARTS if T else 1)]
    with Pool(WORKERS) as pool:
        got = keep.unit(UNITS, "mapping", [jobs, EDGE.tolist(), PATHS, LEVELS, "guide of one beam"], lambda: pool.map(_histogram, jobs, chunksize=1))
    centers, rows = 0.5 * (EDGE[1:] + EDGE[:-1]), []
    for time, T in cases:
        mine = [g for g, q in zip(got, jobs) if q[:2] == (time, T)]
        held = sum(n for _, n in mine)
        H = np.sum([h for h, _ in mine], axis=0) / held
        rows.append(dict(time_us=time, T_uK=T, held=held / PATHS if T else 1.0, atoms=held, histogram=H.tolist(), beyond={"%g" % c: H[:, centers > c].sum(axis=1).tolist() for c in CUTS}))
        print("%4.1f ms, %s: %.2f of the atoms held, of n = 0 and 1 beyond" % (1e-3 * time, "on the axis" if T is None else "%g uK" % T, rows[-1]["held"]), {k: np.round(v[:2], 4).tolist() for k, v in rows[-1]["beyond"].items()}, flush=True)
    O.save(RESULTS, "mapping.json", dict(recoil_mm_s=1e3 * B.RECOIL_M_S, doppler_kHz=float(B.doppler_kHz(1.0)), edges=EDGE.tolist(), rows=rows))


def lowered_to(time_us=RAMP_US, T_uK=200.0):
    """levels x speeds, the histograms of the atoms that the guide holds, linear in the temperature between those of ACROSS_UK"""
    rows = O.load(RESULTS, "mapping.json")["rows"]
    at = {q["T_uK"]: np.array(q["histogram"]) for q in rows if q["time_us"] == time_us}
    if T_uK is None or T_uK in at:
        return at[T_uK]
    T = float(np.clip(T_uK, ACROSS_UK[0], ACROSS_UK[-1]))
    k = min(int(np.searchsorted(ACROSS_UK, T)), len(ACROSS_UK) - 1)
    a, b = ACROSS_UK[k - 1], ACROSS_UK[k]
    return at[a] + (at[b] - at[a]) * (T - a) / (b - a)


def held_atoms():
    """P(n >= 1) of the atoms that the guide holds over that of all the atoms, for the cloud of the design of chapter 13 at each temperature across the core: from the levels of its atoms at each distance from the axis
    and the part of the atoms at this distance that stays"""
    from core import ensemble as EN, storage
    tone = next(q for q in O.load(folder(13), "final.json")["lines"]["D2"]["rows"] if q["name"] == "second tone on the EOM")
    J, out = np.array(tone["joint"]["1,-1"]), []
    for T in ACROSS_UK:
        def compute():
            pos, _, _ = storage.thermal_atoms("default", 4000, 43, T)
            _, r = B.falling(4000, RAMP_US, T_uK=T, guide="constant")
            ring = np.clip(np.searchsorted(EN.RADII_UM, np.hypot(*pos.T), side="right") - 1, 0, len(EN.RADII_UM) - 1)
            stay = r < trap.core_radius_um()
            return dict(held=float(stay.mean()), ring=[float(stay[ring == k].mean()) if (ring == k).any() else 0.0 for k in range(len(EN.RADII_UM))])
        q = keep.unit(UNITS, "held_%g" % T, [T, RAMP_US, 4000], compute)
        s = np.array(q["ring"])[:, None]
        ratio = float((s * J)[:, 1:].sum() / (s * J).sum() / (J[:, 1:].sum() / J.sum()))
        out.append(dict(T_uK=T, held=q["held"], ring=q["ring"], over=ratio))
        print("%g uK: the guide holds %.3f of the atoms, with %.3f times the share of excited atoms" % (T, q["held"], ratio), flush=True)
    def strong():
        """the same lowering while the lower beam grows to four times its power, so that the guide keeps the whole depth and every atom"""
        seen, r = B.falling(400, RAMP_US, seed=431, guide="raised")
        H, rng = np.zeros((LEVELS, len(EDGE) - 1)), np.random.default_rng(432)
        for x in seen.T:
            v, w = B.along(x, LEVELS, 8, rng.random())
            H += np.stack([np.histogram(np.abs(v), EDGE, weights=y)[0] for y in w])
        return dict(held=float(np.mean(r < trap.core_radius_um())), histogram=(H / seen.shape[1]).tolist())
    raised = keep.unit(UNITS, "raised", [RAMP_US, 400, LEVELS, EDGE.tolist()], strong)
    centers, H = 0.5 * (EDGE[1:] + EDGE[:-1]), np.array(raised["histogram"])
    raised["beyond"] = {"%g" % c: H[:, centers > c].sum(axis=1).tolist() for c in CUTS}
    print("a guide of the whole depth holds %.3f of the atoms, of n = 0 and 1 beyond 1.6 recoils" % raised["held"], np.round(raised["beyond"]["1.6"][:2], 4).tolist(), flush=True)
    O.save(RESULTS, "held.json", dict(edges_um=np.array(EN.RADII_UM).tolist(), rows=out, raised=raised))


def swept(v, window, power=1.0, shift_kHz=0.0):
    """the share of the atoms of the speeds v (recoils) that the two swept pulses of a window move"""
    start, end, rabi_kHz, time_us = window
    a, b = B.doppler_kHz(start), B.doppler_kHz(end)
    one = lambda s: B.transferred(s * B.doppler_kHz(np.asarray(v, float)) - 0.5 * (a + b) - shift_kHz * s, rabi_kHz, time_us, b - a, power=power)
    up, down = one(1.0), one(-1.0)
    return up + down - up * down


def pulse():
    v = np.linspace(0.0, 6.0, 1501)                              # fine enough for the oscillations of a weak pulse
    jobs = [(1.0, 0.0), (0.7, 0.0), (0.5, 0.0), (1.0, 1.0), (1.0, -1.0)]
    out = dict(v=v.tolist(), windows=[list(w) for w in WINDOWS], curves=[dict(power=p, shift_kHz=s, moved=[swept(v, w, p, s).tolist() for w in WINDOWS]) for p, s in jobs])
    for c, (p, s) in zip(out["curves"], jobs):
        c["counted"] = counted(p, s).tolist()
        print("power %.1f, frequency off by %+.0f kHz: counted of n = 0 to %d" % (p, s, LEVELS - 1), np.round(c["counted"], 4).tolist(), flush=True)
    O.save(RESULTS, "pulse.json", out)


# the clouds and what the two measurements read of them ---------------------------------------------------------------------------------------------------------
def tail(n, P0):
    """the populations of the axial levels of a cloud with the mean n and the share P0 in the ground level: a geometric tail"""
    out = 1 - P0
    r = max(1 - out / n, 0.0)
    P = np.array([P0] + [out * (1 - r) * r ** (j - 1) for j in range(1, LEVELS)])
    return P / P.sum()


def clouds():
    """{name: (<n>, the share in the ground level)} of the clouds that the chapter reads: that of the design to build now (chapter 14), that of a program of chapter 38 and that after ten cycles of Raman pulses"""
    now = next(q for q in O.load(folder(14), "equal.json")["rows"] if q["name"] == DESIGN and q["extinction_dB"] is None)
    later = O.load(folder(38), "clouds.json")
    after = next(q for q in O.load(folder(37), "after.json")["rows"] if q["case"] == "modulators" and q["eit_us"] == 1e4)
    n_after = after["n"][after["times_us"].index(200.0)]
    out = {"design to build now": (now["n_window"], now["P0"])}
    q = later["D2 stretched"]["default, ramp"]
    out["stretched pair with a program"] = (q["n_window"], q["P0"])
    out["after ten cycles of pulses"] = (n_after, 1 - n_after)
    return out


@lru_cache(maxsize=None)
def counted(power=1.0, shift_kHz=0.0, T_uK=200.0):
    """windows x levels, the share of the atoms of each level that the pulses of each window count, of those that the guide holds"""
    H, centers = lowered_to(RAMP_US, T_uK), 0.5 * (EDGE[1:] + EDGE[:-1])
    return np.stack([H @ swept(centers, w, power, shift_kHz) for w in WINDOWS])


NOISE_dBc = (-130.0, -120.0)                                       # of the relative phase of the lattice beams, flat over the frequencies that the ramp passes


def shaken(L_dB):
    """the quanta that the shaking of the lattice adds during the ramp: the rate of core.level_rates.push_rate falls with the third power of the axial frequency, the root of the depth"""
    u = (np.arange(2000) + 0.5) / 2000
    return float(LR.push_rate(L_dB) * RAMP_US * np.mean(B.exponential(u) ** 1.5))


TRAIN = dict(counted=0.94, background=0.0036)                       # of chapter 35: what the train counts of the excited atoms and what the Raman beams scatter


def both(P, c):
    """P(n >= 1) from the counts of the two windows of a cloud with the populations P, less those of the ground level, with the factors of the simulated measurement for n = 1 and for n = 2"""
    exact = counted()
    s = c[:, :len(P)] @ P - exact[:, 0]
    return float(s[0] / exact[0, 1] + s[1] / exact[1, 2])


def reading():
    exact, rows = counted(), []
    wrong = {"power 0.7": counted(0.7), "power 0.85": counted(0.85), "frequency +0.3 kHz": counted(1.0, 0.3), "frequency -0.3 kHz": counted(1.0, -0.3), "160 uK": counted(T_uK=160.0), "240 uK": counted(T_uK=240.0)}
    for name, (n, P0) in clouds().items():
        P = tail(n, P0)
        s = exact @ P
        rows.append(dict(cloud=name, n=n, P1=1 - P0, counts=s.tolist(), over=both(P, exact) / (1 - P0), background=float(P[0] * exact[:, 0].sum() / s.sum()), wrong={k: both(P, c) / (1 - P0) for k, c in wrong.items()},
                         shaken={"%g" % L: shaken(L) for L in NOISE_dBc}))
        print("%-32s P(n >= 1) %.4f, counted" % (name, 1 - P0), np.round(s, 5).tolist(), "read over the true value %.3f, from the ground level %.1f percent of the counts" % (rows[-1]["over"], 100 * rows[-1]["background"]),
              {k: round(v, 3) for k, v in rows[-1]["wrong"].items()}, flush=True)
    print("shaken", rows[0]["shaken"], "counted", np.round(exact, 4).tolist(), flush=True)
    O.save(RESULTS, "reading.json", dict(counted=exact.tolist(), rows=rows))


# a known excitation -------------------------------------------------------------------------------------------------------------------------------------------------
STEPS_RAD = (0.1, 0.2, 0.3)                                        # of the phase of one lattice beam, which moves every site by the same distance within a small part of the axial period
TEMPERATURES_UK, POWERS_OFF = (160.0, 200.0, 240.0), (0.96, 1.0, 1.04)          # across the core and of the lattice, of the cloud whose reading is analyzed with 200 uK and the nominal power


@lru_cache(maxsize=None)
def moved(step_rad, T_uK=200.0, power=1.0):
    """the probabilities (from n, to m) of the axial levels after the sites have moved by step_rad / 2 k_t, over the atoms of a thermal cloud at T_uK"""
    pos, _, _ = storage.thermal_atoms("default", 4000, T_uK=T_uK)
    share = trap.profile(np.hypot(pos[:, 0], pos[:, 1]))
    grid = np.linspace(share.min(), share.max(), 9)
    M = np.stack([B.displaced(LEVELS, power * float(p), step_rad) for p in grid])          # by the exact states of the site at each depth
    return np.array([[np.interp(share, grid, M[:, n, m]).mean() for m in range(M.shape[2])] for n in range(M.shape[1])])


def solved(ratio, D):
    """P(n >= 1) of Eq. (43.2) from the ratios S'_j / S_j of the counts of the two windows, for the probabilities D of the step between the levels"""
    M = np.array([[D[n, 0], D[n, 1], D[n, 2:].sum()] for n in range(3)])
    A = np.array([[ratio[0] - M[1, 1] + M[0, 1], M[0, 1] - M[2, 1]], [M[0, 2] - M[1, 2], ratio[1] - M[2, 2] + M[0, 2]]])
    return float(np.linalg.solve(A, M[0, 1:]).sum())


def share(P, c, step, T_uK=200.0, power=1.0, measured=1.0):
    """P(n >= 1) from the counts S of the two windows for a cloud with the populations P and from the counts S' for the same cloud after a step of the lattice. With the levels in the groups 0, 1 and 2 and above the groups become
    P' = P M, and the unknown factor of each window drops out of S'_j / S_j = P'_j / P_j. These two equations are linear in P_1 and P_2. The analysis takes 200 uK across the core and the depth measured, over the nominal one,
    whatever T_uK and power the cloud has, and it subtracts the few atoms of the ground level that the simulated measurement counts"""
    D = moved(step, T_uK, power)
    wide = np.concatenate([c, np.repeat(c[:, -1:], max(D.shape[1] - c.shape[1], 0), axis=1)], axis=1)
    s0, s1 = wide[:, :len(P)] @ P, wide @ (P @ D[:len(P)])           # above the background of the beams, which runs far from every line give
    D, dark = moved(step, 200.0, measured), counted()[:, 0]
    return solved((s1 - dark * D[0, 0]) / (s0 - dark), D)


def known():
    """the share of the excited atoms from two readings, of the cloud and of the same cloud after a step of the lattice, without the factor of the simulated measurement"""
    rows, dark = [], scattered()
    wrong = {"exact": counted(), "power 0.7": counted(0.7), "power 0.85": counted(0.85), "frequency +0.3 kHz": counted(1.0, 0.3), "frequency -0.3 kHz": counted(1.0, -0.3)}

    for name, (n, P0) in clouds().items():
        P = tail(n, P0)
        for step in STEPS_RAD:
            one = {k: share(P, c, step) / (1 - P[0]) for k, c in wrong.items()}
            one.update({"%g uK" % T: share(P, counted(T_uK=T), step, T) / (1 - P[0]) for T in TEMPERATURES_UK if T != 200.0})
            one.update({"lattice %+.0f percent" % (100 * (w - 1)): share(P, wrong["exact"], step, 200.0, w) / (1 - P[0]) for w in POWERS_OFF if w != 1.0})
            rows.append(dict(cloud=name, step_rad=step, added=float(1 - moved(step)[0, 0]), over=one))
            print("%-32s step %.1f rad, %.3f added:" % (name, step, rows[-1]["added"]), {k: round(v, 3) for k, v in one.items()}, flush=True)
    O.save(RESULTS, "known.json", dict(rows=rows))


# five estimators in the apparatus of chapter 35 ---------------------------------------------------------------------------------------------------------------------
SWEEP_ERROR_kHz, STEP_RAD = 0.3, 0.2                               # rms of the frequency of the swept pulses, and the step of the lattice in the measurement


def _velocities(job):
    """the count of the swept pulses in one apparatus over P(n >= 1), and the share that the analysis with the step of the lattice gives, over the true one"""
    n, P1, raman, shift, T, depth = job
    q = O.load(RESULTS, "held.json")["rows"]
    more = lambda x: float(np.interp(x, [r["T_uK"] for r in q], [r["over"] for r in q]))          # the excited atoms among those that the guide holds, over all of them. The analysis takes the value at 200 uK
    P, c = tail(n * more(T), 1 - P1 * more(T)), counted(raman, shift, T)
    return both(P, c) / P1 / more(200.0), share(P, c, STEP_RAD, T, depth, depth) / P1 / more(200.0)          # the axial frequency at the axis is measured, the temperature across the core is not


def estimators():
    """the reading of each estimator over the true value. The true value is that of the atoms in the sublevel that the pulses address, after the light that empties the other sublevels, and "every atom" compares it
    with the whole cloud at the end of the cooling"""
    done, unknown, out, rng = O.load(folder(35), "trials.json")["clouds"], O.load(folder(35), "apparatus.json")["clouds"], {}, np.random.default_rng(431)
    for design, q in done.items():
        n, P1 = (np.array([a[k] for a in unknown[design]]) for k in ("n_home", "P1_home"))
        jobs = [(n[k], P1[k], a["raman"], SWEEP_ERROR_kHz * rng.standard_normal(), a["T_uK"], trap.depth_MHz(a["power_W"], a["radius_um"]) / trap.depth_MHz()) for k, a in enumerate(unknown[design])]
        with Pool(WORKERS) as pool:
            v = np.array(keep.unit(UNITS, "estimators_" + design.replace(" ", "_"), [jobs, STEP_RAD, "measured depth", "atoms of the addressed sublevel", "held by the guide", RAMP_US, WINDOWS], lambda: pool.map(_velocities, jobs, chunksize=1)))
        out[design] = {"ratio of the sidebands": (np.array(q["exact"]["spectrum"]) / n).tolist(), "train, <n>": (np.array(q["exact"]["train"]) / n).tolist(), "train, P1": (np.array(q["exact"]["train"]) / P1).tolist(),
                       "velocities, P1": v[:, 0].tolist(), "velocities with a step, P1": v[:, 1].tolist(), "every atom": (P1 / np.array(q["truth"]["P1"])).tolist()}
        for name, x in out[design].items():
            low, mid, high = np.quantile(x, (0.16, 0.5, 0.84))
            print("%-14s %-28s reading over the true value %.3f, 68 percent from %.3f to %.3f, half width %.1f percent" % (design, name, mid, low, high, 50 * (high - low) / mid), flush=True)
    O.save(RESULTS, "estimators.json", dict(step_rad=STEP_RAD, sweep_error_kHz=SWEEP_ERROR_kHz, over=out))


# what a number of atoms can state -----------------------------------------------------------------------------------------------------------------------------------
ATOMS = tuple(float(x) for x in np.logspace(3, 7, 17))
SHARES = (0.60, 0.35, 0.05)                                        # of the atoms in the runs with the pulses, with the pulses far from every line and with all the atoms counted (chapter 35)
SHARES_STEP = (0.48, 0.35, 0.05, 0.12)                             # the same for the velocities, with the runs after the step of the lattice
STEADY = 0.05                                                      # the part of the background that changes between the runs


def spread(one):
    """the relative spread of the share from the velocities and the step for a cloud (a row of known.json at STEP_RAD): 15 percent less light at the atom, 0.3 kHz in the frequency of the sweep and 40 uK in the
    temperature across the core, as independent errors"""
    w = one["over"]
    return float(np.sqrt((w["power 0.85"] - w["exact"]) ** 2 + ((w["frequency +0.3 kHz"] - w["frequency -0.3 kHz"]) / 2) ** 2 + ((w["160 uK"] - w["240 uK"]) / 2) ** 2) / w["exact"])


def scattered():
    """the share of the atoms that the Raman beams of the two swept pulses scatter, as for the train: it grows with the area of the pulses"""
    area = sum(2e-3 * np.pi * rabi_kHz * time_us * 0.9 * 2 for _, _, rabi_kHz, time_us in WINDOWS)          # the envelope of each sweep rises and falls over a tenth of its time
    return float(SH.scattering() * area)


def uncertainty(P1, atoms, counts, background, spread, step=None):
    """the relative uncertainty of P(n >= 1) from the counting of the atoms and from the errors of the factor and of the background. With step the factor comes from runs that count this share of the atoms after a step
    of the lattice"""
    a, b = (SHARES if step is None else SHARES_STEP)[:2]
    s = counts * P1 + background
    counting = np.sqrt(s * (1 - s) / (a * atoms) + background * (1 - background) / (b * atoms)) / (counts * P1)
    factor = 0.0 if step is None else np.sqrt((1 - step) / (step * SHARES_STEP[3] * atoms))
    return float(np.sqrt(counting ** 2 + factor ** 2 + spread ** 2 + (STEADY * background / (counts * P1)) ** 2))


def limits():
    q, steps, rows = O.load(RESULTS, "reading.json"), O.load(RESULTS, "known.json")["rows"], []
    dark, noise, over = scattered(), sum(c[0] for c in q["counted"]), O.load(RESULTS, "estimators.json")["over"]
    width = {design: float((np.quantile(x["train, P1"], 0.84) - np.quantile(x["train, P1"], 0.16)) / (2 * np.median(x["train, P1"]))) for design, x in over.items()}          # of the train over the apparatus
    for r in q["rows"]:
        P1, one = r["P1"], next(x for x in steps if x["cloud"] == r["cloud"] and x["step_rad"] == STEP_RAD)
        train = [uncertainty(P1, N, TRAIN["counted"], TRAIN["background"], width["D2 stretched" if "stretched" in r["cloud"] else "D2 tone"]) for N in ATOMS]
        seen = sum(r["counts"]) * (1 - r["background"]) / P1       # of each excited atom
        speed = [uncertainty(P1, N, seen, dark + noise, spread(one), one["added"] * seen) for N in ATOMS]
        both = [float((a ** -2 + b ** -2) ** -0.5) for a, b in zip(train, speed)]
        rows.append(dict(cloud=r["cloud"], n=r["n"], P1=P1, spread=spread(one), train=train, speed=speed, both=both))
        k = [ATOMS.index(x) for x in (1e4, 1e5, 1e6)]
        print("%-32s with 1e4, 1e5 and 1e6 atoms: train" % r["cloud"], np.round([train[i] for i in k], 3).tolist(), "velocities", np.round([speed[i] for i in k], 3).tolist(), "both", np.round([both[i] for i in k], 3).tolist(), "spread %.3f" % spread(one), flush=True)
    print("scattered by the swept pulses %.4f" % dark, flush=True)
    O.save(RESULTS, "limits.json", dict(atoms=ATOMS, shares=SHARES, shares_step=SHARES_STEP, scattered=dark, train_spread=width, rows=rows))


# the order of the runs ----------------------------------------------------------------------------------------------------------------------------------------
RUNS, CYCLE_S, TRIALS = 240, 1.05, 4000                            # of a comparison of two settings, half of them each
DRIFTS = {"line": 0.2, "walk": 0.2, "wave": 0.1}                   # of the reading, relative: a line over an hour, a random walk with this rms after an hour, and a wave of 20 minutes with this amplitude
NOISE = 0.06                                                       # of one run: the counting of about 290 atoms (chapter 41)


def orders(rng):
    """{name: the setting (0 or 1) of each run}"""
    half = RUNS // 2
    return {"one setting after the other": np.repeat([0, 1], half), "in blocks of ten": np.tile(np.repeat([0, 1], 10), RUNS // 20), "in turn": np.tile([0, 1], half), "in turn, forth and back": np.tile([0, 1, 1, 0], RUNS // 4), "at random": rng.permutation(np.repeat([0, 1], half))}


def order():
    rng, t = np.random.default_rng(43), np.arange(RUNS) * CYCLE_S / 3600
    names = list(orders(rng))
    err = {kind: {n: [] for n in names} for kind in ("counting", "line", "walk", "wave", "all")}
    for _ in range(TRIALS):
        parts = dict(line=DRIFTS["line"] * rng.choice([-1, 1]) * t, walk=DRIFTS["walk"] * np.cumsum(rng.standard_normal(RUNS)) * np.sqrt(CYCLE_S / 3600), wave=DRIFTS["wave"] * np.sin(2 * np.pi * (3 * t + rng.random())))
        parts["counting"], parts["all"] = np.zeros(RUNS), sum(parts.values())
        noise = NOISE * rng.standard_normal(RUNS)
        for name, s in orders(rng).items():
            for kind, d in parts.items():
                y = d + noise
                err[kind][name].append(y[s == 1].mean() - y[s == 0].mean())
    out = {kind: {n: float(np.std(v)) for n, v in q.items()} for kind, q in err.items()}
    for kind, q in out.items():
        print("%-9s" % kind, {n: round(v, 4) for n, v in q.items()}, flush=True)
    O.save(RESULTS, "order.json", dict(runs=RUNS, cycle_s=CYCLE_S, drifts=DRIFTS, noise=NOISE, rms=out))


# a further tone that tests the motion across the core -------------------------------------------------------------------------------------------------------------------
DESIGN, APART_MHZ, UNIT_MHZ = "D2 clock, EOM", 3000.0, 60.0        # the light of the design, the distance of the further tone from the control and the reduced Rabi frequency at which its shift is computed first
TARGETS, CLOUDS_AT = (-0.2, 0.0, 0.2, 0.4, 0.6, None, 1.0, 1.2, 1.4, 1.6), (0.0, 0.4, None, 1.2, 1.6)          # S / omega_z of Eq. (34.1) in the light with the tone, None for the light without it
PROBE_KHZ, FINE_KHZ, TONE_DB, TONE_CLOUDS = np.arange(-120.0, 121.0, 30.0), (-20.0, -10.0, 10.0, 20.0), (None, 20.0), 4


def toned_light(dB, phase, rabi, probe_kHz):
    """the settings and the tones of the design with a further tone of the reduced Rabi frequency rabi (MHz) below the control, above it for a negative one, and with the frequency of the probe moved by probe_kHz while every power stays"""
    from core import optima as OPT
    y = np.array(next(r["y"] for r in O.load(folder(14), "equal.json")["rows"] if r["name"] == DESIGN and r["extinction_dB"] == dB), float)
    y[2], y[3] = y[2] - probe_kHz, y[3] + probe_kHz                  # the power of the control follows from the sum of both
    q = OPT.frozen(DESIGN, y, dB, phase)
    control = q["tones"][0]
    if rabi:
        q["tones"].append(dict(control, name="shifting tone", f_MHz=control["f_MHz"] - np.sign(rabi) * APART_MHZ, rabi0_MHz=abs(rabi), opposite=0.0))
    return y, q


def terms_of(y, q, dB):
    """the terms of Eq. (34.1) at the settings y with the tones q"""
    from core import narrow, optima as OPT
    p, _ = OPT.point(DESIGN, y, dB)
    s = OPT.thawed(p, q).settings(None)
    return narrow.of(p.model_at(s.B_G), list(s.fixed), 1, 0, *narrow.PAIRS["clock"], "D2", s.B_G, p.tensor)


def seen(dB, rabi, probe_kHz):
    """the terms of Eq. (34.1) in this light"""
    return terms_of(*toned_light(dB, 0, rabi, probe_kHz), dB)


def _toned(job):
    """the lowest estimate against the frequency of the probe, of the moving cloud or of an atom at rest on the axis"""
    from core import optima as OPT
    dB, target, rest = job
    own, rabi = seen(dB, 0.0, 0.0), 0.0
    if target is not None:                                         # the shift grows with the power
        wish = target * own["axial_kHz"] - own["others_kHz"]
        each = seen(dB, np.sign(wish) * UNIT_MHZ, 0.0)["others_kHz"] - own["others_kHz"]
        rabi = float(np.sign(wish) * UNIT_MHZ * np.sqrt(wish / each))
    by_tone = seen(dB, rabi, 0.0)["others_kHz"] - own["others_kHz"]          # the frequency of the probe follows it first
    more = dict({k: v for k, v in OPT.FINE.items() if k != "count"}, rest_um=0.0) if rest else OPT.FINE

    def value(x):
        n = []
        for phase in (0,) if dB is None else (0, 1):
            y, q = toned_light(dB, phase, rabi, x - by_tone)
            p, at = OPT.point(DESIGN, y, dB, phase)
            try:
                n.append(min(float(LR.Estimate(OPT.thawed(p, q), at, "default", **more).mean()), 5.0))
            except (ValueError, np.linalg.LinAlgError):
                return np.inf
        return float(np.mean(n))
    scan = {float(x): value(x) for x in PROBE_KHZ}
    best = min(scan, key=scan.get)
    scan.update({best + d: value(best + d) for d in FINE_KHZ})
    best = min(scan, key=scan.get)
    return dict(extinction_dB=dB, target=target, rest=rest, rabi_MHz=rabi, moved_kHz=by_tone, probe_kHz=best - by_tone, n=scan[best], scan=sorted(scan.items()), terms=seen(dB, rabi, best - by_tone))


def _toned_cloud(job):
    from core import optima as OPT
    dB, phase, r, k = job
    y, q = toned_light(dB, phase, r["rabi_MHz"], r["probe_kHz"])
    return OPT.cloud(UNITS, "tested_%s_%s_%d_%d" % (dB, r["target"], phase, k), DESIGN, y, k, dB, phase, tones=q)


def tone():
    jobs = [(dB, target, rest) for dB in TONE_DB for rest in (False, True) for target in TARGETS]
    phases = lambda dB: (0,) if dB is None else (0, 1)
    with Pool(WORKERS) as pool:
        rows = pool.map(_toned, jobs, chunksize=1)
        clouds = [(r["extinction_dB"], phase, r, k) for r in rows if not r["rest"] and r["target"] in CLOUDS_AT for phase in phases(r["extinction_dB"]) for k in range(TONE_CLOUDS // len(phases(r["extinction_dB"])))]
        got = pool.map(_toned_cloud, clouds, chunksize=1)
    for r in rows:
        mine = [g["n_window"] for c, g in zip(clouds, got) if c[2] is r]
        if mine:
            r.update(n_window=float(np.mean(mine)), sem_window=float(np.std(mine, ddof=1) / np.sqrt(len(mine))))
        print("%s dB, %s: S = %.2f omega_z, estimate %.4f%s" % (r["extinction_dB"], "at rest" if r["rest"] else "cloud", r["terms"]["others_kHz"] / r["terms"]["axial_kHz"], r["n"], ", clouds %.4f +- %.4f" % (r["n_window"], r["sem_window"]) if mine else ""), flush=True)
    O.save(RESULTS, "tone.json", dict(apart_MHz=APART_MHZ, rows=rows))


FREE_DB, FREE_STARTS, FREE_SEARCHES, FREE_CLOUDS = (None, 20.0), 1024, 6, 4          # of the stage free: the extinction ratios, the settings that are tried first, the searches from the best of them, and the clouds


def without_shift(y, dB, phase=0):
    """the settings and the tones of the light of one laser at the settings y with the further tone whose power makes S of Eq. (34.1) vanish. The frequency of the probe follows the shift by this tone, and every power stays"""
    from dataclasses import replace
    from core import narrow, optima as OPT
    p, x = OPT.point(DESIGN, y, dB)                                # one power of the tone for both phases of the ellipse
    s = p.settings(x)
    model = p.model_at(s.B_G)
    tones, probe, control = s.tones(model)
    added = lambda rabi: dict(name="shifting tone", f_MHz=tones[control].f_MHz - np.sign(rabi) * APART_MHZ, rabi0_MHz=abs(rabi), opposite=0.0)
    S = lambda *more: narrow.of(model, list(tones) + [replace(tones[control], **m) for m in more], probe, control, *narrow.PAIRS["clock"], "D2", s.B_G, p.tensor)["others_kHz"]
    own = S()
    side = -np.sign(own) * UNIT_MHZ
    rabi = float(side * np.sqrt(-own / (S(added(side)) - own)))
    y = np.array(y, float)
    y[2], y[3] = y[2] - own, y[3] + own                             # as in toned_light()
    q = OPT.frozen(DESIGN, y, dB, phase)
    q["tones"].append(dict(q["tones"][0], **added(rabi)))
    return y, q, rabi


@np.errstate(invalid="ignore")
def _free(job):
    """the estimate at the settings y while the further tone holds S at zero, or nan where the model refuses them. The coarse one looks at one phase of the ellipse"""
    from core import optima as OPT
    y, dB, coarse = job
    n, how = [], dict(count=8, pairs=(1, 4)) if coarse else OPT.FINE
    try:
        for phase in (0,) if dB is None or coarse else (0, 1):
            p, x = OPT.point(DESIGN, y, dB, phase)
            if hasattr(p, "accepts") and not p.accepts(x):
                return np.nan
            z, q, _ = without_shift(y, dB, phase)
            p, x = OPT.point(DESIGN, z, dB, phase)
            n.append(min(float(LR.Estimate(OPT.thawed(p, q), x, "default", **how).mean()), 5.0))
    except (ValueError, np.linalg.LinAlgError):
        return np.nan
    return float(np.mean(n))


def _free_cloud(job):
    from core import optima as OPT
    y, dB, phase, k = job
    z, q, _ = without_shift(y, dB, phase)
    return OPT.cloud(UNITS, "free_%s_%d_%d" % (dB, phase, k), DESIGN, z.tolist(), k, dB, phase, tones=q)


def free():
    """The light of one laser without the shift that F' = 3 supplies. At every setting of the search the further tone cancels S, so that the lowest estimate is that of the best light without it. The searches start from settings
    of the whole range, then from the light found at the other extinction ratio and from that of chapter 14 at 25 G"""
    from concurrent.futures import ThreadPoolExecutor
    from scipy.stats import qmc
    from core import optima as OPT
    from core.search import descent
    lower, upper, steps = (np.array(v, float) for v in OPT.box(DESIGN)[1:])
    rows, box = [], [lower.tolist(), upper.tolist(), steps.tolist()]
    with Pool(WORKERS) as pool:
        def value(points, dB, coarse=False):
            return np.array(pool.map(_free, [(np.clip(y, lower, upper).tolist(), dB, coarse) for y in points], chunksize=1))

        def descend(starts, dB):
            with ThreadPoolExecutor(len(starts)) as side_by_side:
                ends = side_by_side.map(lambda s: descent(lambda points: np.log(value(points, dB)), np.array(s, float), lower, upper, steps, rounds=30)[:2], starts)
                return sorted(((float(np.exp(f)), y.tolist()) for y, f in ends), key=lambda q: q[0])

        def search(dB):
            design = np.array(next(r["y"] for r in O.load(folder(14), "equal.json")["rows"] if r["name"] == DESIGN and r["extinction_dB"] == dB), float)

            def compute():
                near = [design + np.array([a, 0, d, -d, 0, 0, 0, 0]) for a in (-0.25, 0.0, 0.25) for d in (0.0, 60.0)]
                points = near + list(qmc.scale(qmc.Sobol(len(lower), seed=43).random(FREE_STARTS), lower, upper))
                v = value(points, dB, True)
                order = [points[i] for i in np.argsort(np.where(np.isfinite(v), v, 99.0))[:80]]
                w, starts = value(order, dB), []
                for i in np.argsort(np.where(np.isfinite(w), w, 99.0)):
                    if len(starts) < FREE_SEARCHES and all(np.max(np.abs(order[i] - s) / steps) > 6 for s in starts):
                        starts.append(order[i])
                found = descend(starts, dB)
                return dict(y=found[0][1], n=found[0][0], ends=[f for f, _ in found], tried=int(np.isfinite(v).sum()))
            return keep.unit(UNITS, "free_search_%s" % dB, [design.tolist(), dB, FREE_STARTS, FREE_SEARCHES] + box, compute)
        first = {dB: search(dB) for dB in FREE_DB}
        for dB in FREE_DB:
            starts = [first[dB]["y"]] + [q["y"] for other, q in first.items() if other != dB] + [OPT.HIGH_FIELD]
            n, y = keep.unit(UNITS, "free_again_%s" % dB, [starts, dB] + box, lambda: descend(starts, dB)[0])
            phases = (0,) if dB is None else (0, 1)
            got = pool.map(_free_cloud, [(y, dB, phase, k) for phase in phases for k in range(FREE_CLOUDS // len(phases))], chunksize=1)
            c, (z, tones, rabi) = [g["n_window"] for g in got], without_shift(y, dB)
            rows.append(dict(extinction_dB=dB, y=y, n=n, first=first[dB]["n"], ends=first[dB]["ends"], tried=first[dB]["tried"], rabi_MHz=rabi, terms=terms_of(z, tones, dB), n_window=float(np.mean(c)), sem_window=float(np.std(c, ddof=1) / np.sqrt(len(c))),
                             photons=float(np.mean([g["photons"] for g in got]))))
            print("%s dB: estimate %.4f (from the whole range %.4f), clouds %.4f +- %.4f, at %s" % (dB, n, first[dB]["n"], rows[-1]["n_window"], rows[-1]["sem_window"], np.round(y, 3).tolist()), flush=True)
    O.save(RESULTS, "free.json", dict(apart_MHz=APART_MHZ, rows=rows))


AGAIN_UM, AGAIN_LEVELS, AGAIN_UK, AGAIN_US = (0.0, 8.5, 13.0), 4, 10.0, 1e4          # of the stage again: the distances, the axial levels, the axial temperature at the start and the time


def _again(job):
    """<n> of an atom held at a distance from the axis in the light of a row of tone.json, from the master equation of core.d1 and from core.product_states, which shares only the measured constants with it"""
    from dataclasses import replace
    from core import cloud, manifold as MF, optima as OPT, product_states as PS
    r, r_um = job
    y, q = toned_light(None, 0, r["rabi_MHz"], r["probe_kHz"])
    p, x = OPT.point(DESIGN, y)
    p = OPT.thawed(p, q)
    p.every_path = True
    s, site = p.settings(x), cloud.Site(p, r_um)
    tones, probe, control = s.tones(p.model_at(s.B_G))
    here, model, along = [replace(t, rabi0_MHz=np.sqrt(site.p) * t.rabi0_MHz) for t in tones], site.model(s), np.array([0.0, 0.0, 1.0])
    L = model.build(here, probe, control, AGAIN_LEVELS, eta=site.eta, nodes=4, secular=False)
    first = float(MF.occupation(L, L_after(L, model.start(L, AGAIN_UK, state=(1, -1)))))
    G, levels, vg, n = PS.generator("D2", s.B_G * along, p.U_MHz * site.p, PS.tones(here), probe, control, AGAIN_LEVELS)
    return dict(target=r["target"], r_um=r_um, core=first, second=float(PS.cool(G, levels, n, PS.names(vg, along), (1, -1), AGAIN_UK, AGAIN_US)["n"]))


def L_after(L, rho, steps=5):
    """the state after AGAIN_US, in equal steps"""
    for _ in range(steps):
        rho = L.evolve_quick(rho, AGAIN_US / steps, order=12, tol=1e-9)
    return rho


def again():
    rows = [r for r in O.load(RESULTS, "tone.json")["rows"] if r["extinction_dB"] is None and not r["rest"] and r["target"] in (0.0, None, 1.6)]
    with Pool(WORKERS) as pool:
        got = pool.map(_again, [(r, r_um) for r in rows for r_um in AGAIN_UM], chunksize=1)
    for q in got:
        print("S target %s, %4.1f um: %.4f and %.4f" % (q["target"], q["r_um"], q["core"], q["second"]), flush=True)
    O.save(RESULTS, "again.json", dict(levels=AGAIN_LEVELS, start_uK=AGAIN_UK, time_us=AGAIN_US, rows=got))


def headline():
    """the uncertainty of the share of the excited atoms of the design to build now with 1e5 atoms, for the figure of the chapters"""
    q = O.load(RESULTS, "limits.json")
    r = next(r for r in q["rows"] if r["cloud"] == "design to build now")
    O.save(RESULTS, "headline.json", dict(n_10ms=r["both"][int(np.argmin(np.abs(np.array(q["atoms"]) - 1e5)))], start="default", label="error %s", what="the relative uncertainty of the share of the excited atoms of the design to build now from two measurements with 1e5 atoms"))


STAGES = dict(mapping=mapping, held=held_atoms, pulse=pulse, reading=reading, known=known, estimators=estimators, limits=limits, order=order, tone=tone, free=free, again=again, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
