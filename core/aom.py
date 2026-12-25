"""Light from acousto-optic modulators alone (chapter 33). One modulator in the gigahertz range takes the light of one laser down and up by half the ground splitting through its orders -1 and +1, in one pass
for 85Rb and in two for 87Rb. The two arms then stand near the lines of the two ground levels, and a common modulator makes each tone. The laser itself stands far from every line. The light of one arm
passes the vapor cell, and the lock holds this arm at a hyperfine line or at a crossover resonance.

The frequencies are in MHz from the center of the line of 85Rb, on the D1 or the D2 line, for free atoms without field (lines) and for the tones of a design (tones), which hold the light shift of the lattice."""
import itertools

import numpy as np

from . import constants as C, structure

COMMON_MHZ, MIDDLE_MHZ = (60.0, 250.0), 110.0          # the drive frequencies of the modulator of one tone, one pass, and the one that the plan prefers, as for the lattice beams
# of one pass of the modulator of a tone, of the splitting of the laser into two arms and of an arm into two tones, of a fiber coupler with one output in use, and of an injection into a fiber
TONE_EFFICIENCY, SPLIT, COUPLER, INJECTION = 0.85, 0.5, 0.5, 0.70
# shifts published with their total efficiency: (drive in MHz, passes, efficiency, reference of the page)
PUBLISHED = {"two passes": (1500.0, 2, 0.05, 2), "eight passes": (350.0, 8, 0.20, 3), "twelve passes": (350.0, 12, 0.11, 4), "four passes": (400.0, 4, 0.30, 5)}          # the last with sodium light at 589 nm
PASSES = {"85": 1, "87": 2}             # of each arm through the gigahertz modulator. Light left after k passes: the published efficiency of the two passes to the power k / 2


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


def arms(tones, passes, line):
    """the plan for the tones {name: (ground level of its line, frequency)}: the frequency of the laser and of both arms, the drive of the gigahertz modulator and that of every tone with its order. One arm
    stands at a hyperfine line or a crossover of its ground level, the one that keeps the drives of its two tones nearest to MIDDLE_MHZ and within COMMON_MHZ. The other arm follows from the drive of the gigahertz
    modulator, so that it can stand where the drives of its own tones are best. lock holds (ground level, excited levels), or None when no line serves"""
    upper_level = max(F for F, _ in tones.values())
    groups = {arm: {n: f for n, (F, f) in tones.items() if (F == upper_level) == (arm == "lower")} for arm in ("lower", "upper")}          # the lines of the upper ground level have the lower frequencies
    level = {"lower": upper_level, "upper": upper_level - 1}

    def drives(group, nu):
        return {n: (1 if f > nu else -1, abs(f - nu)) for n, f in group.items()}

    def worst(d):
        """how far the drives lie from MIDDLE_MHZ, after any that no common modulator reaches"""
        return (any(not COMMON_MHZ[0] - 1e-6 <= x <= COMMON_MHZ[1] for _, x in d.values()), max(abs(x - MIDDLE_MHZ) for _, x in d.values()))
    found = []
    for arm, group in groups.items():
        for (F, excited), f in lines(line).items():
            d = drives(group, f)
            if F == level[arm] and all(COMMON_MHZ[0] <= x <= COMMON_MHZ[1] for _, x in d.values()):
                found.append((worst(d), arm, f, (F, excited)))

    def place(group, signs):
        """the frequency of an arm whose tones lie at these signs from it, with the drives nearest to MIDDLE_MHZ and, on one side of the arm, none below COMMON_MHZ"""
        base = [f - s * MIDDLE_MHZ for f, s in zip(group.values(), signs)]
        nu = 0.5 * (max(base) + min(base))
        return nu - signs[0] * max(COMMON_MHZ[0] - min(abs(f - nu) for f in group.values()), 0.0) if len(set(signs)) == 1 else nu
    places = {arm: [place(g, signs) for signs in itertools.product((1, -1), repeat=len(g))] for arm, g in groups.items()}
    free, lock = {arm: min(places[arm], key=lambda nu: worst(drives(g, nu))) for arm, g in groups.items()}, None
    if found:
        _, arm, free[arm], lock = min(found)
        other, q = "upper" if arm == "lower" else "lower", lines(line)          # of the places that serve the tones of the other arm alike, the one that needs the drive nearest to the ground splitting
        splitting = q[upper_level - 1, (upper_level - 1,)] - q[upper_level, (upper_level - 1,)]
        free[other] = min(places[other], key=lambda nu: (worst(drives(groups[other], nu))[0], round(worst(drives(groups[other], nu))[1], 3), abs(abs(nu - free[arm]) - splitting)))
    d = {**drives(groups["lower"], free["lower"]), **drives(groups["upper"], free["upper"])}
    return dict(laser=0.5 * (free["lower"] + free["upper"]), lower=free["lower"], upper=free["upper"], drive=(free["upper"] - free["lower"]) / (2 * passes), passes=passes, lock=lock,
                tones={n: dict(order=s, drive=float(x)) for n, (s, x) in d.items()}, worst=float(worst(d)[1]))


def left(passes):
    """the share of the light after this many passes of the gigahertz modulator"""
    _, k, share, _ = PUBLISHED["two passes"]
    return share ** (passes / k)


def noise_dB(plan):
    """the phase noise between the probe and the control over that of one synthesizer (dB), when every modulator has a synthesizer of its own: the sum of the squares of the passes that each drive acts in.
    The arms share one drive, with opposite signs"""
    return float(10 * np.log10((2 * plan["passes"]) ** 2 + 2))


def scattered_per_s(ratio, bright_kHz, noise_dBc):
    """the photons per second that an atom in the dark state scatters because the phase between the probe and the control fluctuates, for the ratio of their Rabi frequencies, the light shift of the bright state
    from the dark one and the single-sideband noise at this distance from the carrier (dBc/Hz): ratio^2 (2 pi f)^2 L(f)"""
    return float(ratio ** 2 * (2e3 * np.pi * bright_kHz) ** 2 * 10 ** (noise_dBc / 10))


def after_arm_W(arm_W):
    """the power of one tone in the hollow-core fiber from that of its arm: the splitting into two tones, the modulator of the tone, the coupler and the injections into the single-mode and into the
    hollow-core fiber"""
    return arm_W * SPLIT * TONE_EFFICIENCY * INJECTION * COUPLER * INJECTION


def at_hand_W(laser_W, isotope):
    """the power that a tone can have in the hollow-core fiber, from half of the laser in each arm"""
    return after_arm_W(laser_W * SPLIT * left(PASSES[isotope]))


def power_W(line, rabi0_MHz):
    """the power in the guided mode of a tone with the reduced Rabi frequency rabi0_MHz"""
    from . import trap
    return float(trap.power_W_per_rabi2(1.0) * rabi0_MHz ** 2 * (C.D1["dipole_Cm"] / (C.D1 if line == "D1" else C.D2)["dipole_Cm"]) ** 2)
