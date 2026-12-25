"""The computations of chapter 33. Each stage writes a file in results/, which plots.py and checks.py read:

    python run.py lines      results/lines.json      the hyperfine lines of the isotope on both lines, from the center of the line of 85Rb
    python run.py plan       results/plan.json       for every pair of chapter 32 the laser, the drives of the modulators, the noise that they add and the powers in the fiber
    python run.py leftover   results/leftover.json   for the pairs of the D2 line the estimate of <n> when an electro-optic modulator makes the light on the lower ground level and leaves light of the laser
                                                     itself in this arm, against the drive of the modulator
    python run.py mirrored   results/mirrored.json   for the same pairs the estimate when a surface sends a part of one tone back along the fiber at its own frequency
    python run.py headline   results/headline.json   the cloud of chapter 32 that these tones cool, for the first page

The isotope is a value of config.py, set here before core is loaded: RUN_ISOTOPE = 85 or 87 (default). Without a stage every stage runs for both isotopes. The stage leftover takes ten minutes on ten
processes (RUN_WORKERS), the others seconds."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import sys
from dataclasses import replace
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import config                                                      # noqa: E402
ISOTOPE = os.environ.get("RUN_ISOTOPE", "87")
config.ISOTOPE = int(ISOTOPE)
import numpy as np                                                 # noqa: E402
from core import aom, free as F, keep, optimize as O, trap         # noqa: E402

RESULTS, UNITS, TONES = os.path.join(HERE, "results"), os.path.join(HERE, "units"), os.path.join(os.path.dirname(HERE), "32_free_tones", "results")
WORKERS = int(os.environ.get("RUN_WORKERS", "10"))
SCHEMES = {"clock 2": F.clock(2), "clock 1": F.clock(1), "stretched": F.stretched()}
LEVEL = {"control": 2, "F = 2 repumper": 2, "probe": 1, "dark-state pump": 1}          # the ground level of the line of each tone, by its label


def save(name, out):
    """writes the part of this isotope into results/NAME beside that of the other"""
    before = O.load(RESULTS, name) if os.path.exists(os.path.join(RESULTS, name)) else {}
    O.save(RESULTS, name, {**before, ISOTOPE: out})


def lines():
    save("lines.json", {line: dict(center_THz=aom.center_THz(line), lines=[dict(F=F, excited=list(e), MHz=f) for (F, e), f in sorted(aom.lines(line).items(), key=lambda q: q[1])]) for line in ("D1", "D2")})
    print(ISOTOPE, {line: len(aom.lines(line)) for line in ("D1", "D2")}, flush=True)


def plan():
    K, out = F.K, {}
    for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
        line, name = case.split(" ", 1)
        fixed = F.FreeProblem(SCHEMES[name], line).settings(rows[0]["x"]).fixed
        tones, x = {t.name: (LEVEL[t.name] + K, t.f_MHz) for t in fixed}, rows[0]["x"]
        q = aom.arms(tones, aom.PASSES[ISOTOPE], line)
        q.update(noise_dB=aom.noise_dB(q), ratio=10 ** x[1], bright_kHz=trap.axial_frequency_kHz() + x[2])
        for t in fixed:
            q["tones"][t.name].update(MHz=t.f_MHz, q=t.q, end=t.direction, power_nW=1e9 * aom.power_W(line, t.rabi0_MHz))
        out[case] = q
        print("%sRb %s: laser at %.1f MHz," % (ISOTOPE, case, q["laser"]), "%d x %.1f MHz, lock on" % (q["passes"], q["drive"]), q["lock"],
              {n: (r["order"], round(r["drive"], 1), round(r["power_nW"], 2)) for n, r in q["tones"].items()}, "noise %.1f dB" % q["noise_dB"], flush=True)
    save("plan.json", out)


OFFSETS_MHZ, LEFT_dB = tuple(range(-300, 301, 10)), (0.0, 10.0)      # the drive of the electro-optic modulator over the ground splitting, and the light of the laser left in its arm below the sideband


class Leftover(F.FreeProblem):
    """the problem of a pair whose tones on the lower ground level come from the first sideband of an electro-optic modulator. Each of them carries the light of the laser itself, which lies the drive of the
    modulator below it and thus near the lines of the upper ground level. The other sidebands lie gigahertz from every line"""

    def settings(self, x):
        s = super().settings(x)
        return replace(s, fixed=s.fixed + tuple(replace(t, name="laser beside the " + t.name, f_MHz=t.f_MHz - self.drive_MHz, rabi0_MHz=t.rabi0_MHz * 10 ** (-self.left_dB / 20)) for t in s.fixed if LEVEL[t.name] == 1))


def _leftover(job):
    from core.level_rates import Estimate
    name, x, drive, left = job
    p = Leftover(SCHEMES[name], "D2") if left is not None else F.FreeProblem(SCHEMES[name], "D2")
    p.drive_MHz, p.left_dB = drive, left
    return Estimate(p, x).mean()


def leftover():
    q, out = aom.lines("D2"), {}
    splitting = q[1 + F.K, (1 + F.K,)] - q[2 + F.K, (1 + F.K,)]
    with Pool(WORKERS) as pool:
        for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
            line, name = case.split(" ", 1)
            if line != "D2":
                continue
            x = rows[0]["x"]
            jobs = [(name, x, None, None)] + [(name, x, splitting + f, dB) for dB in LEFT_dB for f in OFFSETS_MHZ]
            n = keep.unit(UNITS, "leftover_%s_%s" % (ISOTOPE, name.replace(" ", "")), [x, OFFSETS_MHZ, LEFT_dB], lambda: pool.map(_leftover, jobs, chunksize=1))
            out[case] = dict(alone=n[0], n={"%g" % dB: n[1 + k * len(OFFSETS_MHZ):1 + (k + 1) * len(OFFSETS_MHZ)] for k, dB in enumerate(LEFT_dB)})
            print(ISOTOPE, case, "%.5f alone," % n[0], {dB: (round(min(v), 5), round(max(v), 5)) for dB, v in out[case]["n"].items()}, flush=True)
    save("leftover.json", dict(offsets_MHz=OFFSETS_MHZ, splitting_MHz=splitting, cases=out))


SENT_BACK, PHASES = (1e-4, 3e-4, 1e-3, 3e-3, 1e-2), 6                 # the share of the power of a tone that runs back, and the phases of its standing wave at the center of a site, evenly over a turn


class Mirrored(F.FreeProblem):
    """the problem of a pair with a part of the light of the tone named that runs back at its own frequency"""

    def settings(self, x):
        s = super().settings(x)
        return replace(s, fixed=tuple(replace(t, reflected=self.amplitude) if t.name == self.tone else t for t in s.fixed))


def _mirrored(job):
    from core.level_rates import Estimate
    name, x, tone, share, k = job
    p = Mirrored(SCHEMES[name], "D2")
    p.tone, p.amplitude = tone, complex(np.sqrt(share) * np.exp(2j * np.pi * (k + 0.5) / PHASES))
    return Estimate(p, x).mean()


def mirrored():
    out = {}
    with Pool(WORKERS) as pool:
        for case, rows in O.load(TONES, "conditions.json")[ISOTOPE].items():
            line, name = case.split(" ", 1)
            if line != "D2":
                continue
            x, tones = rows[0]["x"], ("control", "F = 2 repumper", "probe", "dark-state pump")
            jobs = [(name, x, "none", 0.0, 0)] + [(name, x, t, s, k) for t in tones for s in SENT_BACK for k in range(PHASES)]
            n = keep.unit(UNITS, "mirrored_%s_%s" % (ISOTOPE, name.replace(" ", "")), [x, SENT_BACK, PHASES], lambda: pool.map(_mirrored, jobs, chunksize=1))
            each = np.reshape(n[1:], (len(tones), len(SENT_BACK), PHASES))
            out[case] = dict(alone=n[0], n={t: each[i].mean(axis=1).tolist() for i, t in enumerate(tones)}, worst={t: each[i].max(axis=1).tolist() for i, t in enumerate(tones)})
            print(ISOTOPE, case, "%.5f alone," % n[0], {t: np.round(v, 5).tolist() for t, v in out[case]["n"].items()}, flush=True)
    save("mirrored.json", dict(shares=SENT_BACK, phases=PHASES, cases=out))


def headline():
    q = O.load(TONES, "headline.json")
    O.save(RESULTS, "headline.json", dict(q, label="%s, from AOMs", what="D2 line, clock pair, with the tones of acousto-optic modulators alone"))


STAGES = dict(lines=lines, plan=plan, leftover=leftover, mirrored=mirrored, headline=headline)

if __name__ == "__main__":
    if len(sys.argv) == 1:                                         # both isotopes, each in a process of its own
        for isotope in ("85", "87"):
            subprocess.run([sys.executable, os.path.abspath(__file__), *STAGES], env=dict(os.environ, RUN_ISOTOPE=isotope), check=True)
    for name in sys.argv[1:]:
        STAGES[name]()
