"""A matrix-free solver of the master equation of an atom with internal levels and one motional mode.

The density matrix rho lives in the product of n internal states and N motional levels, dimension d = n N, and obeys

    d rho / dt = L rho = -i (H_eff rho - rho H_eff^dagger) + sum_k L_k rho L_k^dagger,      H_eff = H - (i/2) K.

Each jump operator is L_k = A_k (x) M_k, an internal operator times a motional one. K is the total decay operator sum_k L_k^dagger L_k of the
untruncated jumps, so a jump that would carry population out of the N kept levels removes it: the trace of rho then measures the population
that has left, and nothing is redistributed inside the kept levels.

For small dimensions the stationary state and the slowest eigenvalues are also obtained directly from the sparse matrix of L
(stationary_direct, slow_eigenvalues). For any dimension, two quantities are computed from the resolvent (1 - gamma L)^(-1):
  - the stationary state, as the eigenvector of L whose eigenvalue is closest to zero (a Ritz vector of the Krylov space below, polished
    by inverse iteration); with loss it is the quasi-stationary state, normalized to unit trace;
  - rho(t) = exp(L t) rho(0), by a shift-and-invert Krylov method [J. van den Eshof and M. Hochbruck, SIAM J. Sci. Comput. 27, 1438 (2006)]:
    the Arnoldi process on (1 - gamma L)^(-1) gives V_m and H_m, and exp(L t) rho(0) = |rho(0)| V_m exp(t (1 - H_m^(-1)) / gamma) e_1.
Each resolvent is applied by GMRES, preconditioned by the no-jump part: (1 - gamma L_0) X = B with L_0 X = -i (H_eff X - X H_eff^dagger) is
the Sylvester equation (1/2 + i gamma H_eff) X + X (1/2 - i gamma H_eff^dagger) = B, solved exactly: elementwise in the eigenbasis of H_eff
when that basis is well conditioned, by a triangular solve in its Schur basis otherwise. Every
solve is checked by its backward error on the unpreconditioned equation, and every Krylov result against a smaller Krylov space.
"""
from functools import lru_cache

import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.sparse.csgraph import connected_components

SOLVE_TOL = 1e-12          # relative tolerance of each preconditioned GMRES solve
KRYLOV_DIM = 24            # dimension of the shift-and-invert Krylov space
KRYLOV_CHECK = 6           # the result is compared with the one from KRYLOV_DIM - KRYLOV_CHECK vectors
EIGENBASIS_MAX_CONDITION = 1e6     # above this condition number of the eigenvectors of H_eff, the Schur basis is used
UNLINKED = 1e-14                   # of eigen: the part of the largest element of a matrix below which an element is a rounding error
BACKWARD_ERROR_MAX = 1e-13         # largest accepted normwise backward error |X - gamma L X - B| / (|B| + |1 - gamma L| |X|) of a solve,
                                   # with |1 - gamma L| estimated as 1 + 2 gamma max|eig(H_eff)|
STATIONARY_RESIDUAL_MAX = 5e-11    # largest accepted |L rho - lambda rho| / (|L| |rho|) of a stationary state, which is then the exact one
                                   # of a generator changed by this relative amount; with a weak probe the inverse iteration stops
                                   # improving near 1e-11, the precision of its solves
POLISH_MORE = 12                   # inverse iterations added, one at a time, to a stationary state whose residual is still above it
SLOW_SHIFT_US = 1.0e6              # the shift of the last inverse iterations, for a stationary state still above it after POLISH_MORE: where the
                                   # light is weak, at the edge of the beam with a weak probe, relaxations of a few per second separate from the
                                   # stationary state only at a shift of their own time scale. The error of the state is then the residual
                                   # times |L| over the gap to the next relaxation rate, a factor near 1e9 there, so these iterations continue
                                   # to the precision of the solves
SLOW_POLISH = 30                   # the most of these iterations, each of which divides the residual by about the ratio of the two slowest
                                   # relaxation rates, near three at the edge of the beam


