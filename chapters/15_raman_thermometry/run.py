"""The computations of chapter 15. Each stage writes files in results/, which plots.py and checks.py read:

    python run.py design        results/design.json    the Raman pulse for the cloud of chapter 10: its transition, its background, the atoms that it needs and its tolerances
    python run.py clouds        results/clouds.json    what the pulse reads of the eight final clouds of chapters 11 to 13, with atoms held and moving
    python run.py spectra       results/spectra.json   the transfer against the detuning before the cooling and for two of these clouds
    python run.py headline      results/headline.json  what the pulse reads over <n> of all the atoms, for the map of the chapters

core/raman.py holds the pulse, its spectrum and its background. RUN_WORKERS sets the number of processes (default 10).
"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import sys
from multiprocessing import Pool
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.dirname(ROOT))
from core import cloud, constants as K, ensemble as EN, optimize as O, orbits as OB, trap          # noqa: E402
from core.raman import (AREA_SCAN, BACKGROUND_POINTS, BIAS_LIMIT, BLUE_TRANSFER, DESIGN, DETUNINGS_GHZ, EDGE_KHZ, PRECISION, PULSE_LEVELS, PULSE_STEPS,
                        RAMAN_DETUNING_GHZ, REACH_NBAR, RESIDUALS, SAMPLE_KHZ, TABLE_MS, TARGET_NBAR, TAU_US, TRAJECTORIES, TRANSITIONS, after, before, below_d1,
                        blackman, detection, finite_points, joint_cloud, moving_pulse, parametric, raman_design, raman_wavelength_nm, reach, reach_points,
                        sample_points, shift_tolerance, sites, spectrum, spread_readings, start_weights, tail_readings)          # noqa: E402

RESULTS = os.path.join(HERE, "results")
OPTIMUM = os.path.join(ROOT, "10_trajectories", "results", "optimum.json")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
SPECTRA = (("D2", "second tone, clock field"), ("D1", "no pump, near zero field"))          # the design of chapter 13 and the model system


def design():
    """the pulse of the design and what limits its reading, for the cloud of chapter 10: its spectra in the weak limit, the transition and its background against the
    detuning, the atoms per point, the tolerance on the field, the effect of hot atoms and the noise of the lattice"""
    with open(OPTIMUM, encoding="utf-8") as f:
        opt = json.load(f)
    radii, levels, p, eta = sites()
    first = np.array([E[1] - E[0] for E in levels])
    second = np.array([E[2] - E[0] if len(E) > 2 else np.nan for E in levels])     # the transition n = 0 -> 2 of a modulated depth
    ok = np.isfinite(second)
    out = {"tau_us": TAU_US, "eta_R": float(eta[0]), "omega_z_kHz": float(trap.axial_frequency_kHz()),
           "omega_z_cut_kHz": float(np.interp(cloud.cut_radius_um(), radii, first)), "nu02_kHz": float(second[0]),
           "nu02_cut_kHz": float(np.interp(cloud.cut_radius_um(), radii[ok], second[ok])),
           "carrier_leak": float(blackman(TAU_US, [np.interp(cloud.cut_radius_um(), radii, first)])[0])}
    paths, w = start_weights("default")                            # the radial periods over the atoms of the cloud
    T = np.array([q["period_us"] for q in paths])
    order = np.argsort(T)
    cum = np.cumsum(w[order]) / w.sum()
    out["radial_period_us"] = [float(T[order][np.searchsorted(cum, x)]) for x in (0.1, 0.5, 0.9)]
    spectra = {}
    for name, (W, pops) in (("before", before()), ("after", after())):
        s = spectrum(W, pops)
        red_side, blue_side = s["delta_kHz"] < -EDGE_KHZ, s["delta_kHz"] > EDGE_KHZ
        keep = slice(0, None, 4)                                         # the spectrum on a 1 kHz grid, which the figure draws
        spectra[name] = dict(delta_kHz=s["delta_kHz"][keep].round(2).tolist(), S=[float("%.4g" % x) for x in s["S"][keep]])
        out[name] = dict(nbar=s["nbar"], ratio=s["ratio"], nbar_R=s["nbar_R"], bias=s["nbar_R"] / s["nbar"] - 1,
                         red_peak=float(s["S"][red_side].max()), blue_peak=float(s["S"][blue_side].max()),
                         carrier_peak=float(s["S"].max()))
    a = out["after"]
    with open(TRAJECTORIES, encoding="utf-8") as f:
        traj = json.load(f)
    a.update(nbar_chapter=float(traj["n_10ms"]), share_1m1=float(opt["internal_10ms"][0][0]))   # block 0, level 0 of the layout: |1,-1>
    A_weak = 2 * np.sqrt(BLUE_TRANSFER / a["blue_peak"])                # the area that transfers BLUE_TRANSFER at the blue peak by Eq. (1)
    cloud_after = after()
    pts = sample_points()
    A = brentq(lambda area: finite_points(*cloud_after, area, pts).max() - BLUE_TRANSFER, A_weak, 2 * A_weak, xtol=1e-3)
    P_r = (A / 2) ** 2 * a["red_peak"]
    design = dict(raman_design(below_d1(RAMAN_DETUNING_GHZ), DESIGN, A), detuning_GHz=RAMAN_DETUNING_GHZ)
    out["budget"] = dict(blue_transfer=BLUE_TRANSFER, pulse_area=float(A), pulse_area_weak=float(A_weak), red_transfer=float(P_r), design=DESIGN,
                         mean_profile=float(np.sum(cloud_after[0] * p)),   # the scattering of the mean atom relative to one on the axis
                         first_spacing_kHz=float(first[0]), pulse_levels=PULSE_LEVELS,
                         raman_peak_kHz=float(A / (0.42 * TAU_US * 1e-6) / (2 * np.pi) * 1e-3), precision=PRECISION,
                         residuals=list(RESIDUALS), sample_kHz=list(SAMPLE_KHZ), background_points=BACKGROUND_POINTS, bias_limit=BIAS_LIMIT,
                         field_kHz_per_mG=float(K.MU_B_MHZ_PER_G), depth_kHz=float(1e3 * trap.depth_MHz()),
                         eta_microwave=float(out["eta_R"] / 2 * raman_wavelength_nm() * 1e-9 * K.GROUND_HFS_MHZ * 1e6 / K.C),
                         wavelength_nm=float(raman_wavelength_nm()), **design)
    out["detunings"] = [dict({name: raman_design(below_d1(D), name, A) for name in TRANSITIONS}, detuning_GHz=D) for D in DETUNINGS_GHZ]
    grid = np.geomspace(10.0, 3000.0, 31)
    out["detuning_curve"] = dict(detuning_GHz=grid.tolist(), **{name: [raman_design(below_d1(D), name, A)["background"] for D in grid]
                                                                for name in TRANSITIONS})

    deltas = np.concatenate([-pts, pts])
    atoms = lambda q: (q["sigma_unit"] / (PRECISION * q["nbar_R"])) ** 2

    def row(label, cloud, tolerance=False):
        """the reading of one cloud: in the weak limit from its spectrum, and with the pulse propagated (finite_points), which the page
        quotes. With tolerance, the shift of every line that biases the reading by BIAS_LIMIT (shift_tolerance)"""
        s = spectrum(*cloud)
        f = finite_points(*cloud, A, deltas)
        red, blue = f[:len(pts)], f[len(pts):]
        r = dict(label=label, nbar=s["nbar"], red_points=red.tolist(), blue_points=blue.tolist())
        if tolerance:
            r["shift"] = shift_tolerance(cloud, A)
        for eps in RESIDUALS:
            f0 = design["background"] + eps
            q = reach_points(red, blue, f0)
            weak = reach(s, A, f0)
            n = atoms(q)                                                # the background points count BACKGROUND_POINTS n f0 atoms
            r["eps_%g" % eps] = dict(q, atoms_per_point=n, atoms_per_point_weak=atoms(weak), nbar_R_weak=weak["nbar_R"],
                                     background_counts=BACKGROUND_POINTS * n * f0, background_zero=float((1 - f0) ** (BACKGROUND_POINTS * n)))
        return r
    out["reach"] = [row("prediction", cloud_after, True)] + [row("%g" % x, after(x), True) for x in TARGET_NBAR]
    out["detection"] = detection(out["reach"], design["background"])
    out["spread"] = spread_readings(A)
    out["tail"] = tail_readings(A, float(traj["n_10ms"]), float(opt["P0_10ms"]))
    out["reach_curve"] = [row("%g" % x, after(x)) for x in REACH_NBAR]
    scan = []
    for area in sorted(AREA_SCAN + (float(A),)):                    # the scattering grows with the area at a fixed detuning
        f = finite_points(*cloud_after, area, deltas)
        q = reach_points(f[:len(pts)], f[len(pts):], design["background"] * area / A + RESIDUALS[1])
        scan.append(dict(area=area, blue_peak=float(f[len(pts):].max()), red_peak=float(f[:len(pts)].max()), nbar_R=q["nbar_R"],
                         atoms_per_point=atoms(q), axis_01=float(np.sin(area * eta[0] * np.exp(-eta[0] ** 2 / 2) / 2) ** 2)))
    out["area_scan"] = scan
    pred = out["reach"][0]                                           # the transfers of the propagated pulse at the highest points
    out["budget"].update(red_transfer_weak=out["budget"]["red_transfer"], red_transfer=max(pred["red_points"]),
                         blue_transfer_pulse=max(pred["blue_points"]))
    t = np.array(opt["times_us"]) * 1e-3
    n_t, sem_t = np.array(opt["n_t"]), np.array(opt["sem_t"])
    out["spectra"] = spectra
    out["table"] = [dict(t_ms=x, nbar=float(np.interp(x, t, n_t)), sem=float(np.interp(x, t, sem_t))) for x in TABLE_MS]
    out["lost_10ms"], out["P0_10ms"] = opt["lost_10ms"], opt["P0_10ms"]
    out["parametric"] = parametric()
    write("design.json", out)


def final_clouds():
    """[(line, name, summary of core.ensemble with its joint record)] of the final clouds of chapters 11, 12 and 13"""
    load = lambda chapter, name: json.load(open(os.path.join(os.path.join(ROOT, chapter), "results", name), encoding="utf-8"))
    points = load("11_d2_line", "cloud.json")["points"]
    out = [(k[:2], {"D1": "no pump, near zero field", "D1 high": "no pump, high field", "D2 low": "no pump, near zero field",
                                               "D2 high": "no pump, high field"}[k], q["cloud"]) for k, q in points.items()]
    for chapter, names in (("12_pump_laser", {"pump, clock field": "pump laser, clock field"}), ("13_second_drive", {"second tone on the EOM": "second tone, clock field"})):
        for line, q in load(chapter, "final.json")["lines"].items():
            out += [(line, names[r["name"]], r) for r in q["rows"] if r["name"] in names and r.get("start", "|1,-1>") == "|1,-1>"]
    return out


MOVING_ATOMS = 120                     # the atoms of the comparison of moving and held ones (moving_readings)


def _radii(pos, vel, steps=PULSE_STEPS):
    """the distances from the axis at the middle of the steps of the pulse of an atom of the lattice ground level, at pos (um) and vel (um/us) at the middle of the pulse"""
    dt, sides = TAU_US / steps, []
    for sign in (-1.0, 1.0):
        q, v, r = np.array([pos], float), sign * np.array([vel], float), []
        a = OB.acceleration(q, np.zeros(1))
        for _ in range(steps // 2):
            r.append(float(np.hypot(*(q + 0.5 * dt * v)[0])))
            v += 0.5 * dt * a
            q += dt * v
            a = OB.acceleration(q, np.zeros(1))
            v += 0.5 * dt * a
        sides.append(r)
    return np.array(sides[0][::-1] + sides[1])


def _both(job):
    """the transfers of one atom at the points of both sidebands, held at its distance at the middle of the pulse and moving: (that distance, held, moving)"""
    pos, vel, A = job
    r, pts = float(np.hypot(*pos)), sample_points()
    d = np.concatenate([-pts, pts])
    return r, moving_pulse(np.full(PULSE_STEPS, r), A, d), moving_pulse(_radii(pos, vel), A, d)


def moving_readings(final, A):
    """for each cloud of final_clouds() the reading of MOVING_ATOMS atoms that move across the fiber during the pulse over that of the same atoms held at their distance at its
    middle. The atoms are drawn from the start of the clouds, whose radial motion the light does not cool, and carry the axial levels of |1,-1> of their ring of the cloud"""
    cld = EN.cloud(4400, "thermometry")
    per = cld.weights[cld.atom] / cld.counts[cld.atom]
    pick = np.random.default_rng(5).choice(len(cld), size=MOVING_ATOMS, replace=False, p=per / per.sum())
    with Pool(WORKERS) as pool:
        res = pool.map(_both, [(cld.pos[i], cld.vel[i], A) for i in pick], chunksize=1)
    ring = np.clip(np.digitize([q[0] for q in res], EN.RADII_UM) - 1, 0, len(EN.RADII_UM) - 1)
    K, out = len(sample_points()), []
    for _, _, q in final:
        joint = np.asarray(q["joint"]["1,-1"], float)[:, :PULSE_LEVELS]
        P = joint[ring] / np.bincount(ring, minlength=len(joint))[ring][:, None]          # the atoms of each ring share its population
        f = [np.einsum("adn,an->d", np.array([r[k] for r in res]), P) for k in (1, 2)]
        held, moving = (x[:K].sum() / (x[K:].sum() - x[:K].sum()) for x in f)
        out.append(float(moving / held))
    return out


DELAY_US, DELAY_ATOMS = 1000.0, 2200   # the time between the end of the cooling and the pulse, in which the field rises, and the atoms of the estimate


def delayed_readings(final, A):
    """for each cloud of final_clouds() its reading after DELAY_US in the dark over that at the end of the cooling. The atoms move across the core and keep their axial levels,
    those of |1,-1> in their ring at the end of the cooling"""
    cld = EN.cloud(DELAY_ATOMS, "thermometry")
    w = cld.weights[cld.atom] / cld.counts[cld.atom]
    ring = lambda q: np.clip(np.digitize(np.hypot(*q.T), EN.RADII_UM) - 1, 0, len(EN.RADII_UM) - 1)
    q, v, dt, zero = np.array(cld.pos, float), np.array(cld.vel, float), 1.0, np.zeros(len(cld.pos))
    start, a = ring(q), OB.acceleration(q, zero)
    for _ in range(int(DELAY_US / dt)):
        v += 0.5 * dt * a
        q += dt * v
        a = OB.acceleration(q, zero)
        v += 0.5 * dt * a
    end, pts, out = ring(q), sample_points(), []
    for _, _, s in final:
        joint = np.asarray(s["joint"]["1,-1"], float)
        each = joint / np.maximum(np.bincount(start, weights=w, minlength=len(joint)), 1e-300)[:, None]        # the atoms of each ring share its population
        reads = []
        for at in (start, end):
            moved = np.zeros_like(joint)
            np.add.at(moved, at, w[:, None] * each[start])
            f = finite_points(*joint_cloud({"1,-1": moved}), A, np.concatenate([-pts, pts]))
            reads.append(reach_points(f[:len(pts)], f[len(pts):], 0.0)["nbar_R"])
        out.append(float(reads[1] / reads[0]))
    return out


def clouds():
    """the reading of the Raman pulse of the design on the atoms in |1,-1> of every final cloud, beside their <n> and that of all the atoms, how the motion of the atoms
    during the pulse and in the time before it changes it, and the atoms in |1,-1> per point that read it to PRECISION with an ideal count and the residual RESIDUALS[1]"""
    b = O.load(RESULTS, "design.json")["budget"]
    A, pts = b["pulse_area"], sample_points()
    rows, final = [], final_clouds()
    for (line, name, q), moving, delayed in zip(final, moving_readings(final, A), delayed_readings(final, A)):
        g = q["ground"]["1,-1"]
        f = finite_points(*joint_cloud(q["joint"]), A, np.concatenate([-pts, pts]))
        read = reach_points(f[:len(pts)], f[len(pts):], 0.0)
        count = reach_points(f[:len(pts)], f[len(pts):], b["background"] + RESIDUALS[1])
        rows.append(dict(line=line, name=name, nbar=q["n_10ms"], sem=q["sem"], share=g["pop"], nbar_1m1=g["n"], nbar_R=read["nbar_R"], moving_over_held=moving, delayed_over_now=delayed,
                         atoms_per_point=float((count["sigma_unit"] / (PRECISION * count["nbar_R"])) ** 2)))
    write("clouds.json", dict(pulse_area=A, moving_atoms=MOVING_ATOMS, delay_us=DELAY_US, rows=rows))
    headline()


def headline():
    """what the pulse reads over <n> of all the atoms, for the map of the chapters"""
    now = next(r for r in O.load(RESULTS, "clouds.json")["rows"] if (r["line"], r["name"]) == SPECTRA[0])
    O.save(RESULTS, "headline.json", dict(n_10ms=now["nbar_R"], over=now["nbar_R"] / now["nbar"], label="reads %.1f ⟨n⟩" % (now["nbar_R"] / now["nbar"]), start="default", what="the Raman reading over <n> of all the atoms, D2 line, the design of chapter 13"))


SCAN_KHZ = np.arange(-360.0, 361.0, 6.0)


def _transfer(job):
    """the transfer of the propagated pulse at the detunings of job for one cloud (W, pops)"""
    (W, pops), A, deltas = job
    return finite_points(W, pops, A, deltas).tolist()


def spectra():
    """the transfer per atom of the propagated pulse against its detuning, before the cooling and for the atoms in |1,-1> of the final clouds SPECTRA"""
    A = O.load(RESULTS, "design.json")["budget"]["pulse_area"]
    found = {(line, name): q for line, name, q in final_clouds()}
    names = ["before"] + ["%s, %s" % k for k in SPECTRA]
    states = [before()] + [joint_cloud(found[k]["joint"], smooth=True) for k in SPECTRA]
    parts = np.array_split(SCAN_KHZ, 4)
    with Pool(WORKERS) as pool:
        res = pool.map(_transfer, [(s, A, d) for s in states for d in parts], chunksize=1)
    rows = {n: [float("%.4g" % v) for p in res[i * len(parts):(i + 1) * len(parts)] for v in p] for i, n in enumerate(names)}
    write("spectra.json", dict(delta_kHz=SCAN_KHZ.tolist(), pulse_area=A, transfer=rows))


def write(name, out):
    with open(os.path.join(RESULTS, name), "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=1)
        f.write("\n")


STAGES = dict(design=design, clouds=clouds, spectra=spectra, headline=headline)

if __name__ == "__main__":
    if sys.argv[1:] in (["-h"], ["--help"]):
        sys.exit(print(__doc__))
    for name in sys.argv[1:] or list(STAGES):
        print(name, flush=True)
        STAGES[name]()
