"""EIT cooling of one trapped atom from scratch: the master equation in NumPy alone, with nothing imported from core/. The program takes a few seconds.

    python minimal.py

An atom with the ground states |1> and |2> and the excited state |3> oscillates in a harmonic site. The probe drives 1-3 and runs along -z, the control drives 2-3 and runs along +z. In the frame that rotates with both fields

    H = (D + d) |1><1| + D |2><2| + W a^dag a + [ (Op/2) |3><1| e^(-i eta x) + (Oc/2) |3><2| e^(i eta x) + h.c. ],        x = a + a^dag.

The excited state decays at the rate G into |1> with the share B and into |2> with 1 - B. A photon leaves in the direction u = cos(theta) with the probability 3 (1 + u^2) / 8 and kicks the atom by e^(-i eta u x). The theory
derives this model (theory/motion.md), and chapter 1 solves it with the code of the study."""
import json
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")                            # one thread, since many small matrices take longer with several
import numpy as np                                                            # noqa: E402

G, W, ETA, B = 2 * np.pi * 5.75, 2 * np.pi * 0.30124, 0.10981, 0.25          # the linewidth and the axial frequency (rad/us), the Lamb-Dicke parameter and the share of the decay into |1>
N = 12                                                                        # the axial levels
LEVEL = np.kron(np.eye(3), np.diag(np.arange(N)))                             # the operator n


def liouvillian(detuning_MHz, ratio, two_photon_kHz=0.0, strength=1.0):
    """the matrix L of d(rho)/dt = L rho, for the detuning D of the control, the ratio Op / Oc and the two-photon detuning d. With strength 1 the light shift of the control equals the axial frequency, the cooling condition"""
    D, d = 2 * np.pi * detuning_MHz, 2e-3 * np.pi * two_photon_kHz
    Oc = np.sqrt(strength * 4 * W * (D + W) / (1 + ratio ** 2))
    a = np.diag(np.sqrt(np.arange(1, N)), 1)
    x, vectors = np.linalg.eigh(a + a.T)
    kick = lambda k: vectors @ np.diag(np.exp(1j * k * x)) @ vectors.T        # the operator e^(i k x)
    state = np.eye(3)
    up = np.kron(np.outer(state[2], state[0]), 0.5 * ratio * Oc * kick(-ETA)) + np.kron(np.outer(state[2], state[1]), 0.5 * Oc * kick(ETA))
    H = np.kron(np.diag([D + d, D, 0.0]), np.eye(N)) + W * LEVEL + up + up.conj().T
    one = np.eye(3 * N)
    L = -1j * (np.kron(H, one) - np.kron(one, H.T))
    directions, weights = np.polynomial.legendre.leggauss(6)
    for ground, share in ((0, B), (1, 1 - B)):
        for u, w in zip(directions, weights * 3 / 8 * (1 + directions ** 2)):
            C = np.sqrt(G * share * w) * np.kron(np.outer(state[ground], state[2]), kick(-ETA * u))
            CC = C.conj().T @ C
            L += np.kron(C, C.conj()) - 0.5 * np.kron(CC, one) - 0.5 * np.kron(one, CC.T)
    return L


def stationary(L):
    """<n> of the state that L leaves as it is"""
    A, b = L.copy(), np.zeros(len(L), complex)
    A[0], b[0] = np.eye(3 * N).ravel(), 1.0                                   # the trace in the place of one equation
    return float(np.real(np.trace(LEVEL @ np.linalg.solve(A, b).reshape(3 * N, 3 * N))))


def cooling(L, n_start, times_us):
    """<n> against the time from a thermal distribution in |1>"""
    p = (n_start / (1 + n_start)) ** np.arange(N)
    rho = np.kron(np.diag([1.0, 0.0, 0.0]), np.diag(p / p.sum())).astype(complex).ravel()
    values, vectors = np.linalg.eig(L)
    parts, sums = np.linalg.solve(vectors, rho), LEVEL.T.ravel() @ vectors
    return [float(np.real(np.sum(sums * parts * np.exp(values * t)))) for t in times_us]


if __name__ == "__main__":
    print("detuning (MHz)   stationary <n>   limit (G / 4 D)^2")
    for MHz in (25.0, 50.0, 100.0, 200.0):
        print("%10.0f %18.2e %17.2e" % (MHz, stationary(liouvillian(MHz, 0.003)), (G / (8 * np.pi * MHz)) ** 2))
    print("The recoil of the photons and the next orders in the Lamb-Dicke parameter keep <n> above the limit.\n")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "chapters", "01_three_level", "results", "optimum.json"), encoding="utf-8") as f:
        study = json.load(f)
    s = study["refinement"]
    L = liouvillian(s["Delta_MHz"], s["ratio"], s["delta_kHz"], s["placement"])
    print("at the optimum of chapter 1: stationary <n> = %.3e, and %.3e from the code of the study" % (stationary(L), study["n_ss"]))
    times = (0.0, 200.0, 500.0, 1000.0, 2000.0, 5000.0)
    print("time (ms)  " + "  ".join("%7.1f" % (1e-3 * t) for t in times) + "\n<n>        " + "  ".join("%7.1e" % n for n in cooling(L, 0.617, times)))
