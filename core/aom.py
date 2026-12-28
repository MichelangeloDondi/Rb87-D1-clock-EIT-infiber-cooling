"""Light from acousto-optic modulators alone (chapter 33). The laser is locked to a line of the vapor near the lines of one ground level. Modulators in the gigahertz range take a part of its light to the lines of the other
ground level, and a common modulator makes each tone. layouts() goes through every line and crossover of both isotopes that the laser can be locked to and through every number of passes.

The frequencies of the layouts are in MHz from the center of the line of 85Rb, on the D1 or the D2 line, those of lines() from the center of the line of the isotope of config.py. The tones hold the light shift of the lattice."""
import itertools

import numpy as np

from . import constants as C, structure

# of one pass of the modulator of a tone, of the splitting of the laser into two arms and of an arm into two tones, of a fiber coupler with one output in use, and of an injection into a fiber
TONE_EFFICIENCY, SPLIT, COUPLER, INJECTION = 0.85, 0.5, 0.5, 0.70
# shifts published with their total efficiency: (drive in MHz, passes, efficiency, reference of the page)
PUBLISHED = {"two passes": (1500.0, 2, 0.05, 2), "eight passes": (350.0, 8, 0.20, 3), "twelve passes": (350.0, 12, 0.11, 4), "four passes": (400.0, 4, 0.30, 5)}          # the last with sodium light at 589 nm


def lines(line):
    """{(F, (F',)): frequency} of the hyperfine lines of the isotope of config.py on the line, from the center of its line, with every crossover (F, (F', F'')) halfway between two of one F"""
    K = structure.SHIFT
    mean = lambda E, states: {F + K: float(np.mean([e for e, (f, _) in zip(E, states) if f == F])) for F in sorted({f for f, _ in states})}
    ground = mean(structure.eigenstates("5S1/2", 1e-9)[0], structure.STATES)
    excited = mean(structure.eigenstates("5P1/2", 1e-9)[0], structure.STATES) if line == "D1" else mean(structure.eigenstates_d2(1e-9)[0], structure.STATES_D2)
    out = {}
    for F, e in ground.items():
        reached = [G for G in excited if abs(G - F) <= 1]
        out.update({(F, (G,)): excited[G] - e for G in reached})
        out.update({(F, pair): 0.5 * (excited[pair[0]] + excited[pair[1]]) - e for pair in itertools.combinations(reached, 2)})
    return out


def center_THz(line):
    return (C.D1 if line == "D1" else C.D2)["f_Hz"] * 1e-12


# the layouts --------------------------------------------------------------------------------------------------------------------------------------------
# A laser stands at a line of the vapor, or beside it by a modulator in front of the cell. Each of the two ground levels has an arm of light, the laser itself or its light after n passes of gigahertz modulators, and a common
# modulator in one or two passes takes the arm to each tone. A drive counts only when it stays MARGIN_MHZ inside the range of its modulator at every setting that the tones have to reach.
CLASSES = {"80": (60.0, 100.0), "110": (85.0, 135.0), "200": (150.0, 250.0)}          # the ranges (MHz) of common modulators by their centers
FAR_CLASSES = {**CLASSES, "350": (300.0, 400.0)}                   # for the D1 line, whose two excited levels lie 0.8 GHz apart in 87Rb
GIGAHERTZ_MHZ, MARGIN_MHZ, CELL_MHZ = (1400.0, 1700.0), 8.0, (65.0, 130.0)          # the drives around the published 1.5 GHz, the margin, and the drives of a modulator in front of the vapor cell


def quality(shift, way, classes):
    """how far the drive of a common modulator stands from the edges of its range, over half the range (1 at the center), for a shift (MHz) made in the way (passes, class), or -inf outside the margin"""
    passes, name = way
    a, b = classes[name]
    d = np.abs(shift) / passes
    edge = np.minimum(d - a, b - d)
    return np.where(edge >= MARGIN_MHZ / passes, edge / (0.5 * (b - a)), -np.inf)


