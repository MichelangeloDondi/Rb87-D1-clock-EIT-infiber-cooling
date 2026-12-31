"""The D1 manifold of 87Rb in the lattice: the eight ground and eight excited sublevels, driven by a set of tones, with the axial motion.

The sublevel energies and the dipole matrix elements are those of core/structure.py at the magnetic field B and the lattice depth U, from
the full diagonalization of the hyperfine, Zeeman and Stark terms. Each tone has a frequency f (MHz, relative to the D1 line), a
polarization q (+1 for sigma+, -1 for sigma-), a direction (+1 along +z, -1 along -z) and a reduced Rabi frequency Omega_0/2pi = d E_0/h,
so that it drives g -> e with Omega = Omega_0 A_q[e, g] at the detuning D = f - (E_e - E_g).

The couplings are treated in two ways (chapter 3, Appendix C):
  - the coherent block: the probe on |g_a> -> |e> and the control on |g_b> -> |e>, for the excited sublevels e of the block, enter the
    Hamiltonian with the recoil of the absorbed photon, in the frame rotating with the two tones, as in chapter 1;
  - every other coupling of a tone to a transition is eliminated adiabatically: it shifts the ground sublevel by Omega^2 D / (Gamma^2 +
    2 Omega^2 + 4 D^2) and excites it at the rate Gamma Omega^2 / (Gamma^2 + 2 Omega^2 + 4 D^2), after which the excited sublevel decays
    to every ground sublevel with its branching ratio sum_q |A_q[e, g']|^2 and with the emission pattern of its polarization.
The tones differ in frequency by much more than the widths of the resonances they drive, so that no other two-photon resonance links the
sublevels and the processes add incoherently. The density matrix is then block diagonal: the coherent block, and one block for each other
ground sublevel, each with its full motional density matrix (core.lindblad.BlockLindblad). Model.raman_detunings lists every pair of
couplings that this treatment assumes incoherent, and Model.build refuses settings at which one of them is near a two-photon resonance.

A magnetic field tilted from the fiber axis gives each beam a pi and an opposite-sigma component along the field, which link Zeeman
sublevels of one hyperfine level, and the sublevels of different Lambda systems, a few Zeeman splittings from two-photon resonance. The
block model refuses such settings, and CoherentModel describes them: the probe and the control coherent on every transition they drive,
in one density matrix of the sixteen sublevels (core.lindblad.Lindblad).

Units: angular frequencies in rad/us, times in us; frequencies in the arguments in MHz.
"""
from dataclasses import dataclass
from functools import lru_cache
import numpy as np
from scipy.special import roots_legendre
from . import structure, lindblad as LB, threelevel as T, motion as MO, parameters as par, constants as KC

TWO_PI = 2 * np.pi
GAMMA = T.GAMMA
EMISSION_NODES = 8
GROUND = [("ground",) + s for s in structure.STATES]
EXCITED = [("excited",) + s for s in structure.STATES]
CLOCK_BLOCK = dict(ground=((1, -1), (2, 1)), excited=((2, 0),))     # the clock Lambda system through |2',0>
SECOND_BLOCK = dict(ground=((1, 0), (2, 2)), excited=((2, 1),))   # the second Lambda system of the probe and the control
# chapter 7: both Lambda systems with the interference through F' = 1 as well as F' = 2
CLOCK_F1_BLOCK = dict(ground=CLOCK_BLOCK["ground"], excited=((2, 0), (1, 0)))
SECOND_F1_BLOCK = dict(ground=SECOND_BLOCK["ground"], excited=((2, 1), (1, 1)))
# every Lambda system |1,m> and |2,m+2> of the sigma+ probe and the sigma- control, with both excited levels: the two above in 87Rb, and four in 85Rb, whose lower ground level has five sublevels
LAMBDA_BLOCKS = (CLOCK_F1_BLOCK, SECOND_F1_BLOCK) + tuple(
    dict(ground=((1, m), (2, m + 2)), excited=tuple((F, m + 1) for F in (2, 1) if (F, m + 1) in structure.STATES)) for m in (-2, 1) if (1, m) in structure.STATES and (2, m + 2) in structure.STATES)


@dataclass(frozen=True)
class Tone:
    name: str
    f_MHz: float              # frequency relative to its line
    q: int                    # polarization: +1 sigma+, -1 sigma-
    direction: int            # +1 along +z, -1 along -z
    rabi0_MHz: float          # reduced Rabi frequency Omega_0/2pi = d E_0 / h
    line: str = ""            # the line it drives when it is not that of the model: "D1" or "D2" (Model.other_line)
    opposite: complex = 0.0   # the amplitude of the opposite circular component over that of q, with its phase: an elliptical polarization, whose two
                              # components CoherentModel holds coherent
    reflected: complex = 0.0  # the amplitude of the same light that runs back over that of the tone, with its phase at the center of the site: a standing wave
    leg: int = 0              # 1 or 2: beside the probe or the control, a further tone that CoherentModel holds coherent on this ground level (CoherentModel.rotation)
    spared: tuple = ()        # the ground sublevels on which the opposite component does not act, for the weight of single transitions (chapter 14, stage transitions)


def wigner_d1(theta):
    """the rotation matrix d^1_{q' q}(theta) about an axis perpendicular to z, indexed [q' + 1, q + 1]: the component q' along the tilted
    axis of a unit spherical vector of component q along z"""
    c, s = np.cos(theta), np.sin(theta)
    r = np.sqrt(0.5) * s
    return np.array([[0.5 * (1 + c), r, 0.5 * (1 - c)],
                     [-r, c, r],
                     [0.5 * (1 - c), -r, 0.5 * (1 + c)]])


class Structure:
    """the energies (MHz) and the dipole matrix elements A_q[e, g] of the D1 line (line "D1") or of the D2 line (line "D2", 5P3/2 with
    its tensor light shift in full, diagonal or off, core.structure.eigenstates_d2) at the field B (G) and the lattice depth U/h (MHz). The
    sublevels are quantized along the field. A field tilted by the angle tilt from the fiber axis turns the polarization q of a tone, defined
    along the fiber axis, into the components sum_q' d^1_{q' q}(tilt) along the field: L[q] is the dipole matrix of a tone of polarization
    q along the fiber axis, and L = A without tilt. excited lists the excited sublevels, g and ge index the ground and the excited ones,
    gamma is the natural linewidth of the line (rad/us), eta_ratio the Lamb-Dicke parameter of its light over that of the D1 line, and
    dipole_ratio its dipole of the Rabi frequencies over that of the D1 line (core.structure.rabi_dipole_Cm), which enters the powers"""

    def __init__(self, B_G=0.0, U_MHz=0.0, tilt=0.0, line="D1", tensor="diagonal"):
        self.B_G, self.U_MHz, self.tilt, self.line, self.tensor = B_G, U_MHz, tilt, line, tensor
        self.Eg = structure.eigenstates("5S1/2", B_G, U_MHz)[0]
        if line == "D1":
            self.Ee = structure.eigenstates("5P1/2", B_G, U_MHz)[0]
            self.A = structure.absorption(B_G, U_MHz)
            self.excited, self.gamma, self.eta_ratio = list(structure.STATES), GAMMA, 1.0
        elif line == "D2":
            self.Ee = structure.eigenstates_d2(B_G, U_MHz, tensor, tilt)[0]
            self.A = structure.absorption_d2(B_G, U_MHz, tensor, tilt)
            self.excited, self.gamma = list(structure.STATES_D2), TWO_PI * KC.D2["gamma_MHz"]
            self.eta_ratio = KC.D1["wavelength_nm"] / KC.D2["wavelength_nm"]
        else:
            raise ValueError("the line is 'D1' or 'D2', not %r" % (line,))
        self.dipole_ratio = structure.rabi_dipole_Cm(line) / structure.rabi_dipole_Cm("D1")
        d = wigner_d1(tilt)
        self.L = {q: sum(d[qp + 1, q + 1] * self.A[qp] for qp in (-1, 0, 1)) for q in (-1, 1)}
        self.g = {s: i for i, s in enumerate(structure.STATES)}
        self.ge = {s: i for i, s in enumerate(self.excited)}

    def a(self, q, g, e):
        """|A_q[e, g]|, the dipole factor of g -> e for the polarization q along the field"""
        return abs(self.A[q][self.ge[e], self.g[g]])

    def transition_MHz(self, g, e):
        """the frequency of g -> e relative to the line"""
        return self.Ee[self.ge[e]] - self.Eg[self.g[g]]

    def frequency(self, g, e, detuning_MHz):
        """the frequency of a tone detuned by the given amount from g -> e"""
        return self.transition_MHz(g, e) + detuning_MHz


@lru_cache(maxsize=512)
def _other(B_G, U_MHz, line):
    """the Structure of the other line at one field and depth, with the full tensor light shift, for the tones that drive it"""
    return Structure(B_G, U_MHz, 0.0, line, "full")


