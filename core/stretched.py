"""The stretched pairs: Lambda systems through |2',+2> in place of the clock pair, in a magnetic field tilted from the fiber axis (chapter 17).

The probe drives |1,+1> -> |2',+2> with the sigma+ part of its light, and the control drives one of two sublevels of F = 2:

  along    |2,+1> -> |2',+2> with sigma+, both beams circular, in a field near the fiber axis. |2,+2> has no sigma+ transition on the D1 line and collects
           the atoms. The pi part that a tilt of the field gives to the control empties it
  across   |2,+2> -> |2',+2> with pi, the forward beam linear in the plane of the field and the fiber, and the returned beam linear across that plane, in a
           field near the normal to the fiber

The light travels along the fiber, so that a beam is the sum of its two circular components about the axis (Scheme.forward, Scheme.returned: the amplitudes of
sigma+ and sigma-, of unit norm). core.d1.Structure turns them into components about the field. The four tones are those of one laser with the electro-optic and the
acousto-optic modulator of chapter 4: the forward beam carries the control and the F = 1 repumper, the returned beam the F = 2 repumper and the probe, shifted by
f_A, with the fraction R of the power. The probe and the control are coherent on every transition that they drive (core.d1.CoherentModel).

The coordinates of a search are those of chapter 6 with two for the field: log10 Delta (MHz), log10 of the ratio of the two Rabi frequencies of the pair, epsilon and
delta_eff (kHz), f_A (MHz), log10 R, the field (G) and its angle from the fiber axis (degrees). The sublevels are quantized along an axis at that angle, and a negative
field points against it."""
from dataclasses import dataclass

import numpy as np

from . import d1, dressed, ensemble as EN, manifold as MF, orbits as OB, parameters as par, threelevel as T

HALF = np.sqrt(0.5)


@dataclass(frozen=True)
class Scheme:
    name: str
    ground: tuple                 # the ground sublevels of the pair: that of the probe, that of the control
    excited: tuple                # the excited sublevel that they share
    light: str                    # the polarization of the two beams, a key of LIGHT
    more: tuple = ()              # a second Lambda system, whose excited sublevels keep the paths through F' = 1 coherent

    @property
    def probe(self):
        """the ground sublevel of the probe, as a Scheme of core.free names it"""
        return self.ground[0]

    @property
    def control(self):
        return self.ground[1]


def _unit(a, b):
    return a / np.hypot(a, b), b / np.hypot(a, b)


# the amplitudes (sigma+, sigma-) about the fiber axis of the forward and of the returned beam in a field at the angle tilt (rad) from the axis
LIGHT = {"clock": lambda tilt: ((0.0, 1.0), (1.0, 0.0)),                                           # sigma- and sigma+, as in the other chapters
         "circular": lambda tilt: ((1.0, 0.0), (1.0, 0.0)),                                        # both sigma+
         "elliptical": lambda tilt: (_unit(1.0, -np.tan(tilt / 2) ** 2),) * 2,                    # both without a sigma- part about the field
         "linear": lambda tilt: ((HALF, -HALF), (HALF, HALF))}                                     # in the plane of the field and the fiber, and across it
K = d1.structure.SHIFT            # the largest m of a level labeled F is F + K: K = 0 for 87Rb, and K = 1 for 85Rb, whose levels F = 2 and 3 carry the labels 1 and 2 (core.structure)
_ALONG = dict(ground=((1, 1 + K), (2, 1 + K)), excited=(2, 2 + K), more=(((1, K), (2, K)), ((2, 1 + K), (1, 1 + K))))
_ACROSS = dict(ground=((1, 1), (2, 2)), excited=(2, 2), more=(((1, 0), (2, 1)), ((2, 1), (1, 1))))
SCHEMES = {s.name: s for s in (Scheme("along", light="circular", **_ALONG), Scheme("along, elliptical", light="elliptical", **_ALONG),
                               Scheme("across", light="elliptical", **_ACROSS), Scheme("across, linear", light="linear", **_ACROSS),
                               Scheme("clock", ((1, -1), (2, 1)), (2, 0), "clock", (((1, 0), (2, 2)), ((2, 1), (1, 1)))),
                               Scheme("end", ((1, -1 - K), (2, 1 - K)), (2, -K), "clock", (((1, -K), (2, 2 - K)), ((2, 1 - K), (1, 1 - K)))))}          # the pair of the sublevel that a sigma-
                                                                   # pump on the lower level leaves dark: the clock pair in 87Rb, |2,-2> and |3,0> in 85Rb


