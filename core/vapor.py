"""Saturated absorption in a cell with natural rubidium, which gives the reference lines of a laser lock (chapter 33).

A pump beam and a weak probe beam of the same frequency and linear polarization run through the vapor in opposite directions. An atom with the velocity v along them experiences the pump at nu + v/lambda and the probe at nu - v/lambda.
The populations n_g of the ground sublevels and e of the excited ones follow, with the quantization axis along the polarization,

    d e / dt = sum_g W_eg (n_g - e) - (Gamma + gamma_t) e                                                                                                                              (1)
    d n_g / dt = - sum_e W_eg (n_g - e) + sum_e Gamma b_ge e - gamma_t (n_g - n0),      W_eg = Gamma s |<e|d_0|g>|^2 / (2 (1 + 4 D^2 / Gamma^2)),                                    (2)

with the dipole matrix elements in units of that of the closed transition, the branching b_ge of the decay, the intensity s of the pump over the saturation intensity of the closed transition, the detuning D of the pump for this atom
and the rate gamma_t at which fresh atoms replace those that cross the beam. Linear light drives no coherence between sublevels, so that the populations are enough. The probe is absorbed by the difference of the populations that it
joins. The pumping among the sublevels and into the other ground level is thus complete."""
import itertools

import numpy as np

KB, AMU = 1.380649e-23, 1.66053906660e-27
# mass, abundance, nuclear spin, energies (MHz) of the ground and of the excited hyperfine levels from their centers, all from D. A. Steck, Rubidium 85 and 87 D Line Data
ATOMS = {"87": dict(mass=86.909180531 * AMU, abundance=0.2783, I=1.5, ground={1: -4271.676632, 2: 2563.005979}, D2={0: -302.0738, 1: -229.8518, 2: -72.9112, 3: 193.7407}, D1={1: -510.410, 2: 306.246}, shift={"D2": 78.095, "D1": 77.583}),
         "85": dict(mass=84.911789738 * AMU, abundance=0.7217, I=2.5, ground={2: -1770.8439228, 3: 1264.8885163}, D2={1: -113.208, 2: -83.835, 3: -20.435, 4: 100.205}, D1={2: -210.923, 3: 150.659}, shift={"D2": 0.0, "D1": 0.0})}
WAVELENGTH_NM, GAMMA_MHZ = {"D2": 780.241, "D1": 794.979}, {"D2": 6.0666, "D1": 5.7500}


def spin(j):
    """the matrices j_x, j_y and j_z, with m from j to -j"""
    m = np.arange(j, -j - 1, -1)
    up = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    return 0.5 * (up + up.T), -0.5j * (up - up.T), np.diag(m)


def coupled(I, J):
    """(F, m, vectors) of the hyperfine states of the spins I and J in the basis |m_I, m_J>"""
    i, j = [np.kron(a, np.eye(int(2 * J + 1))) for a in spin(I)], [np.kron(np.eye(int(2 * I + 1)), a) for a in spin(J)]
    f = [a + b for a, b in zip(i, j)]
    square = sum(a @ a for a in f)
    _, v = np.linalg.eigh(square + 1e-3 * f[2])
    expect = lambda a: np.real(np.einsum("ik,ij,jk->k", v.conj(), a, v))
    return np.round(0.5 * (np.sqrt(1 + 4 * expect(square)) - 1), 6), np.round(expect(f[2]), 6), v


def dipole(Je, q):
    """<Je m'| d_q |1/2 m>, the Clebsch-Gordan coefficients, 1 for the closed transition"""
    out = np.zeros((int(2 * Je + 1), 2))
    for a, up in enumerate(np.arange(Je, -Je - 1, -1)):
        for b, m in enumerate((0.5, -0.5)):
            if abs(up - m - q) > 1e-9:
                continue
            if Je == 1.5:
                out[a, b] = {0: np.sqrt(2 / 3), 1: 1.0 if m > 0 else np.sqrt(1 / 3), -1: 1.0 if m < 0 else np.sqrt(1 / 3)}[q]
            else:
                out[a, b] = {0: -np.sqrt(1 / 3) * np.sign(m), 1: np.sqrt(2 / 3), -1: -np.sqrt(2 / 3)}[q]
    return out


