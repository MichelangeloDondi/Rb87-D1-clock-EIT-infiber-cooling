"""Tests of core/d1.py: the branching ratios, the adiabatic elimination of a tone against the explicit master equation of the sixteen
sublevels, and the refusal of settings at which two incoherent tones form a two-photon resonance."""
import os
import sys
import numpy as np
from scipy.linalg import expm
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import d1, structure, lindblad as LB
from core.checks import report, finish

S = d1.Structure(0.0, 0.0)
model = d1.Model(S)
states = structure.STATES

# the decay of every excited sublevel sums to Gamma over the ground sublevels and the polarizations
total = [sum(abs(S.A[q][S.g[e], S.g[g]]) ** 2 for g in states for q in (-1, 0, 1)) for e in states]
report("the branching ratios of every excited sublevel sum to one", max(abs(t - 1) for t in total) < 1e-12,
       "largest deviation %.1e" % max(abs(t - 1) for t in total))

# one weak sigma+ tone near |2,-1> -> |1',0>, alone: the eliminated model against the explicit master equation of the sixteen sublevels,
# without motion, in the frame of the tone, both by the exact exponential of the generator. The probe and the control of the
# coherent block carry no power
for detuning in (0.0, 30.0):
    f = S.frequency((2, -1), (1, 0), detuning)
    rabi0 = 0.6
    tones = [d1.Tone("control", S.frequency((2, 1), (2, 0), 200.0), -1, 1, 0.0), d1.Tone("probe", S.frequency((1, -1), (2, 0), 200.0), 1, -1, 0.0),
             d1.Tone("F = 2 repumper", f, 1, -1, rabi0)]
    L = model.build(tones, 1, 0, N=1, eta=0.0)
    start = [np.zeros((n, n), complex) for n in L.n]
    b, i = model.where[("ground", (2, -2))]
    start[b][i, i] = 1.0
    x0 = L.from_blocks(start)
    t = 4.0
    Gb = np.array([L.apply(e) for e in np.eye(x0.size, dtype=complex)]).T          # the generator, column by column
    xe = expm(t * Gb) @ x0
    elim = {s: float(np.real(L.block(xe, model.where[("ground", s)][0])[model.where[("ground", s)][1], model.where[("ground", s)][1]]))
            for s in states}
    # the explicit model: ground sublevels 0..7, excited 8..15; H in the frame of the tone, the decay split by polarization and final level
    G = d1.GAMMA
    H = np.zeros((16, 16), complex)
    H[:8, :8] = np.diag(2 * np.pi * S.Eg)
    H[8:, 8:] = np.diag(2 * np.pi * (S.Ee - f))
    for e in states:
        for g in states:
            a = S.A[1][S.g[e], S.g[g]]
            H[8 + S.g[e], S.g[g]] += 0.5 * 2 * np.pi * rabi0 * a
            H[S.g[g], 8 + S.g[e]] += 0.5 * 2 * np.pi * rabi0 * a
    K = np.diag([0.0] * 8 + [G] * 8).astype(complex)
    jumps = []
    for e in states:
        for g in states:
            for q in (-1, 0, 1):
                a = S.A[q][S.g[e], S.g[g]]
                if abs(a) > 1e-12:
                    A = np.zeros((16, 16), complex)
                    A[S.g[g], 8 + S.g[e]] = np.sqrt(G) * abs(a)
                    jumps.append(A)
    full = LB.Lindblad(H, K, [(jumps, [(1.0, np.eye(1))])], (16, 1))
    r0 = np.zeros((16, 16), complex)
    r0[S.g[(2, -2)], S.g[(2, -2)]] = 1.0
    xf = (expm(t * full.matrix().toarray()) @ r0.ravel()).reshape(16, 16)
    expl = {s: float(np.real(xf[S.g[s], S.g[s]])) / float(np.real(np.trace(xf[:8, :8]))) for s in states}
    diff = max(abs(elim[s] - expl[s]) for s in states)
    # the rate description neglects the excited population, of the order of the saturation parameter of the strongest transition
    sat = max(2 * (2 * np.pi * rabi0 * abs(S.A[1][S.g[e], S.g[g]])) ** 2 / (G ** 2 + 4 * (2 * np.pi * detuning) ** 2) for e in states for g in states)
    report("one tone %g MHz from |2,-1> -> |1',0>: ground populations after %g us, eliminated against explicit within the saturation "
           "parameter" % (detuning, t), diff < sat, "largest difference %.1e, saturation %.1e; |2,-2> %.4f against %.4f"
           % (diff, sat, elim[(2, -2)], expl[(2, -2)]))