def _kernels(N, eta, nodes=EMISSION_NODES, motion=MO.LATTICE, tilt=0.0):
    """the recoil kernels, indexed by (absorbed direction, emitted polarization type): exp(i (direction - u) eta x) over the emission
    pattern of a sigma (3 (1 + c^2) / 8) or pi (3 (1 - c^2) / 4) photon, u = cos(theta) of the emitted photon on the fiber axis and c its cosine on the
    quantization axis. With that axis at the angle tilt (rad) from the fiber, the mean of c^2 over the azimuth is u^2 cos^2(tilt) + (1 - u^2) sin^2(tilt) / 2"""
    u, w = roots_legendre(nodes)
    c2 = u ** 2 * np.cos(tilt) ** 2 + (1 - u ** 2) * np.sin(tilt) ** 2 / 2 if tilt else u ** 2
    out, index = [], {}
    for direction in (0, 1, -1):
        for kind, pattern in (("sigma", 3 / 8 * (1 + c2)), ("pi", 3 / 4 * (1 - c2))):
            index[(direction, kind)] = len(out)
            out.append((w * pattern, [motion.recoil(N, (direction - ui) * eta) for ui in u]))
    return out, index


FAR_MHZ = None                # None keeps every coupling; a number leaves out those farther from resonance (Model.couplings), for the
                              # test of the couplings of each tone to the other ground hyperfine level, several GHz away
SECULAR_MIN_MHZ = 5.0         # the smallest two-photon detuning, between tones treated incoherently, at which the treatment is accepted
EXCITED_OFF = ()              # the excited hyperfine levels F' whose couplings are left out (Model.couplings), for the effect of each level of
                              # the D2 line; empty by default
COUPLINGS_OFF = ()            # pairs (ground sublevel, excited sublevel) whose couplings to every tone are left out (Model.couplings), for the
                              # effect of single transitions, such as the cycling transition |2,-2> -> |3',-3> of the D2 line; empty by default


class SecularError(ValueError):
    pass


def start_weights(state):
    """the ground sublevels of a start and their weights: one sublevel (F, m), with the weight one, or a dict {(F, m): weight} of
    non-negative weights, normalized to one"""
    if isinstance(state, dict):
        assert all(w >= 0 for w in state.values()) and sum(state.values()) > 0
        total = float(sum(state.values()))
        return {tuple(g): float(w) / total for g, w in state.items() if w > 0}
    return {tuple(state): 1.0}


def _refuse_near(pairs, secular=True):
    """SecularError for the first pair of raman_detunings within SECULAR_MIN_MHZ of a two-photon resonance, or within secular if that is a number of MHz, unless secular is False"""
    limit = SECULAR_MIN_MHZ if secular is True else float(secular)
    near = [r for r in pairs if abs(r[-1]) < limit]
    if near:
        raise SecularError("two couplings treated incoherently within %.0f MHz of a two-photon resonance: %s and %s, %s -> %s via %s, "
                           "%.4f MHz" % ((limit,) + near[0]))