@dataclass(frozen=True)
class TiltedTones(d1.FixedTones):
    """settings with given tones in a field of magnitude B_G at the angle tilt (rad) from the fiber axis"""
    tilt: float = 0.0


def amplitude(S, light, g, e):
    """the dipole amplitude of g -> e for a beam with the amplitudes light = (sigma+, sigma-) about the fiber axis"""
    return (light[0] * S.L[1] + light[1] * S.L[-1])[S.ge[e], S.g[g]]


def tone(name, f_MHz, light, direction, total_MHz):
    """the tone of a beam with the amplitudes light and the reduced Rabi frequency total_MHz of its whole power"""
    q = 1 if abs(light[0]) >= abs(light[1]) else -1
    a, b = light if q == 1 else light[::-1]
    return d1.Tone(name, f_MHz, q, direction, total_MHz * a, opposite=b / a)


def pair_shifts(model, scheme, tones, probe, control):
    """the light shifts (rad/us) of the two ground sublevels of the pair by every coupling but the two of the pair"""
    own, out = {(probe, scheme.ground[0], scheme.excited), (control, scheme.ground[1], scheme.excited)}, dict.fromkeys(scheme.ground, 0.0)
    for j, g, e, Om, D in model.couplings(tones):
        if g in out and (j, g, e) not in own:
            out[g] += abs(Om) ** 2 * D / (model.S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2)
    return out[scheme.ground[0]], out[scheme.ground[1]]


NEAREST_MHZ = 3.0                                                  # in place of core.d1.SECULAR_MIN_MHZ: near the best light the weak line lies 3 to 5 MHz from the two-photon resonance of |2,-2> and |1,0> with the returned
                                                                   # control, whose Raman coupling of 4 kHz is a thousand times smaller, and from that of |2,+2> and |2,-2> with the probe, which no two photons join


