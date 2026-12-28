"""The Raman light of a second laser far below the line (far), and that of one phase-modulated laser. In the second case the laser of the cooling steps tens of GHz below the D2 line. Its lines run through the fiber and a part of them returns through the AOM, as in chapter 4. The drives are set so that
the line k + 1 of the returned beam stands the ground splitting above the line k of the forward beam, for every k. All these pairs drive |1,-1> -> |2,-1> together. Far below the line their sum is

    sum_k J_k(beta) J_k+1(beta) exp(i (k + 1) theta) = J_1(2 beta sin(theta / 2)) up to a phase,          (1)

where theta is the phase of the returned modulation against the forward one at the atoms. theta grows by 2 pi when the distance from the atoms to the returning mirror changes by half the wavelength of the drive (path_period_cm).

The light also shifts the two sublevels. The shift of the transition over the two-photon Rabi frequency (shift) does not change with the power, so that the frequency of the drive can follow it during a pulse. follow is the part of
the shift on the axis that it follows. Frequencies are in GHz here, and dipoles and levels are those of core.raman."""
from dataclasses import replace

import numpy as np
from scipy.special import jv

import config
from . import constants as C, free as F, raman as RA, raman_cooling as RC, raman_schemes as RS, structure

SPLITTING_GHZ, AREA = RA._ground_GHz(2) - RA._ground_GHz(1), 2 * np.pi * 0.120 * 0.42 * RA.TAU_US          # AREA is the area of the pulse that measures <n> (chapter 15), in rad
X, Y = {1: -1 / np.sqrt(2), -1: 1 / np.sqrt(2)}, {1: 1j / np.sqrt(2), -1: 1j / np.sqrt(2)}          # the crossed linear polarizations of the two beams


def path_period_cm(f_GHz):
    """how far the mirror or the atoms move until the pulse drives the atoms as before"""
    return 29.9792458 / (2 * f_GHz)


def beams(below_GHz, index, theta, f_A, R, orders=7):
    """(forward, returned, pairs): the lines (frequency above the D1 centroid, amplitude, polarization) for a forward beam of unit intensity whose carrier, the control of the cooling, stands below_GHz under the line from F = 2 to
    5P3/2, and the pairs that drive the transition"""
    f, k, carrier = SPLITTING_GHZ - f_A, np.arange(-orders, orders + 1), RA.fine_structure_GHz() - RA._ground_GHz(2) - below_GHz
    forward = [(carrier + n * f, jv(n, index), X) for n in k]
    returned = [(carrier + n * f + f_A, np.sqrt(R) * jv(n, index) * np.exp(1j * n * theta), Y) for n in k]
    return forward, returned, [(returned[i + 1], forward[i]) for i in range(len(k) - 1)]


def two(below_GHz, R):
    """the same for two lasers of one frequency each, both below_GHz under their lines to 5P3/2, with the powers 1 and R"""
    nu = RA.fine_structure_GHz() - RA._ground_GHz(1) - below_GHz
    a, b = (nu, 1.0, X), (nu - SPLITTING_GHZ, np.sqrt(R), Y)
    return [a], [b], [(a, b)]