class Model:
    """the D1 manifold driven by tones, with the coherent block of core.d1.CLOCK_BLOCK (or another one) and the axial motion of core.motion
    (the lattice site by default)"""

    def __init__(self, structure_, block=CLOCK_BLOCK, motion=MO.LATTICE, extra_blocks=()):
        self.S = structure_
        self.block = block                       # the coherent block of the clock Lambda system
        self.extra_blocks = tuple(extra_blocks)  # further coherent Lambda systems of the probe and the control (chapter 6)
        self.emission_tilt = 0.0                 # the angle of the axis of the emission patterns from the fiber: the fiber itself for the small tilts of chapters 6 to
                                                 # 14, and the field in core.stretched
        self.motion = motion

    @property
    def coherent(self):
        """the coherent blocks, the clock block first: each the ground sublevels (probe, control) and the excited sublevels"""
        return [self.block] + list(self.extra_blocks)

    def absorbed(self, N, tone, eta):
        """the recoil of a photon absorbed from a tone, with the part of its light that runs back (Tone.reflected)"""
        R = self.motion.recoil(N, tone.direction * eta)
        return R + tone.reflected * self.motion.recoil(N, -tone.direction * eta) if tone.reflected else R

    def layout(self):
        """(sublevel, block, index) of every ground sublevel outside the clock pair, in the order of the blocks of build"""
        out = [(g, 1 + k, r) for k, blk in enumerate(self.extra_blocks) for r, g in enumerate(blk["ground"])]
        inside = [g for blk in self.coherent for g in blk["ground"]]
        singles = [s for s in structure.STATES if s not in inside]
        return out + [(g, len(self.coherent) + i, 0) for i, g in enumerate(singles)]

    def couplings(self, tones):
        """every coupling of a tone to a transition: (tone index, g, e, Omega in rad/us, detuning D in rad/us). With the module setting
        FAR_MHZ, the couplings farther than it from resonance, those of each tone to the other ground hyperfine level, are left out, for the
        test of what they contribute (core.manifold.run_far); by default every coupling is kept"""
        states, excited = structure.STATES, self.S.excited
        return [(j, states[g], excited[e], Om[e, g], D[e, g]) for j, (Om, D, there) in enumerate(self.arrays(tones)) for e, g in zip(*np.nonzero(there))]

    def arrays(self, tones):
        """the couplings of each tone as arrays over the excited sublevels (rows) and the ground sublevels (columns): (Omega in rad/us, detuning D in rad/us, whether the coupling exists)"""
        S, states, out = self.S, structure.STATES, []
        gap = np.subtract.outer(np.asarray(S.Ee), np.asarray(S.Eg))          # transition_MHz of every pair of sublevels
        allowed = np.array([[e[0] not in EXCITED_OFF and (g, e) not in COUPLINGS_OFF for g in states] for e in S.excited]) if EXCITED_OFF or COUPLINGS_OFF else np.ones(gap.shape, bool)
        for t in tones:
            A = S.L[t.q] + t.opposite * (S.L[-t.q] * [g not in t.spared for g in states] if t.spared else S.L[-t.q]) if t.opposite else S.L[t.q]
            D = TWO_PI * (t.f_MHz - gap)
            there = allowed & (np.abs(A) > 1e-12) & (t.line in ("", S.line))          # a tone on the other line drives no transition of this one (other_line)
            out.append((TWO_PI * t.rabi0_MHz * A, D, there if FAR_MHZ is None else there & (np.abs(D) <= TWO_PI * FAR_MHZ)))
        return out

    def other_line(self, tones):
        """the action of the tones on the other line of the alkali doublet, whose light couples no Lambda system: (g, rate out of g, light shift
        of g, [(ground sublevel g', emitted polarization, rate of g -> g')], direction of the tone) for each tone and ground sublevel, in
        rad/us. The excited level is diagonalized with the hyperfine, Zeeman and light shifts of the site, the full tensor term included,
        and each of its eigenstates is eliminated. The interference of two eigenstates in one scattering event is left out"""
        out = []
        for t in tones:
            if t.line in ("", self.S.line):
                continue
            S = _other(self.S.B_G, self.S.U_MHz, t.line)
            G = S.gamma
            for g in structure.STATES:
                Om = TWO_PI * t.rabi0_MHz * S.L[t.q][:, S.g[g]]
                if t.opposite and g not in t.spared:              # the modulus: of one tone the ground sublevels it links are not held coherent here
                    Om = np.abs(Om + TWO_PI * t.rabi0_MHz * t.opposite * S.L[-t.q][:, S.g[g]])
                D = TWO_PI * (t.f_MHz - (S.Ee - S.Eg[S.g[g]]))
                den = G ** 2 + 2 * Om ** 2 + 4 * D ** 2
                R = G * Om ** 2 / den
                if R.sum() <= 0:
                    continue
                to = [(g2, q, float(R @ S.A[q][:, S.g[g2]] ** 2)) for g2 in structure.STATES for q in (-1, 0, 1)]
                out.append((g, float(R.sum()), float((Om ** 2 * D / den).sum()), [r for r in to if r[2] > 1e-15], t.direction))
        return out

    def raman_detunings(self, tones, probe, control):
        """the two-photon detunings (MHz), (E_g + f_j) - (E_g' + f_k), of every pair of couplings (j, g, e) and (k, g', e) of the tones that
        link two ground sublevels g != g' through a common excited sublevel e and that the model treats incoherently, the pairs of a single
        tone (j = k) included. The incoherent treatment requires all of them to be large. Two kinds of pairs are left out: those that the
        model holds coherent, and those of the probe and the control that it treats incoherently by construction (by_construction). With
        the field along the axis, every pair left in lies about a ground hyperfine splitting, or the shift of the acousto-optic modulator,
        from resonance. A field tilted from the axis gives each beam a pi and an opposite-sigma component along the field, whose pairs link
        sublevels of one hyperfine level, or of different Lambda systems, a few Zeeman splittings from resonance"""
        by_e = {}
        for j, g, e, Om, D in self.couplings(tones):
            by_e.setdefault(e, []).append((j, g))
        Eg = lambda g: self.S.Eg[self.S.g[g]]
        out = []
        for e, lst in by_e.items():
            for i, (j, g) in enumerate(lst):
                for k2, g2 in lst[i + 1:]:
                    if g != g2 and not self._left_out(tones, probe, control, (j, g), (k2, g2), e):
                        out.append((tones[j].name, tones[k2].name, g, g2, e, Eg(g) + tones[j].f_MHz - Eg(g2) - tones[k2].f_MHz))
        return out

    def near(self, tones, probe, control, limit_MHz=None):
        """the pairs of raman_detunings within limit_MHz of a two-photon resonance, by default SECULAR_MIN_MHZ, found without the list of the others"""
        states, excited, out, limit_MHz = structure.STATES, self.S.excited, [], SECULAR_MIN_MHZ if limit_MHz is None else limit_MHz
        there, G = np.array([q[2] for q in self.arrays(tones)]), len(states)
        x = (np.array([t.f_MHz for t in tones])[:, None] + np.array([self.S.Eg[self.S.g[g]] for g in states])).ravel()          # over the tones and the ground sublevels
        gap = x[:, None] - x[None, :]
        a, b = np.nonzero(np.triu(np.abs(gap) < limit_MHz, 1))
        a, b = a[a % G != b % G], b[a % G != b % G]
        first = [int(np.argmax(there[:, i].any(axis=1))) if there[:, i].any() else len(tones) for i in range(len(excited))]          # the excited sublevels in the order of couplings()
        for i in sorted(range(len(excited)), key=lambda i: (first[i], i)):
            on = there[:, i].ravel()
            for u, v in zip(a[on[a] & on[b]], b[on[a] & on[b]]):
                (j, g), (k2, g2) = divmod(int(u), G), divmod(int(v), G)
                if not self._left_out(tones, probe, control, (j, states[g]), (k2, states[g2]), excited[i]):
                    out.append((tones[j].name, tones[k2].name, states[g], states[g2], excited[i], float(gap[u, v])))
        return out

    def held_levels(self):
        """the excited hyperfine levels F' of which the coherent blocks hold sublevels"""
        return {e[0] for blk in self.coherent for e in blk["excited"]}

    def by_construction(self, tones, probe, control, a, b, e):
        """whether the pair of couplings a = (j, g) and b = (k, g') through e belongs to the probe and the control and is treated
        incoherently by the construction of the model, as the chapters state: a pair through an excited hyperfine level of which no
        coherent block holds a sublevel (the paths through F' = 1 before chapter 7), or a pair on the two ground sublevels of a Lambda system
        that the polarizations of the two tones form along the axis, |1, m> and |2, m + q_probe - q_control> (the second Lambda system
        before chapter 6)"""
        (j, g), (k, g2) = a, b
        if {j, k} != {probe, control}:
            return False
        gp, gc = (g, g2) if j == probe else (g2, g)
        return e[0] not in self.held_levels() or (gp[0] == 1 and gc[0] == 2 and gc[1] - gp[1] == tones[probe].q - tones[control].q)

    def _left_out(self, tones, probe, control, a, b, e):
        """the pairs that raman_detunings leaves out of the block model: the probe on g_a and the control on g_b of one coherent block,
        through one of its excited sublevels, and the pairs incoherent by construction"""
        if any(e in blk["excited"] and {a, b} == {(probe, blk["ground"][0]), (control, blk["ground"][1])} for blk in self.coherent):
            return True
        return self.by_construction(tones, probe, control, a, b, e)

    def build(self, tones, probe, control, N=None, eta=None, nodes=None, secular=True):
        """the generator for the tones, with tones[probe] on g_a -> e and tones[control] on g_b -> e coherent; the others eliminated. A pair
        of couplings treated incoherently (raman_detunings) within SECULAR_MIN_MHZ of a two-photon resonance is refused (SecularError),
        unless secular is False, which only a validation that quantifies the neglected coherence may use, or a smaller distance in MHz. eta
        defaults to the Lamb-Dicke parameter of the light of the line"""
        N, nodes = N or self.motion.bound, nodes or EMISSION_NODES
        eta = T.ETA * self.S.eta_ratio if eta is None else eta
        G = self.S.gamma
        _refuse_near(self.near(tones, probe, control), secular)
        coherent = self.coherent
        inside = [g for blk in coherent for g in blk["ground"]]              # the ground sublevels of the coherent blocks
        outside = [s for s in structure.STATES if s not in inside]
        nbs = [2 + len(blk["excited"]) for blk in coherent]
        where = {}
        for k, blk in enumerate(coherent):
            where.update({("ground", g): (k, r) for r, g in enumerate(blk["ground"])})
            where.update({("excited", e): (k, 2 + i) for i, e in enumerate(blk["excited"])})
        where.update({("ground", s): (len(coherent) + i, 0) for i, s in enumerate(outside)})
        blocks = nbs + [1] * len(outside)
        kernels, kix = _kernels(N, eta, nodes, self.motion, self.emission_tilt)
        IN, a_n = np.eye(N), np.diag(self.motion.energies(N))
        fp, fc = tones[probe].f_MHz, tones[control].f_MHz
        Ee = lambda e: self.S.Ee[self.S.ge[e]]
        Eg = lambda g: self.S.Eg[self.S.g[g]]
        Hc, Kc = [], []
        for blk, nb in zip(coherent, nbs):                                 # each block in the frame of the probe on g_a, the control on g_b
            (ga, gb), es = blk["ground"], list(blk["excited"])
            frame = np.zeros(nb)
            frame[0] = TWO_PI * (Eg(ga) + fp - Ee(es[0]))
            frame[1] = TWO_PI * (Eg(gb) + fc - Ee(es[0]))
            for i, e in enumerate(es):
                frame[2 + i] = TWO_PI * (Ee(e) - Ee(es[0]))
            Hc.append(np.kron(np.diag(frame), IN).astype(complex) + np.kron(np.eye(nb), a_n))
            Kc.append(np.zeros((nb * N, nb * N), complex))
        Hs = [a_n.astype(complex) for _ in outside]
        Ks = [np.zeros((N, N), complex) for _ in outside]
        jumps = []
        rate_out = {s: 0.0 for s in structure.STATES}
        shifts = {s: 0.0 for s in structure.STATES}
        decay = {e: [(g, q, self.S.a(q, g, e) ** 2) for g in structure.STATES for q in (-1, 0, 1) if self.S.a(q, g, e) > 1e-12]
                 for e in self.S.excited}
        kind = lambda q: "pi" if q == 0 else "sigma"

        def jump(src, dst, amp, kernel):
            (bt, it), (bs, is_) = where[("ground", dst)], src
            A = np.zeros((blocks[bt], blocks[bs]), complex)
            A[it, is_] = amp
            jumps.append((bt, bs, A, kernel))
        for j, g, e, Om, D in self.couplings(tones):
            k = next((k for k, blk in enumerate(coherent) if e in blk["excited"] and
                      ((j == probe and g == blk["ground"][0]) or (j == control and g == blk["ground"][1]))), None)
            if k is not None:
                i = 2 + list(coherent[k]["excited"]).index(e)
                C = np.zeros((nbs[k], nbs[k]))
                C[i, 0 if g == coherent[k]["ground"][0] else 1] = 1.0
                term = np.kron(C, 0.5 * Om * self.absorbed(N, tones[j], eta))
                Hc[k] = Hc[k] + term + term.conj().T
                continue
            Om = Om * abs(1 + tones[j].reflected)                          # the light at the center of the site
            den = G ** 2 + 2 * Om ** 2 + 4 * D ** 2
            R, shift = G * Om ** 2 / den, Om ** 2 * D / den
            rate_out[g] += R
            shifts[g] += shift
            for g2, q, b in decay[e]:
                jump(where[("ground", g)], g2, np.sqrt(R * b), kix[(tones[j].direction, kind(q))])
        for g, R, shift, to, direction in self.other_line(tones):
            rate_out[g] += R
            shifts[g] += shift
            for g2, q, rate in to:
                jump(where[("ground", g)], g2, np.sqrt(rate), kix[(direction, kind(q))])
        # the eliminated couplings shift and empty the ground sublevels of the coherent blocks
        for g in inside:
            k, r = where[("ground", g)]
            Hc[k] = Hc[k] + np.kron(np.diag(np.eye(nbs[k])[r]), shifts[g] * IN)
            Kc[k] = Kc[k] + np.kron(np.diag(np.eye(nbs[k])[r]), rate_out[g] * IN)
        for i, s in enumerate(outside):
            Ks[i] = Ks[i] + rate_out[s] * IN
        # the excited sublevels of the blocks decay at Gamma into every ground sublevel
        for k, blk in enumerate(coherent):
            for i, e in enumerate(blk["excited"]):
                Kc[k] = Kc[k] + np.kron(np.diag(np.eye(nbs[k])[2 + i]), G * IN)
                for g2, q, b in decay[e]:
                    jump((k, 2 + i), g2, np.sqrt(G * b), kix[(0, kind(q))])
        self.where, self.blocks, self.outside = where, blocks, outside
        self.rates_out, self.shifts = rate_out, shifts
        return LB.BlockLindblad(blocks, Hc + Hs, Kc + Ks, jumps, kernels, N)

    def start(self, L, T_uK, state=(1, -1)):
        """the thermal axial distribution over the kept levels at the temperature T, in the given ground sublevel (F, m), or distributed
        over the ground sublevels with the weights of a dict {(F, m): weight}, normalized to one (start_weights): a mixture, without
        coherence between the sublevels, each with the same axial distribution"""
        p = np.diag(MO.thermal(self.motion, L.N, T_uK))
        out = [np.zeros((n * L.N, n * L.N), complex) for n in L.n]
        for g, w in start_weights(state).items():
            b, i = self.where[("ground", g)]
            out[b][i * L.N:(i + 1) * L.N, i * L.N:(i + 1) * L.N] += w * p
        return L.from_blocks(out)


