"""The narrow resonance of EIT cooling across the core. At the distance from the axis where the guided light has the share p of its intensity on the axis it stands at the two-photon detuning

    x(p) = delta_c p / [1 + (delta_L / Delta)(1 - p)] + S (1 - p) - delta_eff.                              (1)

delta_c is the light shift of the pair by the control through the shared excited sublevel, delta_L the shift of the line by the lattice, Delta the detuning of the control, S the shift of the sublevel of the probe less that of the
control by every other coupling and by the lattice, and delta_eff the two-photon detuning of the tones from the shifted pair, all on the axis (chapter 34). The red sideband stands at omega_z p^(1/2). Both meet on the axis and where p = p_e for

    S / omega_z = [p_e^(1/2) + d - (1 + d) p_e / (1 + (delta_L / Delta)(1 - p_e))] / (1 - p_e),  d = delta_eff / omega_z.          (2)

Equation (1) takes the light shifts by the other couplings as proportional to p. The lattice also moves their detunings, and it mixes the excited sublevels. The light shifts of the pair at the edge of the cloud follow from the sublevels
at the depth that the lattice has there. S_e = counted() is the S with which Eq. (1) gives the resonance of these shifts at p_e, and it takes the place of S in Eq. (2)."""
from dataclasses import replace
from functools import lru_cache

import numpy as np

from . import cloud, d1, optima, trap

SHARE = 0.85                                                       # of its time that an atom spends nearer to the axis than the distance of p_e
PAIRS = {"clock": (((1, -1), (2, 1)), (2, 0)), "stretched": (((1, 1), (2, 1)), (2, 2))}          # the sublevels of the probe and of the control, and the excited sublevel that they share


def terms(name, y, dB=None, r_um=None):
    """the terms of Eq. (1) for a configuration of core.optima at the settings y, in kHz apart from moved and Delta (MHz). S is the sum of others, from the light, and lattice, from the vector light shift of the lattice. Between, the shift that counts at the edge of the cloud, is that at the distance r_um where it is given"""
    line, pair, _ = optima.parts(name)
    p, x = optima.point(name, y, dB)
    s = p.settings(np.asarray(x, float))
    tilt = getattr(s, "tilt", 0.0)
    model = p.tilted(s.B_G, tilt) if tilt and hasattr(p, "tilted") else p.model_at(s.B_G)
    tones, probe, control = s.tones(model)
    return of(model, list(tones), probe, control, *PAIRS[pair], line, s.B_G, p.tensor, (p, s), r_um)


def others(model, tones, probe, control, pair, excited):
    """in kHz, the light shift of the sublevel of the probe less that of the control by every coupling but the two of the pair, and the shift of the pair by the control through the sublevel that both share"""
    (g, h), own, shift = pair, 0.0, {pair[0]: 0.0, pair[1]: 0.0}
    for j, sublevel, e, rabi, D in model.couplings(tones):
        if sublevel == h and j == control and e == excited:
            own = 0.5 * (np.hypot(D, abs(rabi)) - D)
        elif sublevel in shift and not (sublevel == g and j == probe and e == excited):
            shift[sublevel] += abs(rabi) ** 2 * D / (model.S.gamma ** 2 + 2 * abs(rabi) ** 2 + 4 * D ** 2)
    return 1e3 / (2 * np.pi) * (shift[g] - shift[h]), 1e3 / (2 * np.pi) * own


@lru_cache(maxsize=None)
def _edge_um():
    return edge()["r_um"]


def between(problem, settings, pair, excited, r_um, k):
    """the S (kHz) with which Eq. (1) gives the resonance at the distance r_um that follows from the light shifts of the pair there, and k = delta_L / Delta"""
    tones, probe, control = settings.tones(problem.model_at(settings.B_G))
    seen, there = [], cloud.Site(problem, r_um)
    for site in (cloud.Site(problem, 0.0), there):
        model, amp = site.model(settings), np.sqrt(site.p)
        here = settings.local(tones, model.S, amp) if hasattr(settings, "local") else [replace(t, rabi0_MHz=amp * t.rabi0_MHz) for t in tones]
        seen.append(others(model, here, probe, control, pair, excited))
    (S, own), (S_there, own_there) = seen
    return (own_there + S - S_there - own * there.p / (1 + k * (1 - there.p))) / (1 - there.p)


def of(model, tones, probe, control, pair, excited, line, B_G, tensor, light=None, r_um=None):
    """light = (problem, settings) adds between(), the shift that counts at the edge of the cloud, or at the distance r_um"""
    (g, h), S0 = pair, model.S
    S, own = others(model, tones, probe, control, pair, excited)
    bare = d1.Structure(B_G, 0.0, 0.0, line, tensor)
    apart = 1e3 * (tones[probe].f_MHz - tones[control].f_MHz - S0.frequency(g, excited, 0.0) + S0.frequency(h, excited, 0.0))          # the tones from the two-photon resonance of the sublevels without their light shifts
    pairs = [S.frequency(g, excited, 0.0) - S.frequency(h, excited, 0.0) for S in (bare, S0)]          # how far the sublevel of the control stands above that of the probe, without and with the lattice
    q = dict(own_kHz=float(own), others_kHz=float(S), lattice_kHz=float(1e3 * (pairs[0] - pairs[1])), moved_MHz=float(S0.frequency(h, excited, 0.0) - bare.frequency(h, excited, 0.0)), Delta_MHz=float(tones[control].f_MHz - S0.frequency(h, excited, 0.0)),
             delta_eff_kHz=float(apart + S), axial_kHz=float(trap.axial_frequency_kHz()))
    if light:
        q["between_kHz"] = float(between(*light, pair, excited, r_um or _edge_um(), q["moved_MHz"] / q["Delta_MHz"]))
    return q


def edge(share=SHARE, start="default", count=40):
    """p_e and its distance from the axis (um): within it the atoms of the start spend this share of their time, in the lattice of config"""
    from . import level_rates
    radii, weights, time = level_rates.orbits(start, count)
    seen = weights @ time
    inside = np.cumsum(seen) - 0.5 * seen
    return dict(share=share, p=float(np.interp(share, inside, trap.profile(radii))), r_um=float(np.interp(share, inside, radii)))


def resonance(q, p):
    """x(p) of Eq. (1) in kHz for the terms q"""
    p = np.asarray(p, float)
    return q["own_kHz"] * p / (1 + q["moved_MHz"] / q["Delta_MHz"] * (1 - p)) + (q["others_kHz"] + q.get("lattice_kHz", 0.0)) * (1 - p) - q["delta_eff_kHz"]


def counted(q):
    """S_e / omega_z of the terms q: S as it counts at the edge of the cloud, or S itself where the terms do not hold it"""
    return (q.get("between_kHz", q["others_kHz"]) + q.get("lattice_kHz", 0.0)) / q["axial_kHz"]


def asked(q, p):
    """S / omega_z of Eq. (2) for the terms q and p_e = p"""
    k, d = q["moved_MHz"] / q["Delta_MHz"], q["delta_eff_kHz"] / q["axial_kHz"]
    return (np.sqrt(p) + d - (1 + d) * p / (1 + k * (1 - p))) / (1 - p)