def response(forward, returned, pairs, m=-1):
    """dict(rabi, photons, other, shift) of an atom in |1,m>: the two-photon Rabi frequency, the photons that it scatters and those that bring it to F = 2 in a pulse of the area AREA, and the light shift of the transition over the
    Rabi frequency. The amplitudes through every excited sublevel of both lines add"""
    g, h, levels, E = (1, m), (2, m), RA._levels(), (RA._ground_GHz(1), RA._ground_GHz(2))
    dipole = lambda s, e, pol: sum(c * RA.dipole(s[0], s[1], e[0], e[1], e[2], q) for q, c in pol.items() if e[2] == s[1] + q)
    rabi = sum(A * np.conj(B) * dipole(g, e, p) * np.conj(dipole(h, e, q)) / (2 * (nu - (e[3] - E[0]))) for (nu, A, p), (_, B, q) in pairs for e in levels)
    moved, photons, other = {g: 0.0, h: 0.0}, 0.0, 0.0
    sublevels = structure.STATES
    for nu, A, p in forward + returned:
        out = {}
        for e in levels:
            for s, k in ((g, 0), (h, 1)):
                moved[s] += abs(A * dipole(s, e, p)) ** 2 / (4 * (nu - (e[3] - E[k])))
            a = A * dipole(g, e, p) / (2 * (nu - (e[3] - E[0])))
            ends = [(s, e[2] - s[1], RA.dipole(s[0], s[1], e[0], e[1], e[2], e[2] - s[1])) for s in sublevels if abs(e[2] - s[1]) <= 1]
            total = sum(c ** 2 for *_, c in ends)
            if a and total:
                for s, q, c in ends:
                    out[s, q] = out.get((s, q), 0.0) + np.sqrt(e[4] / total) * c * a
        photons += sum(abs(v) ** 2 for v in out.values())
        other += sum(abs(v) ** 2 for (s, _), v in out.items() if s[0] == 2)
    return dict(rabi=float(abs(rabi)), photons=float(photons / abs(rabi) * AREA), other=float(other / abs(rabi) * AREA), shift=float((moved[h] - moved[g]) / abs(rabi)))


def light(below_GHz, R, index=1.0, theta=np.pi, f_A=-0.268, m=-1):
    """response() of one modulated laser, with its Rabi frequency over that of two lasers of the same powers (part)"""
    q = response(*beams(below_GHz, index, theta, f_A, R), m=m)
    return dict(q, part=q["rabi"] / response(*two(below_GHz, R), m=m)["rabi"], below_GHz=below_GHz, R=R, index=index)


def scattered(lines):
    """the photons that an atom in each ground sublevel (row) scatters into each other one (column) from the lines of a beam in the time in which their intensity gives a Rabi frequency of one, to be scaled as in near(). The amplitudes of
    one line through every excited sublevel add, and each line and each polarization of the photon adds its probability"""
    levels, E, out = RA._levels(), {1: RA._ground_GHz(1), 2: RA._ground_GHz(2)}, np.zeros((len(structure.STATES),) * 2)
    for i, (F_, m) in enumerate(structure.STATES):
        for nu, A, pol in lines:
            amplitude = {}
            for e in levels:
                if abs(e[2] - m) != 1:
                    continue
                a = A * pol.get(e[2] - m, 0.0) * RA.dipole(F_, m, e[0], e[1], e[2], e[2] - m) / (2 * (nu - (e[3] - E[F_])))
                ends = [(k, e[2] - s[1], RA.dipole(s[0], s[1], e[0], e[1], e[2], e[2] - s[1])) for k, s in enumerate(structure.STATES) if abs(e[2] - s[1]) <= 1]
                total = sum(c ** 2 for *_, c in ends)
                for k, q, c in ends:
                    amplitude[k, q] = amplitude.get((k, q), 0.0) + np.sqrt(e[4] / total) * c * a
            for (k, _), v in amplitude.items():
                out[i, k] += abs(v) ** 2
    return out


def near(m=0, R=1.0, below_GHz=0.5 * SPLITTING_GHZ):
    """response() of light from the cooling laser through AOMs, with one frequency in each beam. Both beams stand below_GHz under their lines, by default halfway between the two ground levels. Light so close to the line scatters from every
    ground sublevel, and scattered holds these photons in a pulse of the area AREA (core.raman_cooling)"""
    forward, returned, pairs = two(below_GHz, R)
    q = response(forward, returned, pairs, m=m)
    return dict(q, scattered=scattered(forward + returned) / q["rabi"] * AREA, below_GHz=below_GHz, R=R)


def ellipse(angle, circular=0.0):
    """a polarization of unit intensity whose long axis stands at the angle (rad), with the circular part from -1 for sigma- to 1 for sigma+, as the amplitudes of its two circular components"""
    chi = 0.5 * np.arcsin(np.clip(circular, -1.0, 1.0))
    x, y = np.cos(chi) * np.cos(angle) - 1j * np.sin(chi) * np.sin(angle), np.cos(chi) * np.sin(angle) + 1j * np.sin(chi) * np.cos(angle)
    return {1: -(x - 1j * y) / np.sqrt(2), -1: (x + 1j * y) / np.sqrt(2)}