class SolverError(RuntimeError):
    pass


@lru_cache(maxsize=None)
def exponential_poles(order):
    """the poles z_k and the residues c_k of the rational function sum_k c_k / (z - z_k) that approximates exp(z) on the negative real axis,
    from the Caratheodory-Fejer method [L. N. Trefethen, J. A. C. Weideman and T. Schmelzer, BIT 46, 653 (2006)]. The largest error falls by
    about 9.3 for each order: 2e-6 at order 6 and 2e-8 at order 8"""
    K, nf, scl = 75, 1024, 9.0
    w = np.exp(2j * np.pi * np.arange(nf) / nf)
    t = np.real(w)
    c = np.real(np.fft.fft(np.exp(scl * (t - 1) / (t + 1 + 1e-16)))) / nf
    f = np.polyval(c[K::-1], w)
    U, S, Vh = np.linalg.svd(sla.hankel(c[1:K + 1]))
    s, u, v = S[order], U[::-1, order], Vh[order]
    pad = np.zeros(nf - K)
    b = np.fft.fft(np.concatenate([u, pad])) / np.fft.fft(np.concatenate([v, pad]))
    rt = f - s * w ** K * b
    zr = np.roots(v)
    q = zr[np.abs(zr) > 1]
    pt = rt * np.polyval(np.poly(q), w)
    ptc = (np.real(np.fft.fft(pt)) / nf)[order::-1]
    residues = np.array([np.polyval(ptc, qk) / np.prod(qk - np.delete(q, k)) for k, qk in enumerate(q)])
    z = scl * (q - 1) ** 2 / (q + 1) ** 2
    return z, 4 * residues * z / (q ** 2 - 1)


