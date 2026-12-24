"""The paths of a photon through the excited hyperfine levels (chapter 11): their amplitudes, and what their interference changes for one atom at rest and for a moving cloud.

A tone takes the atom from the ground sublevel g to g' through every excited sublevel e at once, at the rate

    R = Gamma sum_q |sum_e <g'|d_q|e> Omega_eg / (2 Delta_e + i Gamma)|^2.                                                                                              (1)

core.d1.CoherentModel adds these amplitudes with every_path, and the squares of the parts of each excited hyperfine level without it."""
import numpy as np

from . import clouds as CL, d1, ensemble as EN, manifold as MF, product_states as PS

REST_UK, REST_LEVELS = 8.0, 2                                      # of the atom at rest: its axial temperature and its axial levels, which core.product_states keeps with 5P


def amplitudes(S, g, g2, absorbed, emitted):
    """{F': [(product of the two dipole factors, frequency of the transition from g in MHz)]} of the excited sublevels through which a photon takes the atom from g to g2"""
    out = {}
    for e in S.excited:
        w = S.A[absorbed][S.ge[e], S.g[g]] * np.conj(S.A[emitted][S.ge[e], S.g[g2]])
        if abs(w) > 1e-9:
            out.setdefault(e[0], []).append((float(np.real(w)), float(S.transition_MHz(g, e))))
    return out


def leak(line, detuning_MHz, g=(1, -1), g2=(1, 1), absorbed=1, emitted=-1):
    """the weights of the paths from g to g2 in a free atom, and Eq. (1) against the detuning from |2',0> with the paths as rates and as amplitudes, for one common Rabi frequency"""
    S = d1.Structure(0.01, 0.0, 0.0, line, "off" if line == "D2" else "diagonal")          # the field only names the sublevels
    ways, gamma = amplitudes(S, g, g2, absorbed, emitted), S.gamma / d1.TWO_PI
    at = {F: sum(w for w, _ in rows) for F, rows in ways.items()}
    below = {F: S.transition_MHz(g, (2, 0)) - np.mean([f for _, f in rows]) for F, rows in ways.items()}
    part = lambda D: np.array([at[F] / (D + below[F] + 0.5j * gamma) for F in sorted(at)])
    return dict(line=line, weights={str(F): at[F] for F in sorted(at)}, below_MHz={str(F): float(below[F]) for F in sorted(at)}, detuning_MHz=[float(D) for D in detuning_MHz],
                as_rates=[float(np.sum(np.abs(part(D)) ** 2)) for D in detuning_MHz], as_amplitudes=[float(abs(np.sum(part(D))) ** 2) for D in detuning_MHz])


def rates(S, tones):
    """the rates (1/us) at which the tones take each ground sublevel (columns) to each one (rows, both in the order of core.structure.STATES), Eq. (1) summed over the tones, with S the
    core.d1.Structure at the atom. It leaves out the dark state of the probe and the control"""
    G, out = S.gamma, np.zeros((d1.structure.N_STATES, d1.structure.N_STATES))
    for t in tones:
        drive = d1.TWO_PI * t.rabi0_MHz * (S.L[t.q] + (t.opposite or 0.0) * S.L[-t.q])
        a = 0.5 * drive / (d1.TWO_PI * (t.f_MHz - (S.Ee[:, None] - S.Eg[None, :])) + 0.5j * G)
        for q in (-1, 0, 1):
            out += G * np.abs(S.A[q].conj().T @ a) ** 2
    return out


def with_paths(p, every):
    """the problem p with the paths added as amplitudes (every) or as rates, in the model that holds every coherence"""
    p.every_path, p.coherent = bool(every), True
    for models in (getattr(p, "_models", None), getattr(p, "_tilted", None)):
        if models:
            models.clear()
    return p


def at_rest(problem, x, home, t_us=1e4):
    """the populations of the ground sublevels of one atom at rest on the axis after the cooling, with the paths as rates, as amplitudes, and in core.product_states. problem() makes the problem of
    the settings x, and the atom starts in the sublevel home"""
    out, name = {}, lambda g: "%d,%+d" % g
    for label, every in (("rates", False), ("amplitudes", True)):
        p = with_paths(problem(), every)
        s = p.settings(np.asarray(x, float))
        tilt = getattr(s, "tilt", 0.0)
        model = p.tilted(s.B_G, tilt) if hasattr(p, "tilted") else p.model_at(s.B_G)
        tones, probe, control = s.tones(model)
        L = model.build(list(tones), probe, control, REST_LEVELS, nodes=4, secular=False)
        g = MF.ground_populations(model, MF.internal_populations(L, L.evolve_quick(model.start(L, REST_UK, state=home), t_us, order=12, tol=1e-9)))
        out[label] = {name(k): float(v) / sum(map(float, g.values())) for k, v in g.items()}
    axis = np.array([-np.sin(tilt), 0.0, np.cos(tilt)])
    L, site, vg, n = PS.generator(p.line, s.B_G * axis, p.U_MHz, PS.tones(tones), probe, control, REST_LEVELS, True)
    out["second program"] = {name(k): v for k, v in PS.cool(L, site, n, PS.names(vg, axis), home, REST_UK, t_us)["ground"].items()}
    return out


def pair(name, count, campaign, pool):
    """a cloud of core.clouds with the paths added as rates and as amplitudes, on the same atoms with the same random numbers, and the paired difference of <n> from 7 to 10 ms"""
    x, numerics = CL.design(name), dict(CL.numerics(name), batch=count // 8)
    points = [(CL.problem(name, every_path=every), x) for every in (False, True)]
    (a, ra), (b, rb) = EN.evaluate(None, points, count, campaign, pool, state=CL.home(name), numerics=numerics, keep=True)
    d, sem = EN.paired(EN.cloud(count, campaign, numerics["levels"]), rb, ra, a["times_us"], window=True)
    return dict(rates=CL.short(a, name), amplitudes=CL.short(b, name), difference=d, difference_sem=sem)