class StretchedProblem(OB.OrbitProblem):
    """the problem of core.ensemble with one of SCHEMES. With field_error_G and angle_error_deg every tone keeps the frequency and the power that it has at the
    field of the coordinates, while the field differs from it. With coherent False it takes the block model (core.d1.Model): the probe and the control are coherent on
    the pair alone, and every other coupling is a rate and a light shift. Its trajectories are several times faster, and it holds where the Zeeman splitting is far
    larger than the axial frequency and the light shifts. With extinction_dB both beams carry the orthogonal polarization that many decibels below them, coherent with
    the intended one at the phase phase_deg. With pump = (ground sublevel, excited sublevel, detuning in MHz, reduced Rabi frequency in MHz) a second drive of the
    electro-optic modulator adds a weak line to the forward beam on this transition, which the returned beam carries as well. A tuple of such lines adds one for each"""

    def __init__(self, scheme="along", line="D1", tensor=None, field_error_G=0.0, angle_error_deg=0.0, coherent=True, extinction_dB=None, phase_deg=0.0, pump=None):
        base = EN.problem(line, tensor)
        self.__dict__.update(base.__dict__)
        self.scheme = SCHEMES[scheme] if isinstance(scheme, str) else scheme
        self.blocks_spec = (dict(ground=self.scheme.ground, excited=(self.scheme.excited,)), dict(ground=self.scheme.more[0], excited=self.scheme.more[1]))[:2 if coherent else 1]
        self.coherent, self.secular, self._models, self._tilted = coherent, NEAREST_MHZ if coherent else False, {}, {}
        self.field_error_G, self.angle_error_deg, self.extinction_dB, self.phase_deg, self.pump = field_error_G, angle_error_deg, extinction_dB, phase_deg, pump
        self.names = list(base.names[:6]) + ["field (G)", "angle of the field from the fiber (degrees)"]
        self.steps, self.tolerances = list(base.steps) + [5.0], list(base.tolerances) + [0.2]
        self.lower, self.upper = list(base.lower) + [0.0], list(base.upper) + [90.0]

    def tilted(self, B_G, tilt):
        """the model on the axis in the field B_G at the angle tilt (rad) from the fiber axis"""
        key = (round(float(B_G), 12), round(float(tilt), 12))
        if key not in self._tilted:
            if len(self._tilted) > 64:
                self._tilted.clear()
            S = d1.Structure(B_G, self.U_MHz, tilt, self.line, self.tensor)
            self._tilted[key] = (d1.CoherentModel if self.coherent else d1.Model)(S, block=self.blocks_spec[0], extra_blocks=self.blocks_spec[1:])
            self._tilted[key].emission_tilt = float(tilt)
            self._tilted[key].every_path = getattr(self, "every_path", False)
        return self._tilted[key]

    def comb(self, x, model, delta_kHz=None):
        """(tones, probe, control) of the coordinates x: the pair at the Rabi frequencies that place its narrow resonance at epsilon, with its light-shifted sublevels
        detuned by delta_eff"""
        s, S = self.scheme, model.S
        forward, returned = LIGHT[s.light](S.tilt)
        if self.extinction_dB is not None:
            e = 10 ** (-self.extinction_dB / 20) * np.exp(1j * np.deg2rad(self.phase_deg))
            forward, returned = ((a - e * np.conj(b), b + e * np.conj(a)) for a, b in (forward, returned))
        D, dk, f_A, R = 10 ** x[0], x[3], x[4], 10 ** x[5]
        g1, g2 = s.ground
        Omega_c = np.sqrt(4 * T.OMEGA_Z * (d1.TWO_PI * D + T.OMEGA_Z) * T.placement_for(D, dk, x[2])) / np.sqrt(1 + 10 ** (2 * x[1]))
        control = Omega_c / d1.TWO_PI / abs(amplitude(S, forward, g2, s.excited))
        probe = 10 ** x[1] * Omega_c / d1.TWO_PI / abs(amplitude(S, returned, g1, s.excited))
        f_c, more = S.frequency(g2, s.excited, D), []
        for k, (g, e, detuning, rabi) in enumerate([] if self.pump is None else [self.pump] if not isinstance(self.pump[0][0], tuple) else self.pump):
            f, name = S.frequency(g, e, detuning), "dark-state pump" + (" %d" % (k + 1) if k else "")
            more += [tone(name, f, forward, 1, rabi), tone(name + ", returned", f + f_A, returned, -1, rabi * np.sqrt(R))]

        def tones(delta_kHz):
            f_p = S.frequency(g1, s.excited, D + 1e-3 * delta_kHz)
            return [tone("control", f_c, forward, 1, control), tone("probe", f_p, returned, -1, probe),
                    tone("F = 1 repumper", f_p - f_A, forward, 1, probe / np.sqrt(R)), tone("F = 2 repumper", f_c + f_A, returned, -1, control * np.sqrt(R))] + more
        if delta_kHz is None:
            delta_kHz = dk
            for _ in range(3):                                   # the shifts depend weakly on the detuning of the probe itself
                s1, s2 = pair_shifts(model, s, tones(delta_kHz), 1, 0)
                delta_kHz = dk - (s1 - s2) / d1.TWO_PI * 1e3
        return tones(delta_kHz), 1, 0

    def settings(self, x):
        x = np.asarray(x, float)
        B, tilt = float(x[6]), float(np.deg2rad(x[7]))
        fixed = tuple(self.comb(x, self.tilted(B, tilt))[0])
        D, dk = 10 ** x[0], x[3]
        return TiltedTones(D, T.placement_for(D, dk, x[2]), 10 ** x[1], dk, x[4], 10 ** x[5], B + self.field_error_G, fixed,
                           tilt=tilt + float(np.deg2rad(self.angle_error_deg)))

    def build(self, s, N=None, nodes=None):
        """the generator for one atom on the axis"""
        self.model = self.tilted(s.B_G, s.tilt)
        return self.model.build(list(s.fixed), 1, 0, N, nodes=nodes, secular=self.secular)

    def accepts(self, x):
        """whether no two tones that the model treats as incoherent lie within NEAREST_MHZ of a two-photon resonance"""
        try:
            s = self.settings(x)
            d1._refuse_near(self.tilted(s.B_G, s.tilt).near(list(s.fixed), 1, 0), self.secular)
            return True
        except d1.SecularError:
            return False