class CoherentModel(Model):
    """the D1 manifold with the probe and the control coherent on every transition they drive to the excited hyperfine levels of which
    the coherent blocks hold sublevels: the probe from every F = 1 sublevel and the control from every F = 2 sublevel, through every
    component of their polarizations along the field. It describes a field tilted from the fiber axis, at which the pi and opposite-sigma
    components of the beams link Zeeman sublevels of one hyperfine level, and the two Lambda systems, near two-photon resonance, so that the
    density matrix is no longer block diagonal (core.d1.FieldProblem uses it whenever the transverse field is not zero).

    The sixteen sublevels and the axial motion form one density matrix (core.lindblad.Lindblad), in one frame in which every retained
    coupling is time independent: the F = 1 sublevels rotate with the probe, the F = 2 sublevels with the control, and the excited sublevels
    together. Every coupling is either retained, in the Hamiltonian, or eliminated (classify). An eliminated tone of frequency f drives each
    ground sublevel g of one hyperfine level into an excited sublevel e with the amplitude c_g = (Omega_g / 2) / (D_g + i Gamma_g / 2),
    D_g its detuning and Gamma_g = (Gamma^2 + 2 Omega_g^2)^(1/2) the width saturated by the coupling; since absorption and emission are of
    one tone, the sublevels g and g' that it drives into one e are coupled in the frame, through

        light shift   S_gg' = [Omega_g^* c_g' + c_g^* Omega_g'] / 4,        decay   K_gg' = Gamma c_g^* c_g',

    and e then decays into each ground sublevel g'' with the polarization q, through the jump sqrt(Gamma) A_q[e, g''] sum_g c_g |g''><g|
    with the recoil of the absorbed and the emitted photon, so that the decay matrix is the sum of J^dagger J over the jumps. On the
    diagonal these are the light shift and the rate of Model, which they extend to the Raman couplings that a tilt opens between the Zeeman
    sublevels of one hyperfine level; between the two hyperfine levels the coupling rotates at the ground hyperfine frequency in the frame,
    and is dropped. Every excited sublevel decays through one jump per final sublevel and polarization, as in Model. The blocks of Model are
    part of this description, and the settings refer to them in the same way (clock_shifts). With the field along the axis no two sublevels
    of one hyperfine level share an excited sublevel through one tone, the matrices are diagonal, and the model differs from Model only in
    the couplings of single ground sublevels outside the blocks, which it retains in the Hamiltonian"""
    TREATMENT = ("probe and control retained on every transition to the excited levels that the blocks hold; every other coupling "
                 "eliminated into the light-shift and decay matrices of its tone within each ground hyperfine level")
    PARTS = ("full", "hermitian", "diagonal")
    coherent_jumps = None             # None: coherent jumps on the D2 line (build); False or True sets them, for the tests
    every_path = False                # True: the paths of one photon through all the excited hyperfine levels of the line interfere (build). The problems set it on the D2 line
    excited_potential = False         # True: the excited sublevels move along the site in their own light shift (excited_lift), and not in the potential of the ground state

    def held_levels(self):
        return {e[0] for e in self.S.excited} if self.every_path else super().held_levels()

    def excited_lift(self):
        """the operator W (MHz) between the excited eigenstates that takes them from the potential of the ground state into their own. The light shift H_St of the excited level
        follows the intensity, so that it is H_St [1 - S(z)] in the site, with S the depth operator of core.motion. The ground state has U S(z) above its shift at the antinode, which
        every sublevel gets with the axial energies. The excited sublevels then need -(H_St + U) S(z) more, W = -(H_St + U)"""
        S = self.S
        states = structure.eigenstates("5P1/2", S.B_G, S.U_MHz)[1] if S.line == "D1" else structure.eigenstates_d2(S.B_G, S.U_MHz, S.tensor, S.tilt)[1]
        stark = structure.stark_operator("5P1/2", S.U_MHz) if S.line == "D1" else structure.hamiltonian_d2(0.0, S.U_MHz, S.tensor, S.tilt) - structure.hamiltonian_d2(0.0, 0.0, S.tensor, S.tilt)
        return -(states.T @ stark @ states + S.U_MHz * np.eye(len(states)))

    def coherent_coupling(self, j, g, e, probe, control):
        """whether the coupling of tone j from g to e is retained in the Hamiltonian"""
        return ((j == probe and g[0] == 1) or (j == control and g[0] == 2)) and e[0] in self.held_levels()

    def retained(self, tones, j, g, e, probe, control):
        """coherent_coupling, with the further tones that name a ground level (Tone.leg). Beside such a tone, only the transitions of the polarization that names each tone are static
        in the frame of rotation()"""
        if not any(t.leg for t in tones):
            return self.coherent_coupling(j, g, e, probe, control)
        level = 1 if j == probe else 2 if j == control else tones[j].leg
        return g[0] == level and e[1] - g[1] == tones[j].q and e[0] in self.held_levels()

    def held(self, tones, probe, control):
        """retained for every transition: one array for each tone, over the excited sublevels (rows) and the ground sublevels (columns)"""
        states, excited, levels, legs, out = structure.STATES, self.S.excited, self.held_levels(), any(t.leg for t in tones), []
        F, m, named = np.array([g[0] for g in states]), np.array([g[1] for g in states]), np.array([e[0] in levels for e in excited])[:, None]
        for j, t in enumerate(tones):
            level = 1 if j == probe else 2 if j == control else t.leg if legs else 0
            on = named & (F == level)[None, :]
            out.append(on & (np.array([e[1] for e in excited])[:, None] - m[None, :] == t.q) if legs else on)
        return out

    def rotation(self, tones, probe, control):
        """the slope a (MHz) of the rotation of the sublevels in m that makes the further coherent tones static: each excited sublevel m' turns by a m' and each ground sublevel m by
        a (m + q), with q the polarization of the probe or the control on its level. A tone f' of the polarization q' beside the tone f of the polarization q on one ground level then
        needs a = (f' - f) / (q' - q). A second such tone is static only at the frequency that gives the same slope. Zero without such tones"""
        slopes = [0.0]
        for t in tones:
            if t.leg:
                first = tones[probe if t.leg == 1 else control]
                if t.q == first.q:
                    raise ValueError("%s and %s drive the same transitions, and no frame holds both" % (t.name, first.name))
                slopes.append((t.f_MHz - first.f_MHz) / (t.q - first.q))
        if len(slopes) > 2 and max(slopes[1:]) - min(slopes[1:]) > 1e-6:
            raise ValueError("no frame holds the further coherent tones: slopes %s MHz" % slopes[1:])
        return slopes[-1]

    def classify(self, tones, probe, control):
        """every coupling (tone index, ground sublevel, excited sublevel) of the tones, classified as "retained", in the Hamiltonian, or
        "eliminated", into the light-shift and decay matrices of its tone"""
        held, S = self.held(tones, probe, control), self.S
        return {(j, g, e): "retained" if held[j][S.ge[e], S.g[g]] else "eliminated" for j, g, e, Om, D in self.couplings(tones)}

    def _left_out(self, tones, probe, control, a, b, e):
        """the pairs that raman_detunings leaves out, whose coherence the model represents: two retained couplings, and two eliminated
        couplings of one tone from one ground hyperfine level, which the light-shift and decay matrices of that tone hold; and the pairs
        incoherent by construction. Every other pair, of two tones or of two hyperfine levels, is treated incoherently and listed"""
        ca, cb = self.retained(tones, *a, e, probe, control), self.retained(tones, *b, e, probe, control)
        if (ca and cb) or (a[0] == b[0] and a[1][0] == b[1][0] and not ca and not cb):
            return True
        return self.by_construction(tones, probe, control, a, b, e)

    def build(self, tones, probe, control, N=None, eta=None, nodes=None, secular=True, parts="full"):
        """the generator for the tones (core.lindblad.Lindblad, the ground sublevels in the order of core.structure.STATES, then the
        excited sublevels of the line in the order of Structure.excited, times the N axial levels: sixteen sublevels on the D1 line and
        twenty-four on the D2 line); the refusal of Model.build applies to the pairs of raman_detunings. parts selects the eliminated
        couplings: "full", the model; "hermitian" (the off-diagonal light shifts, the decay and the jumps diagonal) and "diagonal" (the
        light shift and the rate of each sublevel alone, as in Model) only for a validation that quantifies the off-diagonal elements.

        On the D2 line the tensor light shift mixes the sublevels of 5P3/2 whose m differ by two, so that one excited eigenstate decays with
        one polarization into several ground sublevels of one hyperfine level, and two eigenstates of one hyperfine level, a few megahertz
        apart, decay with one polarization into the same ground sublevel. Spontaneous emission then carries coherence. Each jump is
        therefore the sum, over the excited eigenstates named in one hyperfine level F' and the ground sublevels of one hyperfine level F,
        of the conjugate dipole elements of one polarization (coherent_jumps). The photons that a tone scatters through the eigenstates of one
        F' are summed in the same way, so that the scattering does not depend on how the tensor shift splits that level. The cross terms
        between two excited hyperfine levels, at least 72 MHz apart, are dropped, as on the D1 line, unless every_path is set. With the field along the axis and no tensor
        shift, each excited sublevel decays with one polarization into one ground sublevel of each F, and the jumps reduce to those of the D1 line.

        With every_path each jump is the sum over all the excited sublevels of the line, and the probe and the control are retained on every transition. A photon of one tone that
        takes the atom from one ground sublevel to another through two excited hyperfine levels then has the sum of the two amplitudes. The coherence between these levels does
        not average out, since one tone drives both, and it is static in the frame of the Hamiltonian"""
        assert parts in self.PARTS
        S = self.S
        eta = T.ETA * S.eta_ratio if eta is None else eta
        G = S.gamma
        coherent_jumps = (S.line != "D1" or self.every_path if self.coherent_jumps is None else bool(self.coherent_jumps)) and parts == "full"
        together = lambda e: 0 if self.every_path else e[0]                # the excited sublevels whose paths interfere: all, or those of one F'
        N, nodes = N or self.motion.bound, nodes or EMISSION_NODES
        _refuse_near(self.near(tones, probe, control), secular)
        states, ix = structure.STATES, S.g
        excited, ie = list(S.excited), S.ge
        ng = len(states)
        n = ng + len(excited)
        kernels, kix = _kernels(N, eta, nodes, self.motion, self.emission_tilt)
        IN, a_n = np.eye(N), np.diag(self.motion.energies(N))
        f = {1: tones[probe].f_MHz, 2: tones[control].f_MHz}
        ref = S.Ee[ie[self.block["excited"][0]]]
        frame = [TWO_PI * (S.Eg[ix[g]] + f[g[0]] - ref) for g in states] + [TWO_PI * (S.Ee[ie[e]] - ref) for e in excited]
        slope = TWO_PI * self.rotation(tones, probe, control)
        if slope:
            frame = [w - slope * (g[1] + tones[probe if g[0] == 1 else control].q) for w, g in zip(frame, states)] + [w - slope * e[1] for w, e in zip(frame[ng:], excited)]
        H = np.kron(np.diag(frame), IN).astype(complex) + np.kron(np.eye(n), a_n)
        if self.excited_potential:
            lift = np.zeros((n, n))
            lift[ng:, ng:] = TWO_PI * self.excited_lift()
            H = H + np.kron(lift, self.motion.depth_operator(N))
        unit = lambda r, c: np.outer(np.eye(n)[r], np.eye(n)[c])
        decay = {e: [(g, q, abs(S.A[q][ie[e], ix[g]]) ** 2) for g in states for q in (-1, 0, 1)
                     if abs(S.A[q][ie[e], ix[g]]) > 1e-12] for e in excited}
        emitted = {q: np.where(np.abs(S.A[q]) > 1e-12, np.conj(S.A[q]), 0.0).T for q in (-1, 0, 1)}          # from the excited sublevels (columns) into the ground ones (rows) with the polarization q
        ground = {F: [ix[g] for g in states if g[0] == F] for F in (1, 2)}
        kind = lambda q: "pi" if q == 0 else "sigma"
        jumps = {}                                                         # kernel -> the internal operators of its jumps
        eliminated = {}                                                    # (tone, excited sublevel, ground hyperfine level) -> couplings
        shift, K = np.zeros((n, n), complex), np.zeros((n, n), complex)
        held, joined = self.held(tones, probe, control), np.array([together(e) for e in excited])
        for j, (Om, D, there) in enumerate(self.arrays(tones)):
            if (there & held[j]).any():
                R = self.absorbed(N, tones[j], eta)
                for i, k in zip(*np.nonzero(there & held[j])):             # added to its two blocks of N levels alone
                    term, r, c = 0.5 * Om[i, k] * R, (ng + i) * N, k * N
                    H[r:r + N, c:c + N] += term
                    H[c:c + N, r:r + N] += term.conj().T
            away = there & ~held[j]
            if not away.any():
                continue
            Om = Om * abs(1 + tones[j].reflected)
            if not coherent_jumps:
                for i, k in zip(*np.nonzero(away)):
                    eliminated.setdefault((j, excited[i], states[k][0]), []).append((states[k], Om[i, k], D[i, k]))
                continue
            half = np.where(away, 0.5 * Om, 0.0).astype(complex)           # coherent_jumps: the sums over the excited sublevels as products of matrices
            amp = np.where(away, half / np.where(away, D + 0.5j * np.sqrt(G ** 2 + 8 * np.abs(half) ** 2), 1.0), 0.0)
            for F, cols in ground.items():
                h, a = half[:, cols], amp[:, cols]
                shift[np.ix_(cols, cols)] += 0.5 * (h.conj().T @ a + a.conj().T @ h)
                K[np.ix_(cols, cols)] += G * a.conj().T @ a
                for Fe in sorted(set(joined[away[:, cols].any(axis=1)])):  # one jump per polarization and final hyperfine level, for each F' alone
                    rows = np.flatnonzero(joined == Fe)
                    for q in (-1, 0, 1):
                        every = np.sqrt(G) * emitted[q][:, rows] @ a[rows]
                        for F2 in (1, 2):
                            if np.abs(every[ground[F2]]).max() > 0:
                                J = np.zeros((n, n), complex)
                                J[np.ix_(ground[F2], cols)] = every[ground[F2]]
                                jumps.setdefault(kix[(tones[j].direction, kind(q))], []).append(J)
        for (j, e, F), lst in eliminated.items():
            idx = [ix[g] for g, Om, D in lst]
            half = np.array([0.5 * Om for g, Om, D in lst], complex)
            amp = np.array([0.5 * Om / (D + 0.5j * np.sqrt(G ** 2 + 2 * abs(Om) ** 2)) for g, Om, D in lst])
            S_jeF = 0.5 * (np.outer(half.conj(), amp) + np.outer(amp.conj(), half))
            K_jeF = G * np.outer(amp.conj(), amp)
            if parts == "diagonal":
                S_jeF = np.diag(np.diag(S_jeF))
            if parts != "full":
                K_jeF = np.diag(np.diag(K_jeF))
            shift[np.ix_(idx, idx)] += S_jeF
            K[np.ix_(idx, idx)] += K_jeF
            for g2, q, b in decay[e]:
                kernel = jumps.setdefault(kix[(tones[j].direction, kind(q))], [])
                if parts == "full":
                    J = np.zeros((n, n), complex)
                    J[ix[g2], idx] = np.sqrt(G * b) * amp
                    kernel.append(J)
                else:
                    kernel.extend(np.sqrt(G * b) * abs(a) * unit(ix[g2], i) for i, a in zip(idx, amp))
        for g, R, moved, to, direction in self.other_line(tones):          # the tones on the other line of the doublet, as in Model.build
            shift[ix[g], ix[g]] += moved
            K[ix[g], ix[g]] += R
            for g2, q, rate in to:
                jumps.setdefault(kix[(direction, kind(q))], []).append(np.sqrt(rate) * unit(ix[g2], ix[g]))
        for e in excited:                                                  # the excited sublevels decay at Gamma into every ground sublevel
            K[ng + ie[e], ng + ie[e]] = G
            if coherent_jumps:
                continue
            for g2, q, b in decay[e]:
                jumps.setdefault(kix[(0, kind(q))], []).append(np.sqrt(G * b) * unit(ix[g2], ng + ie[e]))
        if coherent_jumps:                                                 # the excited eigenstates named in one F', together
            for Fe in sorted({together(e) for e in excited}):
                for q in (-1, 0, 1):
                    for F2 in (1, 2):
                        J, named = np.zeros((n, n), complex), [ie[e] for e in excited if together(e) == Fe]
                        J[np.ix_(ground[F2], [ng + k for k in named])] = np.sqrt(G) * emitted[q][np.ix_(ground[F2], named)]
                        if np.abs(J).max() > 0:
                            jumps.setdefault(kix[(0, kind(q))], []).append(J)
        H = H + np.kron(shift, IN)
        L = LB.Lindblad(H, np.kron(K, IN), [(As, list(zip(*kernels[q]))) for q, As in jumps.items()], (n, N))
        # the populations of the sublevels grouped as the blocks of Model (core.manifold.internal_populations), the excited sublevels
        # outside the blocks last
        inside = [g for blk in self.coherent for g in blk["ground"]]
        held = [e for blk in self.coherent for e in blk["excited"]]
        L.sublevel_groups = ([[ix[blk["ground"][0]], ix[blk["ground"][1]]] + [ng + ie[e] for e in blk["excited"]] for blk in self.coherent]
                             + [[ix[s]] for s in states if s not in inside] + [[ng + ie[e] for e in excited if e not in held]])
        self.where = {("ground", g): (0, ix[g]) for g in states}
        self.where.update({("excited", e): (0, ng + ie[e]) for e in excited})
        self.blocks, self.outside = [n], []
        self.rates_out = {g: float(np.real(K[ix[g], ix[g]])) for g in states}
        self.shifts = {g: float(np.real(shift[ix[g], ix[g]])) for g in states}
        self.shift_matrix, self.decay_matrix = shift[:ng, :ng], K[:ng, :ng]
        return L

    def start(self, L, T_uK, state=(1, -1)):
        """the thermal axial distribution over the kept levels at the temperature T, in the given ground sublevel, or distributed over the
        ground sublevels as Model.start describes"""
        p = np.diag(MO.thermal(self.motion, L.N, T_uK))
        rho = np.zeros((L.d, L.d), complex)
        for g, w in start_weights(state).items():
            i = self.S.g[g]
            rho[i * L.N:(i + 1) * L.N, i * L.N:(i + 1) * L.N] += w * p
        return rho