class Generator:
    """the algorithms that only need the action of the generator: GMRES for the resolvent, the Krylov space, the time evolution and the
    stationary state. A subclass provides apply, jumps, _no_jump_resolvent, scale, and the hooks below on its own representation of the
    state, which the algorithms treat as a vector (norm, inner product, linear combinations)."""

    def _zeros(self):
        raise NotImplementedError

    def _native(self, x):
        """the state from a flat vector"""
        raise NotImplementedError

    def trace(self, x):
        raise NotImplementedError

    def populations(self, x):
        """the diagonal of the density matrix, as a real vector"""
        raise NotImplementedError

    def hermitize(self, x):
        raise NotImplementedError

    def resolvent(self, B, gamma, tol=SOLVE_TOL, refinements=2):
        """X = (1 - gamma L)^(-1) B by GMRES on X - gamma P^(-1) J(X) = P^(-1) B, with P = 1 - gamma L_0 and J the jump term, followed by up
        to two steps of iterative refinement on the unpreconditioned equation"""
        def matvec(x):
            X = self._native(x)
            return np.ravel(X - gamma * self._no_jump_resolvent(self.jumps(X), gamma))
        size = self._zeros().size
        op = spla.LinearOperator((size, size), matvec=matvec, dtype=complex)
        B = np.asarray(B, complex)
        X = self._zeros()
        R = B
        for step in range(refinements + 1):
            count = [0]
            x, info = spla.gmres(op, np.ravel(self._no_jump_resolvent(R, gamma)), rtol=tol, atol=0.0, restart=min(200, size),
                                 maxiter=50, callback=lambda r: count.__setitem__(0, count[0] + 1), callback_type="pr_norm")
            self.iterations = getattr(self, "iterations", 0) + count[0]
            X = X + self._native(x)
            LX = gamma * self.apply(X)
            R = B - (X - LX)
            residual = np.linalg.norm(R) / (np.linalg.norm(B) + (1 + 2 * gamma * self.scale()) * np.linalg.norm(X))
            if residual <= BACKWARD_ERROR_MAX:
                return X
        raise SolverError("GMRES did not converge: info %d, backward error %.1e" % (info, residual))

    def evolve_quick(self, rho0, t, order=6, tol=1e-7):
        """rho(t) from the rational approximation of the exponential of exponential_poles, for searches: one GMRES solve at the complex shift
        t / z_k for each pair of conjugate poles, without the refinement of resolvent(). The coherences between motional levels, whose
        phase turns many times in t, are damped. They do not enter the populations. The solves are not checked by their backward error, so
        that a result that is quoted comes from evolve()"""
        rho0 = np.asarray(rho0, complex)
        out = self._zeros()
        for z, c in zip(*exponential_poles(order)):
            if z.imag <= 0:                                       # the conjugate pole gives the Hermitian conjugate
                continue
            out = out + 2 * self.hermitize(-(c / z) * self.solve_quick(rho0, t / z, tol))
        return out

    def solve_quick(self, B, gamma, tol=1e-7):
        """(1 - gamma L)^(-1) B by one run of the GMRES of resolvent(), without its refinement and its backward error, for searches"""
        size = self._zeros().size
        op = spla.LinearOperator((size, size), dtype=complex,
                                 matvec=lambda x: np.ravel(self._native(x) - gamma * self._no_jump_resolvent(self.jumps(self._native(x)), gamma)))
        x, info = spla.gmres(op, np.ravel(self._no_jump_resolvent(np.asarray(B, complex), gamma)), rtol=tol, atol=0.0, restart=min(100, size),
                             maxiter=2)
        if info != 0 or not np.isfinite(x).all():
            raise SolverError("a solve of a search did not converge")
        return self._native(x)

    def ritz_state(self, space):
        """the (quasi-)stationary state of unit trace as the Ritz vector of a Krylov space, without the polish of stationary(), for searches"""
        beta, V, Hm = space
        theta, Y = np.linalg.eig(Hm)
        x = sum(c * V[j] for j, c in enumerate(Y[:, int(np.argmax(np.abs(theta)))]))
        return self.hermitize(x / self.trace(x))

    # the two results -------------------------------------------------------------------------------------------------------------------
    def stationary(self, start, gamma, m=KRYLOV_DIM, polish=3, space=None):
        """the (quasi-)stationary state of unit trace: the Ritz vector of the eigenvalue of L closest to zero, from the Krylov space of
        (1 - gamma L)^(-1) built on start (or space, that space as krylov() returns it), polished by polish inverse iterations, by up to
        POLISH_MORE more while its residual is above STATIONARY_RESIDUAL_MAX, which a slow relaxation can require, and then, if it is still
        above, by up to SLOW_POLISH at the shift SLOW_SHIFT_US until the residual stops halving, which a relaxation slower than 1 / gamma
        requires; gamma is a time of the order of the slowest relaxation"""
        beta, V, Hm = self.krylov(start, gamma, m) if space is None else space
        theta, Y = np.linalg.eig(Hm)
        i = int(np.argmax(np.abs(theta)))                         # theta = 1 / (1 - gamma lambda) is largest for lambda closest to zero
        x = sum(c * V[j] for j, c in enumerate(Y[:, i]))
        x = x / self.trace(x)
        for _ in range(polish):
            x = self.resolvent(x, gamma)
            x = x / self.trace(x)

        def residual(x):
            Lx = self.apply(x)
            self.loss_rate = -float(np.real(np.vdot(x, Lx) / np.vdot(x, x)))       # zero without loss
            self.stationary_residual = np.linalg.norm(Lx + self.loss_rate * x) / (self.scale() * np.linalg.norm(x))
            return self.stationary_residual
        for extra in range(POLISH_MORE + 1):
            if extra:
                x = self.resolvent(x, gamma)
                x = x / self.trace(x)
            x = self.hermitize(x)
            if residual(x) <= STATIONARY_RESIDUAL_MAX:
                return x
        for _ in range(SLOW_POLISH):
            last = self.stationary_residual
            x = self.hermitize(self.resolvent(x, max(gamma, SLOW_SHIFT_US)))
            x = x / self.trace(x)
            if residual(x) > last / 2:
                break
        if self.stationary_residual <= STATIONARY_RESIDUAL_MAX:
            return x
        raise SolverError("the stationary state did not converge: |L rho - lambda rho| / (|L| |rho|) = %.1e" % self.stationary_residual)

    def krylov(self, rho0, gamma, m=KRYLOV_DIM, quick=False):
        """the Arnoldi process on (1 - gamma L)^(-1) from rho0: returns (norm, basis, Hessenberg matrix). With quick, for searches, each solve is
        that of solve_quick()"""
        beta = np.linalg.norm(rho0)
        V = [np.asarray(rho0, complex) / beta]
        Hm = np.zeros((m + 1, m), complex)
        for j in range(m):
            w = self.solve_quick(V[j], gamma) if quick else self.resolvent(V[j], gamma)
            for _ in range(2):                                    # Gram-Schmidt, repeated once for orthogonality
                for i in range(j + 1):
                    c = np.vdot(V[i], w)
                    Hm[i, j] += c
                    w = w - c * V[i]
            Hm[j + 1, j] = np.linalg.norm(w)
            if Hm[j + 1, j] < 1e-14 * beta:
                return beta, V, Hm[:j + 1, :j + 1]
            V.append(w / Hm[j + 1, j])
        return beta, V[:m], Hm[:m, :m]

    def rates(self, rho0, gamma, m=KRYLOV_DIM):
        """the eigenvalues of L closest to the shift, from the Ritz values of the Krylov space of (1 - gamma L)^(-1) built on rho0"""
        _, _, Hm = self.krylov(rho0, gamma, m)
        return (1 - 1 / np.linalg.eigvals(Hm)) / gamma

    def evolve_many(self, rho0, times, per_decade=1, m=KRYLOV_DIM, tol=1e-6):
        """rho(t) at times spanning several decades: one Krylov space for each group of times within a factor 10^(1/per_decade). Where the
        comparison with the smaller space fails, the space of that group is doubled. Where it still fails, the state is propagated in steps
        from the latest time already computed (march); a larger space does not reduce the error there, because the error then comes from spurious Ritz
        values of the projected generator, and not from the size of the space"""
        times = np.asarray(times, float)
        out = [None] * len(times)
        groups = {}
        for i, t in enumerate(times):
            groups.setdefault(int(np.floor(np.log10(t) * per_decade)), []).append(i)
        latest = (0.0, rho0)                                      # the latest time computed, and its state
        for _, idx in sorted(groups.items()):
            idx = sorted(idx, key=lambda i: times[i])
            ts = times[idx]
            gamma = 0.25 * np.sqrt(ts.min() * ts.max())
            try:
                states = self.evolve(rho0, ts, gamma=gamma, m=m, tol=tol)
            except SolverError:
                try:
                    states = self.evolve(rho0, ts, gamma=gamma, m=2 * m, tol=tol)
                except SolverError:
                    states = []
                    for t in ts:
                        latest = (t, self.march(latest[1], t - latest[0], m, tol))
                        states.append(latest[1])
            for i, st in zip(idx, states):
                out[i] = st
            latest = (ts[-1], states[-1])
        return out

    def march(self, rho0, t, m=KRYLOV_DIM, tol=1e-6, smallest=1e-3):
        """rho(t) from rho0 in steps, each from its own Krylov space with the shift a tenth of the step: a step that fails the comparison with
        the smaller space is halved, and a step that succeeds lets the next one double, down to the fraction smallest of t"""
        x, done, h = rho0, 0.0, t
        while done < t * (1 - 1e-12):
            h = min(h, t - done)
            try:
                x = self.evolve(x, [h], gamma=0.1 * h, m=m, tol=tol)[0]
            except SolverError:
                if h < smallest * t:
                    raise
                h /= 2
                continue
            done += h
            h *= 2
        return x

    def evolve(self, rho0, times, gamma=None, m=KRYLOV_DIM, tol=1e-6):
        """[rho(t) for t in times] from rho0, all from one Krylov space with the shift gamma (default: a tenth of the largest time). The
        populations from m vectors are compared with those from m - KRYLOV_CHECK, and the largest difference must stay below tol.

        The space resolves the modes of L whose eigenvalues lambda keep |1 - gamma lambda| moderate. Coherences between motional levels
        oscillate at multiples of the trap frequency omega_z and decay slowly; when gamma omega_z >> 1 they are not resolved. They do not enter the
        populations, and so the mean occupation, beyond a relative 1e-5 in the tests of core/test_lindblad.py; quantities that depend on
        those coherences must not be taken from this method"""
        times = np.atleast_1d(np.asarray(times, float))
        gamma = 0.1 * times.max() if gamma is None else gamma
        beta, V, Hm = self.krylov(rho0, gamma, m)

        def states(mm):
            G = (np.eye(mm) - np.linalg.inv(Hm[:mm, :mm])) / gamma
            out = []
            for t in times:
                c = beta * sla.expm(t * G)[:, 0]
                out.append(sum(ci * V[i] for i, ci in enumerate(c)))
            return out
        full = states(len(V))
        if len(V) < m:               # the space closed before m vectors: it is invariant under the resolvent, and the result is exact
            self.krylov_error = 0.0
        else:
            less = states(len(V) - KRYLOV_CHECK)
            self.krylov_error = max(np.abs(self.populations(a) - self.populations(b)).max() / np.abs(self.trace(a)) for a, b in zip(full, less))
        if not self.krylov_error <= tol:                   # a NaN difference fails too
            raise SolverError("the Krylov space is too small: difference %.1e at gamma %.3g" % (self.krylov_error, gamma))
        self.ritz = 1 - 1 / np.linalg.eigvals(Hm)                 # gamma times the eigenvalues of L closest to zero
        self.ritz = self.ritz / gamma
        return full