def sublevels(isotope, line):
    """(F of the ground sublevels, F' of the excited ones, the squared matrix elements [q][e, g], the frequencies of the lines [e, g] in MHz from the center of the line of 85Rb)"""
    a, Je = ATOMS[isotope], 1.5 if line == "D2" else 0.5
    Fg, _, g = coupled(a["I"], 0.5)
    Fe, _, e = coupled(a["I"], Je)
    S = {q: np.abs(e.conj().T @ np.kron(np.eye(int(2 * a["I"] + 1)), dipole(Je, q)) @ g) ** 2 for q in (-1, 0, 1)}
    nu = np.array([a[line][round(G)] for G in Fe])[:, None] - np.array([a["ground"][round(F)] for F in Fg])[None] + a["shift"][line]
    return Fg, Fe, S, nu


def absorption(nu_MHz, line, saturation=1.0, crossed=False, transit_MHz=0.05, T_K=295.0, reach=4.0, step=0.2):
    """(absorption without the pump, absorption with the pump) of the probe at the frequencies nu_MHz from the center of the line of 85Rb, relative to the largest one without the pump. saturation is the intensity of the pump over
    that of the closed transition, crossed turns the polarization of the probe by 90 degrees, transit_MHz is the rate gamma_t over 2 pi, and step is that of the frequency which the atoms see, over the natural width"""
    nu_MHz, Gamma, k = np.asarray(nu_MHz, float), GAMMA_MHZ[line], 1e3 / WAVELENGTH_NM[line]          # k in MHz per m/s
    bare, pumped, t = np.zeros(len(nu_MHz)), np.zeros(len(nu_MHz)), transit_MHz / GAMMA_MHZ[line]
    for isotope, a in ATOMS.items():
        _, _, S, lines = sublevels(isotope, line)
        nE, nG = lines.shape
        width = k * np.sqrt(KB * T_K / a["mass"])                       # the rms Doppler shift
        seen = np.arange(nu_MHz.min() - reach * width, nu_MHz.max() + reach * width, step * Gamma)          # the frequency of the pump for the atom
        W = 0.5 * saturation * S[0][None] / (1 + 4 * (seen[:, None, None] - lines[None]) ** 2 / Gamma ** 2)          # over Gamma
        A, rhs = np.zeros((len(seen), nG + nE, nG + nE)), np.zeros((len(seen), nG + nE))
        A[:, range(nG), range(nG)] = -W.sum(axis=1) - t
        A[:, :nG, nG:] = np.swapaxes(W, 1, 2) + sum(S.values()).T[None]
        A[:, nG:, :nG] = W
        A[:, range(nG, nG + nE), range(nG, nG + nE)] = -W.sum(axis=2) - 1 - t
        rhs[:, :nG] = -t / nG
        x = np.linalg.solve(A, rhs[..., None])[..., 0]
        joined = x[:, None, :nG] - x[:, nG:, None]                      # n_g - e for every pair of sublevels
        probe = 0.5 * (S[1] + S[-1]) if crossed else S[0]
        for i, f in enumerate(nu_MHz):
            shift = seen - f                                             # the Doppler shift of these atoms for the pump, opposite for the probe
            near = np.abs(shift) < reach * width
            weight = np.exp(-0.5 * (shift[near] / width) ** 2) * step * Gamma / (width * np.sqrt(2 * np.pi)) * a["abundance"]
            L = probe[None] / (1 + 4 * (f - shift[near][:, None, None] - lines[None]) ** 2 / Gamma ** 2)
            bare[i] += np.sum(weight[:, None, None] * L) / nG
            pumped[i] += np.sum(weight[:, None, None] * L * joined[near])
    top = bare.max()
    return bare / top, pumped / top


def features(line):
    """[(isotope, F, (F',) or (F', F''), frequency in MHz)] of every line and crossover of both isotopes"""
    out = []
    for isotope, a in ATOMS.items():
        for F, low in a["ground"].items():
            nu = {G: v - low + a["shift"][line] for G, v in a[line].items() if abs(G - F) <= 1}
            out += [(isotope, F, (G,), v) for G, v in nu.items()] + [(isotope, F, (G, H), 0.5 * (nu[G] + nu[H])) for G, H in itertools.combinations(sorted(nu), 2)]
    return sorted(out, key=lambda q: q[3])