# the settings of the four tones ------------------------------------------------------------------------------------------------------------
G1, G2, E0 = (1, -1), (2, 1), (2, 0)
REP1_REFERENCE = ((1, 1), (1, 0))       # the F = 1 repumper is referenced to |1,+1> -> |1',0>, which it drives with sigma-
REP2_REFERENCE = ((2, -1), (1, 0))      # the F = 2 repumper is referenced to |2,-1> -> |1',0>, which it drives with sigma+


def clock_shifts(model, tones, probe, control):
    """the light shifts of |g1> and |g2> by the eliminated couplings (rad/us)"""
    sh = {G1: 0.0, G2: 0.0}
    for j, g, e, Om, D in model.couplings(tones):
        if g in sh and not (e in model.block["excited"] and ((j == probe and g == G1) or (j == control and g == G2))):
            sh[g] += abs(Om) ** 2 * D / (model.S.gamma ** 2 + 2 * abs(Om) ** 2 + 4 * D ** 2)
    return sh[G1], sh[G2]


@dataclass(frozen=True)
class Independent:
    """the settings of chapter 3, four tones set independently: the control detuning Delta (MHz) from |2,+1> -> |2',0>, the placement p and
    the probe ratio r of chapter 1, the two-photon detuning delta_eff (kHz) between the light-shifted clock states, and for each repumper
    its detuning (MHz) from its reference transition and its Rabi frequency (MHz) on it"""
    Delta_MHz: float
    placement: float
    ratio: float
    delta_eff_kHz: float
    rep1_MHz: float
    rep1_rabi_MHz: float
    rep2_MHz: float
    rep2_rabi_MHz: float

    @property
    def Omega(self):
        return np.sqrt(4 * T.OMEGA_Z * (TWO_PI * self.Delta_MHz + T.OMEGA_Z) * self.placement)

    @property
    def Omega_c(self):
        return self.Omega / np.sqrt(1 + self.ratio ** 2)

    @property
    def Omega_p(self):
        return self.ratio * self.Omega_c

    def tones(self, model, delta_kHz=None):
        """(tones, probe index, control index), with the probe placed so that the light-shifted clock states are detuned by delta_eff"""
        S = model.S
        a = S.a
        if delta_kHz is None:
            delta_kHz = self.delta_eff_kHz
            for _ in range(3):                                   # the shifts depend weakly on the probe detuning itself
                s1, s2 = clock_shifts(model, self.tones(model, delta_kHz)[0], 1, 0)
                delta_kHz = self.delta_eff_kHz - (s1 - s2) / TWO_PI * 1e3
        (r1g, r1e), (r2g, r2e) = REP1_REFERENCE, REP2_REFERENCE
        tones = [Tone("control", S.frequency(G2, E0, self.Delta_MHz), -1, 1, self.Omega_c / TWO_PI / a(-1, G2, E0)),
                 Tone("probe", S.frequency(G1, E0, self.Delta_MHz + 1e-3 * delta_kHz), 1, -1, self.Omega_p / TWO_PI / a(1, G1, E0)),
                 Tone("F = 1 repumper", S.frequency(r1g, r1e, self.rep1_MHz), -1, 1, self.rep1_rabi_MHz / a(-1, r1g, r1e)),
                 Tone("F = 2 repumper", S.frequency(r2g, r2e, self.rep2_MHz), 1, -1, self.rep2_rabi_MHz / a(1, r2g, r2e))]
        return tones, 1, 0