FAR_GHZ, FAR_INDEX = 500.0, 1.84                                   # the second laser of the pulses below its line, and the index of the modulator in its first beam, which gives the largest first sideband


def far(m=-1, R=1.0, below_GHz=FAR_GHZ, index=FAR_INDEX, circular=(0.0, 0.0)):
    """response() of a laser far below the line that sends two beams through the fiber, one from each end. The first beam passes an EOM and the second does not, and an AOM in each gives them different frequencies. The first sideband of
    the first beam and the second beam are then the only pair in two-photon resonance. The beams have linear polarizations at right angles, or ellipses with the circular parts of circular"""
    nu, k = RA.fine_structure_GHz() - RA._ground_GHz(1) - below_GHz, np.arange(-4, 5)
    a, b = ellipse(0.0, circular[0]), ellipse(0.5 * np.pi, circular[1])
    first, second = [(nu + (n - 1) * SPLITTING_GHZ, jv(n, index), a) for n in k], (nu - SPLITTING_GHZ, np.sqrt(R), b)
    return dict(response(first, [second], [(first[5], second)], m=m), below_GHz=below_GHz, R=R, index=index)


def reading(W, populations, shift, follow, area=AREA, tau_us=RA.TAU_US, points_kHz=np.arange(80.0, 361.0, 20.0), levels=8, steps=24):
    """<n> that the areas of the two sidebands read, for the atoms of core.raman.sites() with the weights W and the populations of the axial levels at each radius, in light that shifts the transition"""
    _, energies, p, eta = RA.sites()
    dt, t = tau_us / steps, (np.arange(steps) + 0.5) / steps
    peak, envelope = area / (0.42 * tau_us), 0.42 - 0.5 * np.cos(2 * np.pi * t) + 0.08 * np.cos(4 * np.pi * t)
    delta, seen = 2e-3 * np.pi * np.concatenate([-np.asarray(points_kHz), points_kHz]), np.zeros(2 * len(points_kHz))
    for E, q, e, pops, w in zip(energies, p, eta, populations, W):
        if w < 1e-6:
            continue
        n = min(levels, len(E))
        i, D, Ek = np.arange(n), RA.displacement(n, e), 2e-3 * np.pi * np.asarray(E[:n], float)
        H, V = np.zeros((len(delta), 2 * n, 2 * n), complex), np.zeros((2 * n, 2 * n), complex)
        H[:, i, i], H[:, n + i, n + i] = Ek, Ek[None] - delta[:, None]
        V[n:, :n], V[:n, n:] = 0.5 * q * D, 0.5 * q * D.conj().T
        V[n + i, n + i] = shift * (q - follow)                     # the shift at this distance less the part that the drive follows
        psi = np.zeros((len(delta), 2 * n, n), complex)
        psi[:, i, i] = 1.0
        for a in envelope:
            lam, Q = np.linalg.eigh(H + peak * a * V)
            psi = Q @ (np.exp(-1j * lam * dt)[:, :, None] * (Q.conj().swapaxes(1, 2) @ psi))
        share = np.asarray(pops[:n], float)
        seen += w * (np.sum(np.abs(psi[:, n:, :]) ** 2, axis=1) @ (share / share.sum()))
    ratio = seen[:len(points_kHz)].sum() / seen[len(points_kHz):].sum()
    return float(ratio / (1 - ratio))


# the cooling by pulses of this light ------------------------------------------------------------------------------------------------------------------------
def _pulse(name, x, dB, q):
    """the pulse of core.raman_schemes at the settings x, whose last one is follow, in the light q of light(), and what the light does beside it"""
    p = replace(RS.pulse(name, x[:-1], F.Condition(extinction_dB=dB), 0.0), shift=q["shift"], follow=x[-1])
    part = 2e-3 * np.pi * p.rabi_kHz * 0.42 * RC.clocked(p.duration_us) / AREA
    return p, dict(photons=(part * q["photons"], part * q["other"]), flips=0.0)