def _arm(L, tones, n, sign, classes):
    """the best arm of one ground level for the lasers L (an array): its quality, the way of each tone and the drive (MHz) of the gigahertz modulator for each pair. tones holds for each tone the frequencies at every setting
    of every pair. The ways are the same for all the pairs, while the gigahertz drive follows the pair"""
    names, ways, pairs = list(tones), [(p, c) for c in classes for p in (1, 2)], len(next(iter(tones.values())))
    least = lambda name, i, A: np.stack([np.min([quality(f - A, w, classes) for f in tones[name][i]], axis=0) for w in ways])
    out, chosen, drives = np.full(len(L), -np.inf), np.zeros((len(names), len(L)), int), np.zeros((pairs, len(L)))
    if n == 0:
        q = np.stack([np.min([least(m, i, L) for i in range(pairs)], axis=0) for m in names])          # tones x ways x lasers
        return q.max(axis=1).min(axis=0), q.argmax(axis=1), drives, ways
    F = np.arange(GIGAHERTZ_MHZ[0], GIGAHERTZ_MHZ[1] + 0.1, 4.0 / n)
    table = [[least(m, i, L[:, None] + sign * n * F[None]) for i in range(pairs)] for m in names]          # ways x lasers x drives
    for combo in itertools.product(range(len(ways)), repeat=len(names)):
        q = [np.min([table[k][i][w] for k, w in enumerate(combo)], axis=0) for i in range(pairs)]
        best = np.min([v.max(axis=1) for v in q], axis=0)
        better = best > out
        out = np.where(better, best, out)
        chosen[:, better] = np.array(combo)[:, None]
        for i, v in enumerate(q):
            drives[i][better] = F[v.argmax(axis=1)][better]
    return out, chosen, drives, ways