class IndependentProblem:
    """chapter 3: the D1 manifold with the four tones set independently, searched in the coordinates
    log10 Delta, log10 r, epsilon (kHz), delta_eff (kHz), the F = 1 repumper detuning (MHz) and log10 Rabi frequency, and the same for the
    F = 2 repumper. epsilon is the offset of the narrow resonance from the red sideband, delta_+ = omega_z + delta_eff + epsilon, so that
    the valley of <n> runs along a coordinate (chapter 1)"""
    names = ["log10 Delta/2pi (MHz)", "log10 r", "epsilon/2pi (kHz)", "delta_eff/2pi (kHz)", "F = 1 repumper detuning/2pi (MHz)",
             "log10 F = 1 repumper Omega/2pi (MHz)", "F = 2 repumper detuning/2pi (MHz)", "log10 F = 2 repumper Omega/2pi (MHz)"]
    steps = [0.04, 0.06, 2.0, 4.0, 20.0, 0.3, 20.0, 0.3]
    tolerances = [0.002, 0.003, 0.1, 0.2, 1.0, 0.02, 1.0, 0.02]
    lower = [np.log10(30.0), -3.0, -50.0, -300.0, -400.0, -2.0, -400.0, -2.0]
    upper = [np.log10(3000.0), -0.5, 50.0, 300.0, 400.0, 1.5, 400.0, 1.5]

    def __init__(self, model):
        self.model = model
        self.motion = model.motion
        self.N = model.motion.bound

    def initial(self, L, start):
        """the thermal distribution at the axial temperature of the start of config.py, in |1,-1>, or in the internal state start_state when
        the problem carries one (a sublevel (F, m) or a mixture {(F, m): weight}, Model.start), as core.manifold.run_start_states sets"""
        return self.model.start(L, par.STARTS[start][1], state=getattr(self, "start_state", (1, -1)))

    def clip(self, x):
        return np.clip(x, self.lower, self.upper)

    def settings(self, x):
        D, dk = 10 ** x[0], x[3]
        return Independent(D, T.placement_for(D, dk, x[2]), 10 ** x[1], dk, x[4], 10 ** x[5], x[6], 10 ** x[7])

    def coordinates(self, s):
        return np.array([np.log10(s.Delta_MHz), np.log10(s.ratio), T.epsilon_for(s.Delta_MHz, s.delta_eff_kHz, s.placement),
                         s.delta_eff_kHz, s.rep1_MHz, np.log10(s.rep1_rabi_MHz), s.rep2_MHz, np.log10(s.rep2_rabi_MHz)])

    def with_power(self, x, percent):
        """the coordinates with both powers of the Lambda system changed by the given percentage"""
        s = self.settings(x)
        y = np.array(x, float)
        y[2] = T.epsilon_for(s.Delta_MHz, s.delta_eff_kHz, s.placement * (1 + percent / 100))
        return y

    def with_delta(self, x, change_kHz):
        y = np.array(x, float)
        y[3] += change_kHz
        return y

    def build(self, s, N=None, nodes=None):
        tones, probe, control = s.tones(self.model)
        return self.model.build(tones, probe, control, N, nodes=nodes)

    def describe_model(self):
        return dict(B_G=self.model.S.B_G, U_MHz=self.model.S.U_MHz, motion=self.motion.name, N=self.N,
                    block=dict(ground=list(self.model.block["ground"]), excited=list(self.model.block["excited"])))

    def describe(self, s):
        """the settings, the Rabi frequencies and powers of the four tones, the light shifts of the clock states, the narrow resonance"""
        from . import trap
        tones, probe, control = s.tones(self.model)
        s1, s2 = clock_shifts(self.model, tones, probe, control)
        S = self.model.S
        a = S.a
        d = dict(Delta_MHz=s.Delta_MHz, placement=s.placement, ratio=s.ratio, delta_eff_kHz=s.delta_eff_kHz,
                 delta_kHz=s.delta_eff_kHz - (s1 - s2) / TWO_PI * 1e3, rep1_MHz=s.rep1_MHz, rep1_rabi_MHz=s.rep1_rabi_MHz,
                 rep2_MHz=s.rep2_MHz, rep2_rabi_MHz=s.rep2_rabi_MHz, Omega_c_MHz=s.Omega_c / TWO_PI, Omega_p_MHz=s.Omega_p / TWO_PI,
                 shift_g1_kHz=s1 / TWO_PI * 1e3, shift_g2_kHz=s2 / TWO_PI * 1e3,
                 epsilon_kHz=T.epsilon_for(s.Delta_MHz, s.delta_eff_kHz, s.placement))
        d["P_control_uW"] = trap.power_W(d["Omega_c_MHz"], a(-1, G2, E0)) * 1e6 / S.dipole_ratio ** 2
        d["P_probe_uW"] = trap.power_W(d["Omega_p_MHz"], a(1, G1, E0)) * 1e6 / S.dipole_ratio ** 2
        d["P_rep1_uW"] = trap.power_W(s.rep1_rabi_MHz, a(-1, *REP1_REFERENCE)) * 1e6 / S.dipole_ratio ** 2
        d["P_rep2_uW"] = trap.power_W(s.rep2_rabi_MHz, a(1, *REP2_REFERENCE)) * 1e6 / S.dipole_ratio ** 2
        dp = 0.5 * (np.sqrt((TWO_PI * s.Delta_MHz) ** 2 + s.Omega ** 2) - TWO_PI * s.Delta_MHz)
        d["narrow_shift_kHz"] = dp / TWO_PI * 1e3
        d["narrow_width_kHz"] = S.gamma * 0.5 * (1 - TWO_PI * s.Delta_MHz / np.sqrt((TWO_PI * s.Delta_MHz) ** 2 + s.Omega ** 2)) / TWO_PI * 1e3
        d["tones"] = [dict(name=t.name, f_MHz=t.f_MHz, q=t.q, direction=t.direction, rabi0_MHz=t.rabi0_MHz) for t in tones]
        return d