# two repumpers that both sit on their transitions to F' = 1 form a two-photon resonance, which the model refuses
tones = [d1.Tone("control", S.frequency((2, 1), (2, 0), 200.0), -1, 1, 30.0), d1.Tone("probe", S.frequency((1, -1), (2, 0), 200.0), 1, -1, 1.0),
         d1.Tone("F = 1 repumper", S.frequency((1, 1), (1, 0), 0.0), -1, 1, 1.0), d1.Tone("F = 2 repumper", S.frequency((2, -1), (1, 0), 0.0), 1, -1, 1.0)]
try:
    model.build(tones, 1, 0, N=2)
    refused = False
except d1.SecularError:
    refused = True
report("two repumpers at a two-photon resonance are refused", refused)
tones[2] = d1.Tone("F = 1 repumper", S.frequency((1, 1), (1, 0), -10.0), -1, 1, 1.0)
tones[3] = d1.Tone("F = 2 repumper", S.frequency((2, -1), (1, 0), 10.0), 1, -1, 1.0)
try:
    model.build(tones, 1, 0, N=2)
    accepted = True
except d1.SecularError:
    accepted = False
report("two repumpers 20 MHz from the two-photon resonance are accepted", accepted)
# the second Lambda system |1,0> - |2',+1> - |2,+2> as a further coherent block: the order of the blocks does not change the populations,
# and the coherence of the second Lambda system traps population in its dark state at zero field, where the probe and the control are
# two-photon resonant on it, more than at the clock field, where they are 4.5 MHz from that resonance
from core import trap  # noqa: E402
U = trap.depth_MHz()


def ground(B, block, extra, N=6, t=200.0):
    m = d1.Model(d1.Structure(B, U), block=block, extra_blocks=extra)
    S2 = m.S
    tns = [d1.Tone("control", S2.frequency((2, 1), (2, 0), 30.0), -1, 1, 12.0), d1.Tone("probe", S2.frequency((1, -1), (2, 0), 30.0), 1, -1, 1.4),
           d1.Tone("F = 1 repumper", S2.frequency((1, 1), (1, 0), -10.0), -1, 1, 1.0),
           d1.Tone("F = 2 repumper", S2.frequency((2, -1), (1, 0), 10.0), 1, -1, 1.0)]
    L = m.build(tns, 1, 0, N=N)
    x = L.evolve(m.start(L, 30.0), [t], gamma=0.1 * t, m=30)[0]
    out = {}
    for g in states:
        b, i = m.where[("ground", g)]
        out[g] = float(np.real(np.trace(L.block(x, b)[i * N:(i + 1) * N, i * N:(i + 1) * N])))
    return out


excess = {}
for B in (0.0, structure.clock_field(U)):
    a, b, c = ground(B, d1.CLOCK_BLOCK, (d1.SECOND_BLOCK,)), ground(B, d1.SECOND_BLOCK, (d1.CLOCK_BLOCK,)), ground(B, d1.CLOCK_BLOCK, ())
    report("two coherent blocks in either order give the same populations, at B = %.3f G" % B, max(abs(a[g] - b[g]) for g in a) < 1e-10,
           "largest difference %.1e" % max(abs(a[g] - b[g]) for g in a))
    excess[B] = (a[(1, 0)] + a[(2, 2)]) / (c[(1, 0)] + c[(2, 2)]) - 1
