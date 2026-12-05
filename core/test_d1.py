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
finish()