# the four tones of one laser, an electro-optic and an acousto-optic modulator (chapter 4) ---------------------------------------------------
@dataclass(frozen=True)
class Comb:
    """the settings of chapter 4: Delta, the placement, the probe ratio and delta_eff as in chapter 3, the frequency shift f_A (MHz) of the
    backward beam by the acousto-optic modulator, and the back-reflection R. The forward beam carries the carrier of the electro-optic
    modulator (the control) and its +1 sideband (the F = 1 repumper), both sigma-; the backward beam carries the same two tones shifted by
    f_A, sigma+, with the power fraction R: the carrier is the F = 2 repumper and the +1 sideband the probe"""
    Delta_MHz: float
    placement: float
    ratio: float
    delta_eff_kHz: float
    aom_MHz: float
    R: float

    Omega = Independent.Omega
    Omega_c = Independent.Omega_c
    Omega_p = Independent.Omega_p

    def tones(self, model, delta_kHz=None):
        S = model.S
        a = S.a
        if delta_kHz is None:
            delta_kHz = self.delta_eff_kHz
            for _ in range(3):
                s1, s2 = clock_shifts(model, self.tones(model, delta_kHz)[0], 1, 0)
                delta_kHz = self.delta_eff_kHz - (s1 - s2) / TWO_PI * 1e3
        f_c = S.frequency(G2, E0, self.Delta_MHz)
        f_p = S.frequency(G1, E0, self.Delta_MHz + 1e-3 * delta_kHz)
        rc, rp = self.Omega_c / TWO_PI / a(-1, G2, E0), self.Omega_p / TWO_PI / a(1, G1, E0)
        f_eom = f_p - f_c - self.aom_MHz
        tones = [Tone("control", f_c, -1, 1, rc), Tone("probe", f_p, 1, -1, rp),
                 Tone("F = 1 repumper", f_c + f_eom, -1, 1, rp / np.sqrt(self.R)),
                 Tone("F = 2 repumper", f_c + self.aom_MHz, 1, -1, rc * np.sqrt(self.R))]
        return tones, 1, 0

    def modulator(self, model):
        """the modulation frequency f_EOM (MHz) and index beta, and the power of each sideband n = -2 ... 2 relative to the input power"""
        from scipy.optimize import brentq
        from scipy.special import jv
        tones, _, _ = self.tones(model)
        ratio = tones[1].rabi0_MHz / (np.sqrt(self.R) * tones[0].rabi0_MHz)              # J1(beta) / J0(beta)
        beta = brentq(lambda b: jv(1, b) / jv(0, b) - ratio, 1e-12, 2.404)
        return dict(f_eom_MHz=tones[2].f_MHz - tones[0].f_MHz, beta=beta, sidebands={n: float(jv(n, beta) ** 2) for n in range(-2, 3)})


class CombProblem(IndependentProblem):
    """chapter 4 and the chapters that follow it: the D1 manifold driven by the four tones of one laser, searched in the coordinates
    log10 Delta, log10 r, epsilon (kHz), delta_eff (kHz), f_A (MHz) and log10 R, with 0 < R <= R_MAX and f_EOM within the range of the
    modulator"""
    names = ["log10 Delta/2pi (MHz)", "log10 r", "epsilon/2pi (kHz)", "delta_eff/2pi (kHz)", "f_A (MHz)", "log10 R"]
    steps = [0.04, 0.06, 2.0, 4.0, 50.0, 0.3]
    tolerances = [0.002, 0.003, 0.1, 0.2, 1.0, 0.01]

    def __init__(self, model):
        super().__init__(model)
        hfs = model.S.transition_MHz(G1, E0) - model.S.transition_MHz(G2, E0)
        self.lower = [np.log10(10.0), -3.0, -50.0, -300.0, hfs - 1e3 * par.EOM_MAX_GHZ, -4.0]
        self.upper = [np.log10(3000.0), -0.5, 50.0, 300.0, hfs - 10.0, np.log10(par.R_MAX)]

    def settings(self, x):
        D, dk = 10 ** x[0], x[3]
        return Comb(D, T.placement_for(D, dk, x[2]), 10 ** x[1], dk, x[4], 10 ** x[5])

    def coordinates(self, s):
        return np.array([np.log10(s.Delta_MHz), np.log10(s.ratio), T.epsilon_for(s.Delta_MHz, s.delta_eff_kHz, s.placement),
                         s.delta_eff_kHz, s.aom_MHz, np.log10(s.R)])

    def describe(self, s):
        """the settings, the tones, the light shifts of the clock states, the narrow resonance, and the settings of the apparatus"""
        from . import trap
        tones, probe, control = s.tones(self.model)
        s1, s2 = clock_shifts(self.model, tones, probe, control)
        S = self.model.S
        mod = s.modulator(self.model)
        J0sq = mod["sidebands"][0]
        d = dict(Delta_MHz=s.Delta_MHz, placement=s.placement, ratio=s.ratio, delta_eff_kHz=s.delta_eff_kHz,
                 delta_kHz=s.delta_eff_kHz - (s1 - s2) / TWO_PI * 1e3, aom_MHz=s.aom_MHz, R=s.R, Omega_c_MHz=s.Omega_c / TWO_PI,
                 Omega_p_MHz=s.Omega_p / TWO_PI, shift_g1_kHz=s1 / TWO_PI * 1e3, shift_g2_kHz=s2 / TWO_PI * 1e3,
                 epsilon_kHz=T.epsilon_for(s.Delta_MHz, s.delta_eff_kHz, s.placement), eom_MHz=mod["f_eom_MHz"], beta=mod["beta"],
                 sidebands=mod["sidebands"])
        # the forward power at the atoms, whose carrier gives the control its Rabi frequency
        d["P_forward_uW"] = trap.power_W(tones[0].rabi0_MHz * S.a(-1, G2, E0), S.a(-1, G2, E0)) * 1e6 / J0sq / S.dipole_ratio ** 2
        for t, key in zip(tones, ("control", "probe", "rep1", "rep2")):
            d["rabi0_%s_MHz" % key] = t.rabi0_MHz
        d["rep1_detuning_MHz"] = tones[2].f_MHz - S.transition_MHz(*REP1_REFERENCE)
        d["rep2_detuning_MHz"] = tones[3].f_MHz - S.transition_MHz(*REP2_REFERENCE)
        dp = 0.5 * (np.sqrt((TWO_PI * s.Delta_MHz) ** 2 + s.Omega ** 2) - TWO_PI * s.Delta_MHz)
        d["narrow_shift_kHz"] = dp / TWO_PI * 1e3
        d["narrow_width_kHz"] = S.gamma * 0.5 * (1 - TWO_PI * s.Delta_MHz / np.sqrt((TWO_PI * s.Delta_MHz) ** 2 + s.Omega ** 2)) / TWO_PI * 1e3
        d["tones"] = [dict(name=t.name, f_MHz=t.f_MHz, q=t.q, direction=t.direction, rabi0_MHz=t.rabi0_MHz) for t in tones]
        return d