def eigen(h):
    """the eigenvalues of the matrix h, its eigenvectors S (columns) and the inverse of S, or None for S and its inverse where the condition number of S reaches EIGENBASIS_MAX_CONDITION.

    States that h does not link, directly or through others, are diagonalized apart. With the field along the fiber light drives sublevels of even m to sublevels of odd m alone, so that the
    ground sublevels of even m and the excited ones of odd m form one half of h and the others the second half, each in an eighth of the time of the whole. A link below UNLINKED times the
    largest element is a rounding error of the diagonalization of the atom"""
    h = np.asarray(h, complex)
    count, half = connected_components(sp.csr_matrix(np.abs(h) > UNLINKED * np.abs(h).max()), directed=False)
    lam, S, Si = np.zeros(len(h), complex), np.zeros_like(h), np.zeros_like(h)
    for rows in (np.flatnonzero(half == k) for k in range(count)):
        at = np.ix_(rows, rows)
        lam[rows], S[at] = np.linalg.eig(h[at])
        try:
            Si[at] = np.linalg.inv(S[at])
        except np.linalg.LinAlgError:
            return lam, None, None
    if np.linalg.norm(S) * np.linalg.norm(Si) >= EIGENBASIS_MAX_CONDITION and np.linalg.cond(S) >= EIGENBASIS_MAX_CONDITION:          # the product of the two norms is an upper bound of the condition number
        return lam, None, None
    return lam, S, Si