def layouts(tones, line, strengths, least=0.25, most_passes=5, classes=CLASSES, allowed=None):
    """every layout that reaches the tones {name: (arm "lower" or "upper", [the frequencies of each pair])}, in MHz from the center of the line of 85Rb: for each reference line or crossover whose signal in the vapor is at least
    least (strengths, relative to the strongest one), with and without a modulator in front of the cell and for every number of passes of the gigahertz modulators in each arm the one with the best drives. allowed(L) tells for an
    array of frequencies where the laser may stand"""
    from . import vapor
    lower, upper = ({m: v for m, (arm, v) in tones.items() if arm == side} for side in ("lower", "upper"))
    out = []
    for isotope, F, excited, nu in vapor.features(line):
        strength = strengths["%s %d %s" % (isotope, F, "+".join(map(str, excited)))]
        if strength < least:
            continue
        for cell in (0, 1, 2):                                      # passes of the modulator in front of the cell
            shifts = np.array([0.0]) if cell == 0 else np.concatenate([s * cell * np.arange(CELL_MHZ[0], CELL_MHZ[1] + 1) for s in (1, -1)])
            L, arms = nu - shifts, {}
            for side, group in (("lower", lower), ("upper", upper)):
                arms[side] = [(n, s) + _arm(L, group, n, s, classes) for n in range(most_passes + 1) for s in ((0,) if n == 0 else (1, -1))]
                arms[side] = [a for a in arms[side] if np.isfinite(a[2]).any()]
            for a, b in itertools.product(arms["lower"], arms["upper"]):
                q = np.minimum(a[2], b[2]) if allowed is None else np.where(allowed(L), np.minimum(a[2], b[2]), -np.inf)
                if not np.isfinite(q).any():
                    continue
                i = int(np.argmax(q))
                ways = {m: a[5][k] for m, k in zip(lower, a[3][:, i])}
                ways.update({m: b[5][k] for m, k in zip(upper, b[3][:, i])})
                out.append(dict(isotope=isotope, F=F, excited=list(excited), strength=strength, cell_passes=cell, cell_MHz=float(shifts[i]), laser=float(L[i]), quality=float(q[i]), ways={m: [w[0], w[1]] for m, w in ways.items()},
                                lower=dict(passes=a[0], sign=a[1], drives=[float(d) for d in a[4][:, i]]), upper=dict(passes=b[0], sign=b[1], drives=[float(d) for d in b[4][:, i]]),
                                gigahertz_passes=a[0] + b[0], modulators=len(tones) + (cell > 0) + (a[0] + 1) // 2 + (b[0] + 1) // 2))
    return sorted(out, key=lambda q: (q["modulators"], q["gigahertz_passes"], sum(w[0] for w in q["ways"].values()), -q["quality"]))


def built(layout, pair, tones, levels):
    """the plan of one pair in a layout: the laser and its line, both arms and the drive, the passes and the order of the modulator of every tone. tones holds {name: frequency} at the settings of the pair, and levels the arm of
    each tone"""
    at = {side: layout["laser"] + layout[side]["sign"] * layout[side]["passes"] * layout[side]["drives"][pair] for side in ("lower", "upper")}
    out = {}
    for name, f in tones.items():
        shift, passes = f - at[levels[name]], layout["ways"][name][0]
        out[name] = dict(arm=levels[name], order=1 if shift > 0 else -1, passes=passes, drive=float(abs(shift) / passes), kind=layout["ways"][name][1], MHz=float(f))
    return dict(laser=layout["laser"], lock=[layout["isotope"], layout["F"], layout["excited"]], cell_passes=layout["cell_passes"], cell_MHz=layout["cell_MHz"], lower=at["lower"], upper=at["upper"],
                gigahertz={side: dict(passes=layout[side]["passes"], sign=layout[side]["sign"], drive=layout[side]["drives"][pair]) for side in ("lower", "upper")}, modulators=layout["modulators"], quality=layout["quality"], tones=out)


def left(passes):
    """the share of the light after this many passes of the gigahertz modulator"""
    _, k, share, _ = PUBLISHED["two passes"]
    return share ** (passes / k)


def noise_dB(plan):
    """the phase noise between the probe and the control over that of one synthesizer (dB), when the modulators of the tones have synthesizers of their own and one source drives the gigahertz passes: the sum of the squares of
    the passes that each drive acts in"""
    giga = sum(a["sign"] * a["passes"] * (1 if side == "upper" else -1) for side, a in plan["gigahertz"].items())
    return float(10 * np.log10(giga ** 2 + plan["tones"]["probe"]["passes"] ** 2 + plan["tones"]["control"]["passes"] ** 2))


def scattered_per_s(ratio, bright_kHz, noise_dBc):
    """the photons per second that an atom in the dark state scatters because the phase between the probe and the control fluctuates, for the ratio of their Rabi frequencies, the light shift of the bright state
    from the dark one and the single-sideband noise at this distance from the carrier (dBc/Hz): ratio^2 (2 pi f)^2 L(f)"""
    return float(ratio ** 2 * (2e3 * np.pi * bright_kHz) ** 2 * 10 ** (noise_dBc / 10))


def at_hand_W(laser_W, plan, name):
    """the power that a tone of the plan can have in the hollow-core fiber: half of the laser goes to each arm and half of the arm to each tone. Then come the passes of its modulators, the coupler and the injections into the
    single-mode and into the hollow-core fiber"""
    tone = plan["tones"][name]
    return laser_W * SPLIT * left(plan["gigahertz"][tone["arm"]]["passes"]) * SPLIT * TONE_EFFICIENCY ** tone["passes"] * INJECTION * COUPLER * INJECTION


def power_W(line, rabi0_MHz):
    """the power in the guided mode of a tone with the reduced Rabi frequency rabi0_MHz, that of a transition of the strength one of its line (core.structure.rabi_dipole_Cm)"""
    from . import trap
    return float(trap.power_W_per_rabi2(1.0) * rabi0_MHz ** 2 * (structure.rabi_dipole_Cm("D1") / structure.rabi_dipole_Cm(line)) ** 2)