@dataclass(frozen=True)
class FieldComb(Comb):
    """the settings of chapter 6: those of chapter 4 and the magnetic field B_G (G) along the fiber axis"""
    B_G: float = 0.0


@dataclass(frozen=True)
class FixedTones(FieldComb):
    """settings whose four tones keep the laboratory frequencies, powers and polarizations they have at another field, while the field is B_G:
    a change of the field then moves the transitions and leaves the lasers where they are, as in an experiment with fixed laser settings.
    The settings of a FieldComb re-tune the tones to the shifted transitions at every field instead"""
    fixed: tuple = ()

    def tones(self, model, delta_kHz=None):
        return list(self.fixed), 1, 0



class FieldProblem(CombProblem):
    """chapter 6 and the chapters that follow it: the comb of chapter 4 at a magnetic field that is also a setting, explored for both of its
    signs, in the lattice of depth U, with the coherent blocks given (the clock Lambda system and the second one, |1,0> - |2',+1> - |2,+2>,
    by default). The model, whose sublevels depend on the field, is built for each field; problem.model is the model at the field of the
    settings last computed. The attribute transverse_G (G, zero unless set) adds a field across the axis, at which the model is
    CoherentModel (model_at)"""
    names = CombProblem.names + ["B (G)"]
    steps = CombProblem.steps + [0.5]
    tolerances = CombProblem.tolerances + [0.01]
    B_RANGE_G = 10.0

    def __init__(self, U_MHz, blocks=(CLOCK_BLOCK, SECOND_BLOCK), line="D1", tensor="diagonal"):
        self.U_MHz, self.blocks_spec, self.line, self.tensor = U_MHz, tuple(blocks), line, tensor
        self.every_path = line == "D2" and tensor == "full"          # the paths of a photon through the excited hyperfine levels interfere (CoherentModel)
        self._models = {}
        super().__init__(self.model_at(structure.clock_field(U_MHz)))
        self.lower = self.lower + [-self.B_RANGE_G]
        self.upper = self.upper + [self.B_RANGE_G]

    def model_at(self, B_G, transverse_G=0.0):
        """the model at the field B_G along the fiber axis and transverse_G perpendicular to it: the sublevels are quantized along the total
        field, of magnitude (B_G^2 + transverse_G^2)^1/2 and the sign of B_G, tilted from the axis by atan(transverse_G / |B_G|). With the
        field along the axis it is the block model (Model); with a transverse field, whose tilt links the blocks and the other sublevels
        near two-photon resonance, it is CoherentModel with the same blocks. So it is with the full tensor light shift of the D2 line, which
        links the sublevels whose m differ by two, and with the attribute coherent set, for the comparison of the two models"""
        key = (round(float(B_G), 12), round(float(transverse_G), 12))
        if key not in self._models:
            if len(self._models) > 64:
                self._models.clear()
            size = np.hypot(B_G, transverse_G)
            S = Structure(size if B_G >= 0 else -size, self.U_MHz, np.arctan2(abs(transverse_G), abs(B_G)), getattr(self, "line", "D1"),
                          getattr(self, "tensor", "diagonal"))
            coherent = transverse_G != 0 or getattr(self, "tensor", "diagonal") == "full" or getattr(self, "coherent", False)
            kind = CoherentModel if coherent else Model
            self._models[key] = kind(S, block=self.blocks_spec[0], extra_blocks=self.blocks_spec[1:])
            self._models[key].every_path = getattr(self, "every_path", False)
        return self._models[key]

    def settings(self, x):
        D, dk = 10 ** x[0], x[3]
        self.model = self.model_at(x[6], getattr(self, "transverse_G", 0.0))
        return FieldComb(D, T.placement_for(D, dk, x[2]), 10 ** x[1], dk, x[4], 10 ** x[5], float(x[6]))

    def coordinates(self, s):
        return np.append(super().coordinates(s), s.B_G)

    def held(self, x, B_G):
        """the settings of the coordinates x with the tones they have at their own field, x[6] along the axis, held fixed while the field
        is B_G along the axis and self.transverse_G across it (FixedTones). The transverse field and the model of the problem are restored,
        whatever happens in between"""
        saved, model = getattr(self, "transverse_G", 0.0), self.model
        self.transverse_G = 0.0
        try:
            s = self.settings(np.asarray(x, float))
            tones = tuple(s.tones(self.model)[0])
        finally:
            self.transverse_G, self.model = saved, model
        return FixedTones(s.Delta_MHz, s.placement, s.ratio, s.delta_eff_kHz, s.aom_MHz, s.R, float(B_G), tones)

    def build(self, s, N=None, nodes=None):
        self.model = self.model_at(s.B_G, getattr(self, "transverse_G", 0.0))
        return super().build(s, N, nodes)

    def describe_model(self):
        d = dict(field="optimized", U_MHz=self.U_MHz, motion=self.motion.name, N=self.N,
                 blocks=[dict(ground=list(b["ground"]), excited=list(b["excited"])) for b in self.blocks_spec])
        if getattr(self, "line", "D1") != "D1":
            d.update(line=self.line, tensor=self.tensor, excited_off=list(EXCITED_OFF))
        return d

    def describe(self, s):
        self.model = self.model_at(s.B_G, getattr(self, "transverse_G", 0.0))
        d = super().describe(s)
        d["B_G"] = s.B_G
        return d


def clock_rates(model, tones, probe, control):
    """the rates (1/s) at which each tone empties |g1> and |g2> through the eliminated couplings, by tone name"""
    out = {G1: {}, G2: {}}
    for j, g, e, Om, D in model.couplings(tones):
        if g in out and not (e in model.block["excited"] and ((j == probe and g == G1) or (j == control and g == G2))):
            G = model.S.gamma
            out[g][tones[j].name] = out[g].get(tones[j].name, 0.0) + 1e6 * G * Om ** 2 / (G ** 2 + 2 * Om ** 2 + 4 * D ** 2)
    return out


def all_sidebands(problem, s, start, orders=(-2, -1, 2)):
    """<n> after 10 ms with the sidebands of the electro-optic modulator that the comb omits (n = -2, -1, 2 in both beams) added as tones,
    against the comb alone. The forward sideband n and the backward sideband n + 1 differ in frequency as the control and the probe do, so
    that each such pair is two-photon resonant like the probe-control pair; these pairs are added incoherently, and the largest of their
    Raman couplings, Omega_a Omega_b / 2 (D_a + D_b) through a common excited sublevel, is returned relative to that of the probe and the
    control through |2',0>, as the measure of the coherence this neglects"""
    from scipy.special import jv
    from . import manifold as MF
    tones, probe, control = s.tones(problem.model)
    mod = s.modulator(problem.model)
    f_eom, beta = mod["f_eom_MHz"], mod["beta"]
    c, b = tones[control], tones[3]                      # the forward and the backward carrier
    extra = []
    for n in orders:
        scale = abs(jv(n, beta)) / jv(0, beta)
        extra += [Tone("control", c.f_MHz + n * f_eom, c.q, c.direction, c.rabi0_MHz * scale),
                  Tone("probe", b.f_MHz + n * f_eom, b.q, b.direction, b.rabi0_MHz * scale)]
    every = tones + extra
    model = problem.model
    by_e = {}
    for j, g, e, Om, D in model.couplings(every):
        by_e.setdefault(e, []).append((j, g, Om, D))
    raman = lambda Om, D, Om2, D2: abs(Om * Om2 / (2 * (D + D2)))
    main = [raman(Om, D, Om2, D2) for j, g, Om, D in by_e[E0] for k, g2, Om2, D2 in by_e[E0] if (j, g, k, g2) == (probe, G1, control, G2)][0]
    largest = 0.0
    for e, lst in by_e.items():
        for j, g, Om, D in lst:
            for k, g2, Om2, D2 in lst:
                if j < k and g != g2 and {j, k} != {probe, control}:
                    detuning = model.S.Eg[model.S.g[g]] + every[j].f_MHz - model.S.Eg[model.S.g[g2]] - every[k].f_MHz
                    if abs(detuning) < SECULAR_MIN_MHZ:
                        largest = max(largest, raman(Om, D, Om2, D2))
    L = model.build(every, probe, control, problem.N, secular=False)
    x = L.evolve(problem.initial(L, start), [T.T_COOL_US], gamma=0.1 * T.T_COOL_US)[0]
    return dict(n_10ms_all=MF.occupation(L, x), n_10ms=MF.after(problem, s, start=start)[0], raman_ratio=largest / main)