class Lindblad(Generator):
    """the generator L for H (d x d), the decay operator K (d x d) and the jump channels.

    channels is a list of (internal operators, kernel): each kernel is a list of (weight, M) motional pieces, and each internal operator A of the
    channel forms the jumps sqrt(weight) A (x) M with every piece of the kernel. dims = (n, N)."""

    def __init__(self, H, K, channels, dims):
        self.n, self.N = dims
        self.d = self.n * self.N
        assert H.shape == (self.d, self.d) and K.shape == (self.d, self.d)
        self.H = np.asarray(H, complex)
        self.Heff = self.H - 0.5j * np.asarray(K, complex)
        self.channels = []
        for As, kernel in channels:
            Ms = np.array([M for w, M in kernel], complex)
            self.channels.append(([np.asarray(A, complex) for A in As], np.array([w for w, M in kernel], float), Ms, Ms.conj().transpose(0, 2, 1)))
        # the no-jump resolvent is applied in the eigenbasis of H_eff when that basis is well conditioned, and in its Schur basis otherwise
        lam, S, Si = eigen(self.Heff)
        if S is not None:
            self._lam, self._S, self._Si = lam, S, Si
        else:
            T, U = sla.schur(self.Heff, output="complex")
            flip = np.arange(self.d)[::-1]
            self._T, self._U = T, U
            self._R, self._W = T.conj().T[np.ix_(flip, flip)], U[:, flip]       # the Schur form of H_eff^dagger, upper triangular
            self._trsyl = sla.get_lapack_funcs("trsyl", (T,))

    def _zeros(self):
        return np.zeros((self.d, self.d), complex)

    def _native(self, x):
        return np.reshape(x, (self.d, self.d))

    def trace(self, x):
        return np.trace(x)

    def populations(self, x):
        return np.real(np.diag(x))

    def hermitize(self, x):
        return 0.5 * (x + x.conj().T)

    # the action of the generator ---------------------------------------------------------------------------------------------------------
    def _blocks(self, rho):
        return rho.reshape(self.n, self.N, self.n, self.N)

    def jumps(self, rho):
        """sum_k L_k rho L_k^dagger"""
        R = self._blocks(rho)
        out = np.zeros((self.n, self.N, self.n, self.N), complex)
        for As, w, Ms, Msd in self.channels:
            pairs = {(b, c) for A in As for b in np.nonzero(A)[1] for c in np.nonzero(A)[1]}
            S = {(b, c): np.einsum("k,kij->ij", w, Ms @ R[b, :, c, :] @ Msd) for b, c in pairs}
            for A in As:
                rows, cols = np.nonzero(A)
                for a, b in zip(rows, cols):
                    for dd, c in zip(rows, cols):
                        out[a, :, dd, :] += A[a, b] * np.conj(A[dd, c]) * S[(b, c)]
        return out.reshape(self.d, self.d)

    def apply(self, rho):
        """L rho"""
        return -1j * (self.Heff @ rho - rho @ self.Heff.conj().T) + self.jumps(rho)

    def outflow(self, rho):
        """the rate -d Tr(rho)/dt = Tr(K rho) - Tr(sum_k L_k rho L_k^dagger) at which population leaves the kept levels. It is linear in rho
        and, for a density matrix, not negative: K minus the kept jumps is the decay into the motional levels that are not kept"""
        K = 1j * (self.Heff - self.Heff.conj().T)
        return np.sum(K * rho.T) - np.trace(self.jumps(rho))

    # the resolvent ---------------------------------------------------------------------------------------------------------------------
    def _no_jump_resolvent(self, B, gamma):
        """(1 - gamma L_0)^(-1) B: elementwise in the eigenbasis of H_eff, or by a triangular Sylvester solve in its Schur basis"""
        if hasattr(self, "_lam"):
            Bt = self._Si @ B @ self._Si.conj().T
            return self._S @ (Bt / (1 + 1j * gamma * (self._lam[:, None] - self._lam.conj()[None, :]))) @ self._S.conj().T
        a = 0.5 * np.eye(self.d) + 1j * gamma * self._T
        b = 0.5 * np.eye(self.d) - 1j * gamma * self._R
        c = self._U.conj().T @ B @ self._W
        y, scale, info = self._trsyl(a, b, c)
        if info < 0:
            raise SolverError("the Sylvester solve failed")
        return self._U @ (y / scale) @ self._W.conj().T

    def scale(self):
        """a rate that bounds the generator: the largest |eigenvalue| of H_eff, used to normalize residuals"""
        if not hasattr(self, "_scale"):
            self._scale = float(np.abs(self._lam if hasattr(self, "_lam") else np.diag(self._T)).max())
        return self._scale

    # direct solutions, for dimensions d^2 up to a few thousand ------------------------------------------------------------------------
    def matrix(self):
        """the generator as a sparse d^2 x d^2 matrix acting on rho.ravel() (rows stacked): vec(A X B) = (A (x) B^T) vec(X)"""
        Id = sp.identity(self.d, format="csr")
        Hs = sp.csr_matrix(self.Heff)
        G = -1j * (sp.kron(Hs, Id) - sp.kron(Id, Hs.conj()))
        for As, w, Ms, _ in self.channels:
            for A in As:
                for wk, M in zip(w, Ms):
                    Lk = sp.csr_matrix(np.sqrt(wk) * np.kron(A, M))
                    G = G + sp.kron(Lk, Lk.conj())
        return G.tocsc()

    def stationary_direct(self, start, iterations=3):
        """the (quasi-)stationary state by inverse iteration with the dense LU factorization of L itself"""
        G = self.matrix().toarray()
        lu = sla.lu_factor(G, check_finite=False)
        x = np.asarray(start, complex).ravel()
        for _ in range(iterations):
            x = sla.lu_solve(lu, x, check_finite=False)
            x = x / np.trace(x.reshape(self.d, self.d))
        x = x.reshape(self.d, self.d)
        x = 0.5 * (x + x.conj().T)
        Lx = self.apply(x)
        self.loss_rate = -float(np.real(np.vdot(x, Lx) / np.vdot(x, x)))
        self.stationary_residual = np.linalg.norm(Lx + self.loss_rate * x) / (self.scale() * np.linalg.norm(x))
        if self.stationary_residual > STATIONARY_RESIDUAL_MAX:
            raise SolverError("the stationary state did not converge: |L rho - lambda rho| / (|L| |rho|) = %.1e" % self.stationary_residual)
        return x

    def slow_eigenvalues(self, count=8, sigma=0.0):
        """the count eigenvalues of L closest to sigma, by shift-and-invert Arnoldi on the sparse generator. A sigma just right of zero,
        of the order of the slowest rate sought, keeps the factorization away from the zero eigenvalue of the stationary state"""
        vals = spla.eigs(self.matrix(), k=count, sigma=sigma, which="LM", return_eigenvectors=False)
        return vals[np.argsort(np.abs(vals))]