def estimate(job):
    """<n> of the estimate of chapter 36 for the job (name of the pulses, settings with follow, extinction ratio, light)"""
    name, x, dB, q = job
    levels, pair = RS.LEVELS["default"], RS.SCHEMES[name]["pair"]
    try:
        p, beside = _pulse(name, x, dB, q)
        n, _ = RC.Estimate("default", levels, RS.FIELD_G, home=pair[0], other=pair[1])(RS.light(name, x[:-1], F.Condition(extinction_dB=dB)), p, x[3], (7e3, 8.5e3, 1e4), **beside)
        return min(float(np.mean(n)), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def cloud(job):
    """a moving cloud for the same job with a number, which gives it atoms and random numbers of its own"""
    name, x, dB, q, number = job
    p, beside = _pulse(name, x, dB, q)
    core = RC.Core(RS.FIELD_G, RS.light(name, x[:-1], F.Condition(extinction_dB=dB)), (p,), *RS.SCHEMES[name]["pair"], levels=RS.LEVELS["default"], **beside)
    return RC.evaluate(core, [("pulse", 0), ("pump", x[3])], RS.COUNT, "%s %d" % (RS.CAMPAIGN, number), "default", seed=5 + number)


# the cooling by pulses of a second laser ---------------------------------------------------------------------------------------------------------------------
# The light of far() has crossed linear polarizations, which give the pulses on |1,0> their full Rabi frequency. The pumping light comes from the cooling laser in the forward beam, linearly polarized, so that it has both circular
# components. |1,0> is dark for them on F = 1 -> F' = 0. Linear light on F = 2 -> F' = 1 leaves two superpositions of the sublevels of F = 2 dark. The field turns them into bright ones at the Zeeman splitting of 4.5 MHz. With resonant
# pumping light that is on for some microseconds the rates of core.raman_cooling then hold (Whole of core.full_pulses), and with light 12 MHz below the line they fail.
PULSED = "m = 0"                                                   # the pulses of core.raman_schemes that this light drives
PULSED_LOWER, PULSED_UPPER = RS.LOWER[:3] + [3.0, 0.9] + RS.LOWER[5:] + [-40.0, -4.0, 0.3], RS.UPPER[:4] + [1.2] + RS.UPPER[5:] + [20.0, 4.0, 1.2]          # with the detunings of the pumping light on F = 1 -> F' = 0 and on F = 2 (MHz), and follow


def power_uW(rabi_kHz, q):
    """the power of the first beam in the core for the Rabi frequency of the pulse in the light q of response()"""
    field = 2 * np.pi * np.sqrt(1e6 * rabi_kHz * 1e-6 / q["rabi"]) * 1e6          # rad/s for a dipole factor of one
    E = 6.62607015e-34 / (2 * np.pi) * field / (C.D2["dipole_Cm"] / np.sqrt(2))
    return float(1e6 * 0.5 * 299792458.0 * 8.8541878128e-12 * E ** 2 * np.pi * (1e-6 * config.MODE_RADIUS_UM) ** 2 / 2)


def pumping(x, dB=None, sign=1):
    """the pumping light of the forward beam at the settings x: linear light on F = 1 -> F' = 0 and on F = 2 -> F' = 1, in impure light with unequal circular components, of which sign gives the stronger one"""
    a = 0.0 if dB is None else 10 ** (-dB / 20)
    part = {q: (1 + sign * q * a) / np.sqrt(1 + a * a) for q in (1, -1)}
    return tuple(RC.Pump(F_, excited, detuning, q, 1, 10 ** level * part[q], of=(1, -1)) for F_, excited, detuning, level in ((1, 0, x[6], x[5]), (2, 1, x[7], x[4])) for q in (1, -1))


def _pulsed(x, dB, q):
    """the pulse at the settings x in the light q of far(), and the photons of this light"""
    p = replace(RS.pulse(PULSED, x[:8], F.Condition(extinction_dB=dB), 0.0), shift=q["shift"], follow=x[8])
    part = 2e-3 * np.pi * x[2] * 0.42 * RC.clocked(x[1]) / AREA
    return p, dict(photons=(part * q["photons"], part * q["other"]), flips=0.0)


def estimate_pulsed(job):
    """<n> of the estimate of chapter 36 for the job (settings, extinction ratio, sign of its ellipse, light)"""
    x, dB, sign, q = job
    pair = RS.SCHEMES[PULSED]["pair"]
    try:
        p, beside = _pulsed(x, dB, q)
        n, _ = RC.Estimate("default", RS.LEVELS["default"], RS.FIELD_G, home=pair[0], other=pair[1])(pumping(x, dB, sign), p, x[3], (7e3, 8.5e3, 1e4), **beside)
        return min(float(np.mean(n)), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def cloud_pulsed(job):
    """a moving cloud for the same job with a number, which gives it atoms and random numbers of its own"""
    x, dB, sign, q, number = job
    p, beside = _pulsed(x, dB, q)
    core = RC.Core(RS.FIELD_G, pumping(x, dB, sign), (p,), *RS.SCHEMES[PULSED]["pair"], levels=RS.LEVELS["default"], **beside)
    return RC.evaluate(core, [("pulse", 0), ("pump", x[3])], RS.COUNT, "%s %d" % (RS.CAMPAIGN, number), "default", seed=5 + number)


# the cooling by pulses of the cooling laser through AOMs, close to the line ---------------------------------------------------------------------------------------
NEAR = {"m = 0": dict(settings=8, start=[231.8, 17.4, 215.0, 4.6, 1.18, 0.09, -9.8, -3.2, 0.3, 0.1], lower=[60.0, 6.0, 10.0, 2.0, 0.0, -1.3, -40.0, -4.0, 0.0, -1.0], upper=[420.0, 60.0, 400.0, 30.0, 1.2, 1.6, 20.0, 4.0, 1.2, 1.2]),
        "end": dict(settings=7, start=[230.0, 17.4, 210.0, 2.2, 1.35, 0.12, -11.0, 0.3, 0.1], lower=[60.0, 6.0, 10.0, 2.0, 0.0, -1.3, -60.0, 0.0, -1.0], upper=[420.0, 60.0, 400.0, 30.0, 1.8, 1.6, 40.0, 1.2, 1.2])}
# the settings of each scheme of core.raman_schemes, after them follow and the logarithm of the power of the second beam over that of the first, with the start of a search and its limits


def _near(job):
    """(pumping light, pulse, photons of the Raman beams, pumping time in us, light) of the job (scheme, settings, extinction ratio, sign of its ellipse, distance from the line in GHz)"""
    name, x, dB, sign, below_GHz = job
    n, c = NEAR[name]["settings"], F.Condition(extinction_dB=dB)
    q = near(RS.SCHEMES[name]["pair"][0][1], 10 ** x[-1], below_GHz)
    pulse = replace(RS.pulse(name, x[:n], c, 0.0), shift=q["shift"], follow=x[n])
    part = 2e-3 * np.pi * x[2] * 0.42 * RC.clocked(x[1]) / AREA
    return pumping(x, dB, sign) if name == PULSED else RS.light(name, x[:n], c), pulse, part * q["scattered"], x[3], q


def estimate_near(job):
    """<n> of the estimate of chapter 36 for a job of _near"""
    pair = RS.SCHEMES[job[0]]["pair"]
    try:
        pumps, pulse, photons, pump_us, _ = _near(job)
        n, _ = RC.Estimate("default", RS.LEVELS["default"], RS.FIELD_G, home=pair[0], other=pair[1])(pumps, pulse, pump_us, (7e3, 8.5e3, 1e4), scattered=photons)
        return min(float(np.mean(n)), 5.0)
    except (ValueError, np.linalg.LinAlgError):
        return np.nan


def cloud_near(job):
    """a moving cloud for the same job with a number, which gives it atoms and random numbers of its own"""
    *rest, number = job
    pumps, pulse, photons, pump_us, _ = _near(rest)
    core = RC.Core(RS.FIELD_G, pumps, (pulse,), *RS.SCHEMES[rest[0]]["pair"], levels=RS.LEVELS["default"], scattered=photons)
    return RC.evaluate(core, [("pulse", 0), ("pump", pump_us)], RS.COUNT, "near %d" % number, "default", seed=100 + number)