def fractions(light, tilt):
    """the shares (sigma+, sigma-, pi) about a field at the angle tilt (rad) from the fiber axis of the intensity of a beam with the amplitudes light about that axis"""
    turn = d1.wigner_d1(tilt)
    return tuple(float(abs(light[0] * turn[q + 1, 2] + light[1] * turn[q + 1, 0]) ** 2) for q in (1, -1, 0))


OPENED = tuple((g, e) for g in ((1, 1), (2, 1)) for e in ((2, 1), (1, 1), (2, 0), (1, 0))) + tuple(((2, 2), e) for e in ((2, 1), (1, 1)))      # the transitions out of the
                                                                   # three ground sublevels that |2',+2> feeds which a tilt of the field opens, but |2,+2> -> |2',+2>


def closed_form(problem, x):
    """the closed forms of Sects. T.36 and T.38 of the theory for the pair along the fiber at the coordinates x, in 1/s: the cooling rate A_-, the rates at which the pi part
    of the control empties |2,+2> and the sigma+ part of the probe empties |1,0>, the detunings (MHz) of the two tones from these transitions, the limit (Gamma / 4 Delta)^2 of
    the Lambda system alone, and <n> with the wait in |2,+2>"""
    D, r, B, tilt = 10 ** x[0], 10 ** x[1], x[6], np.deg2rad(x[7])
    G, wz = problem.model.S.gamma, T.OMEGA_Z
    Om = np.sqrt(4 * wz * (d1.TWO_PI * D + wz))
    Om_c = Om / np.sqrt(1 + r * r)
    A = 1e6 * dressed.rates(d1.TWO_PI * D, Om_c, r * Om_c, wz, G, 2 * T.ETA)[0]
    S = problem.tilted(B, tilt).S
    Eg, Ee = (lambda g: S.Eg[S.g[g]]), (lambda e: S.Ee[S.ge[e]])
    D22, D10 = D + Eg((2, 2)) - Eg((2, 1)), D + (Ee((2, 2)) - Ee((2, 1))) - (Eg((1, 1)) - Eg((1, 0)))
    W = 1e6 * dressed.scattering_rate(d1.TWO_PI * D22, 2 * np.tan(tilt / 2) * Om_c, G)
    W10 = 1e6 * dressed.scattering_rate(d1.TWO_PI * D10, HALF * r * Om_c, G)                       # the dipole factor of |1,0> -> |2',+1> is 1/4 against 1/2 of the pair
    floor = dressed.floor(d1.TWO_PI * D, G)
    return dict(cooling=float(A), emptying=float(W), emptying_10=float(W10), detuning_22_MHz=float(D22), detuning_10_MHz=float(D10), floor=float(floor),
                n=float(floor * (1 + 2 * A / (3 * W))))


def on_axis(problem, x, N=12, nodes=4, state=(1, -1), start="default", t_us=1e4, order=8):
    """<n> after the time t_us of one atom on the axis, with the populations of the ground sublevels, from core.lindblad.Generator.evolve_quick"""
    L = problem.build(problem.settings(x), N, nodes)
    rho = L.evolve_quick(problem.model.start(L, par.STARTS[start][1], state=state), t_us, order=order, tol=1e-7)
    ground = MF.ground_populations(problem.model, MF.internal_populations(L, rho))
    return dict(n_10ms=MF.occupation(L, rho), lost=1.0 - float(np.real(L.trace(rho))), ground={"%d,%+d" % g: float(p) for g, p in ground.items()})