class BlockLindblad(Generator):
    """the generator of a density matrix that is block diagonal in the internal states and stays so: H and K are block diagonal, and every
    jump carries one block into one block. The state is the list of blocks rho_b, of dimension n_b N, stored as one flat vector; the
    off-diagonal blocks, which no term generates, are not stored.

    blocks is the list of internal dimensions n_b; H and K are lists of (n_b N) x (n_b N) matrices; jumps is a list of (target, source, A,
    kernel), with A the internal operator (n_target x n_source) and kernel an index into kernels, a list of (weights, motional matrices
    M_k); the jump term adds sum_k w_k (A (x) M_k) rho_source (A (x) M_k)^dagger to rho_target. K must be the total decay operator of the
    untruncated jumps, as for Lindblad."""

    def __init__(self, blocks, H, K, jumps, kernels, N):
        self.inputs = (list(blocks), H, K, list(jumps), list(kernels), N)          # kept for the trajectories of core.trajectories
        self.N, self.n = N, list(blocks)
        self.dims = [n * N for n in self.n]
        self.offsets = np.concatenate([[0], np.cumsum([d * d for d in self.dims])])
        self.Heff = [np.asarray(h, complex) - 0.5j * np.asarray(k, complex) for h, k in zip(H, K)]
        self.kernels = [(np.asarray(w, float), np.asarray(Ms, complex), np.asarray(Ms, complex).conj().transpose(0, 2, 1)) for w, Ms in kernels]
        # the jumps grouped by source block and kernel: the pairs (b, c) of source indices whose motional block each group transforms,
        # and the contributions coefficient * S_bc to the motional block (a, d) of a target
        groups = {}
        for t, s, A, q in jumps:
            A = np.atleast_2d(np.asarray(A, complex))
            g = groups.setdefault((s, q), dict(pairs=set(), terms=[]))
            nz = list(zip(*np.nonzero(A)))
            for a, b in nz:
                for d, c in nz:
                    g["pairs"].add((b, c))
                    g["terms"].append((t, a, d, b, c, A[a, b] * np.conj(A[d, c])))
        self.groups = [(s, q, sorted(g["pairs"]), g["terms"]) for (s, q), g in groups.items()]
        self._eig = []
        for h in self.Heff:
            lam, S, Si = eigen(h)
            if S is None:
                raise SolverError("an effective Hamiltonian block is not diagonalizable to the required condition")
            self._eig.append((lam, S, Si))

    # the representation --------------------------------------------------------------------------------------------------------------
    def block(self, x, b):
        return x[self.offsets[b]:self.offsets[b + 1]].reshape(self.dims[b], self.dims[b])

    def from_blocks(self, blocks):
        return np.concatenate([np.asarray(r, complex).ravel() for r in blocks])

    def _zeros(self):
        return np.zeros(self.offsets[-1], complex)

    def _native(self, x):
        return np.ravel(x)

    def trace(self, x):
        return sum(np.trace(self.block(x, b)) for b in range(len(self.n)))

    def populations(self, x):
        return np.concatenate([np.real(np.diag(self.block(x, b))) for b in range(len(self.n))])

    def hermitize(self, x):
        return self.from_blocks([0.5 * (r + r.conj().T) for r in (self.block(x, b) for b in range(len(self.n)))])

    # the action of the generator ---------------------------------------------------------------------------------------------------------
    def jumps(self, x):
        N = self.N
        out = [np.zeros((n, N, n, N), complex) for n in self.n]
        for s, q, pairs, terms in self.groups:
            w, Ms, Msd = self.kernels[q]
            R = self.block(x, s).reshape(self.n[s], N, self.n[s], N)
            S = {(b, c): np.einsum("k,kij->ij", w, Ms @ R[b, :, c, :] @ Msd) for b, c in pairs}
            for t, a, d, b, c, coef in terms:
                out[t][a, :, d, :] += coef * S[(b, c)]
        return self.from_blocks([o.reshape(n * N, n * N) for o, n in zip(out, self.n)])

    def apply(self, x):
        rho = [self.block(x, b) for b in range(len(self.n))]
        return self.from_blocks([-1j * (h @ r - r @ h.conj().T) for h, r in zip(self.Heff, rho)]) + self.jumps(x)

    def outflow(self, x):
        """the rate -d Tr(rho)/dt at which population leaves the kept levels, as for Lindblad"""
        decay = sum(np.sum(1j * (h - h.conj().T) * self.block(x, b).T) for b, h in enumerate(self.Heff))
        return decay - self.trace(self.jumps(x))

    def _no_jump_resolvent(self, x, gamma):
        out = []
        for b, (lam, S, Si) in enumerate(self._eig):
            Bt = Si @ self.block(x, b) @ Si.conj().T
            out.append(S @ (Bt / (1 + 1j * gamma * (lam[:, None] - lam.conj()[None, :]))) @ S.conj().T)
        return self.from_blocks(out)

    def scale(self):
        if not hasattr(self, "_scale"):
            self._scale = float(max(np.abs(lam).max() for lam, _, _ in self._eig))
        return self._scale