B = structure.clock_field(U)
a, b = ground(B, d1.CLOCK_F1_BLOCK, (d1.SECOND_F1_BLOCK,)), ground(B, d1.SECOND_F1_BLOCK, (d1.CLOCK_F1_BLOCK,))
report("two coherent blocks with two excited sublevels each, in either order, give the same populations",
       max(abs(a[g] - b[g]) for g in a) < 1e-10, "largest difference %.1e" % max(abs(a[g] - b[g]) for g in a))
report("the coherent second Lambda system traps more population at zero field than at the clock field",
       excess[0.0] > 2 * excess[structure.clock_field(U)] > 0, "excess %.3f at zero field, %.3f at the clock field" % tuple(excess.values()))
# a field tilted from the fiber axis: without tilt the couplings are those of the axial field; perpendicular to the beams, each sigma beam
# along the axis is half pi and a quarter of each sigma along the field, so that every ground sublevel couples with one third of the strength
S0, St = d1.Structure(0.05, U), d1.Structure(0.05, U, 0.0)
report("a field without tilt gives the couplings of the axial field", all(np.array_equal(St.L[q], S0.A[q]) for q in (-1, 1)))
Sp = d1.Structure(0.05, U, np.pi / 2)
strength = [np.sum(np.abs(Sp.L[q]) ** 2, axis=0) for q in (-1, 1)]
report("a field perpendicular to the beams: every ground sublevel couples with one third of the strength",
       max(np.max(np.abs(x - 1 / 3)) for x in strength) < 1e-12)
report("the rotation of the polarization is orthogonal", np.allclose(d1.wigner_d1(0.4) @ d1.wigner_d1(0.4).T, np.eye(3)))
# every tone drives both ground hyperfine levels: the sigma- control near |2,+1> -> |2',0> also drives the five sigma- transitions out of
# F = 1, about 6.8 GHz below resonance, and the sigma+ probe near |1,-1> -> |2',0> the seven sigma+ transitions out of F = 2, about 6.8 GHz
# above it. The model keeps all of them, with the light shift and the scattering of an eliminated coupling (Model.couplings, Model.build)
tones = [d1.Tone("control", S.frequency((2, 1), (2, 0), 45.0), -1, 1, 15.0), d1.Tone("probe", S.frequency((1, -1), (2, 0), 45.0), 1, -1, 1.8)]
far = [(tones[j].name, g, e, D / d1.TWO_PI) for j, g, e, Om, D in model.couplings(tones) if abs(D) > d1.TWO_PI * 3000.0]
count = {name: sum(1 for n, g, e, D in far if n == name) for name in ("control", "probe")}
ranges = {name: (min(D for n, g, e, D in far if n == name), max(D for n, g, e, D in far if n == name)) for name in count}
report("every tone drives the other ground hyperfine level about 6.8 GHz from resonance, and the model keeps these couplings: the control "
       "on the five sigma- transitions out of F = 1, the probe on the seven sigma+ transitions out of F = 2",
       count == {"control": 5, "probe": 7} and {g[0] for n, g, e, D in far if n == "control"} == {1}
       and {g[0] for n, g, e, D in far if n == "probe"} == {2} and -7.7e3 < ranges["control"][0] and ranges["control"][1] < -5.9e3
       and 5.9e3 < ranges["probe"][0] and ranges["probe"][1] < 7.7e3,
       "%s, detunings %s MHz" % (count, {k: tuple(round(x) for x in v) for k, v in ranges.items()}))
L_far = model.build(tones, 1, 0, N=1, eta=0.0)
report("the model built with these tones holds a block for every ground sublevel, so that the couplings out of the other hyperfine level "
       "act on the atoms there", len(L_far.n) == 1 + 6, "%d blocks" % len(L_far.n))

finish()