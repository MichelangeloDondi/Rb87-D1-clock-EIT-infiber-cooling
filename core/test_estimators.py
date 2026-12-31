"""Tests of the estimators of core/trajectories.py: the mean of <n> over the atoms still trapped as a ratio estimator (ratio, stratified),
its standard error from the first-order linearization of the ratio, which includes the fluctuation of the number of atoms still trapped
(spread), and the comparison of two runs of the same trajectories (contrast). The estimators are checked against their definitions written
out stratum by stratum, against closed forms on small examples (one survivor in a stratum, every trajectory trapped, a stratum entirely
lost, unequal weights), against a stratified bootstrap of whole trajectories, which keeps the pairs of two runs together, and on the cases
where they are undefined. The mean itself is that of the standard error conditional on the numbers still trapped, digit for digit."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import trajectories as TR                                                  # noqa: E402
from core.checks import report, finish                                               # noqa: E402


def by_definition(n, atom, weights, counts):
    """the ratio estimator and its standard error written out stratum by stratum, for a single time: mu = sum_a w_a mean_a(X) / D and
    (sum_a w_a^2 var_a(Z) / N_a)^1/2 with Z = (X - mu S) / D, the weights normalized, each mean and variance over the N_a trajectories"""
    w = np.asarray(weights, float) / np.sum(weights)
    S = [[0.0 if np.isnan(n[j]) else 1.0 for j in range(len(n)) if atom[j] == a] for a in range(len(w))]
    X = [[0.0 if np.isnan(n[j]) else float(n[j]) for j in range(len(n)) if atom[j] == a] for a in range(len(w))]
    D = sum(w[a] * np.mean(S[a]) for a in range(len(w)))
    mu = sum(w[a] * np.mean(X[a]) for a in range(len(w))) / D
    var = 0.0
    for a in range(len(w)):
        Z = [(x - mu * s) / D for x, s in zip(X[a], S[a])]
        var += w[a] ** 2 * np.var(Z, ddof=1) / counts[a]
    return mu, np.sqrt(var), D


def conditional(n, atom, weights, counts):
    """the same mean with the standard error conditional on the numbers k_a of trajectories still trapped: each atom weighted by
    W_a = w_a k_a / N_a, with the sample variance of its k_a values, and none for an atom with a single one"""
    n = np.atleast_2d(n)
    A = len(weights)
    kept = ~np.isnan(n)
    x = np.where(kept, n, 0.0)
    k = np.array([np.bincount(atom, row, A) for row in kept.astype(float)])
    s1 = np.array([np.bincount(atom, row, A) for row in x])
    s2 = np.array([np.bincount(atom, row, A) for row in x * x])
    W = np.asarray(weights)[None, :] * k / np.asarray(counts)[None, :]
    m = s1 / np.maximum(k, 1)
    var = np.where(k > 1, np.maximum(s2 - k * m * m, 0.0) / np.maximum(k - 1, 1), 0.0)
    total = W.sum(axis=1)
    return (W * m).sum(axis=1) / total, np.sqrt((W * W * var / np.maximum(k, 1)).sum(axis=1)) / total, total / np.sum(weights)


def close(a, b, tol=1e-12):
    return bool(np.all(np.abs(np.asarray(a, float) - np.asarray(b, float)) <= tol * np.maximum(1.0, np.abs(b))))


# one survivor in a stratum: two atoms of equal weight with two trajectories each, outcomes (0, 0) and (1, lost)
atom, w, N = np.array([0, 0, 1, 1]), np.array([0.5, 0.5]), np.array([2, 2])
n = np.array([0.0, 0.0, 1.0, np.nan])
mu, se, D = (float(v[0]) for v in TR.stratified(n, atom, w, N))
report("one surviving trajectory in a stratum: mean 1/3, weighted fraction still trapped 3/4 and standard error 2/9, where the error "
       "conditional on the survivors vanishes", close(mu, 1 / 3) and close(D, 0.75) and close(se, 2 / 9)
       and conditional(n, atom, w, N)[1][0] == 0,
       "mean %.6f, trapped %.4f, standard error %.6f against 2/9 = %.6f" % (mu, D, se, 2 / 9))

# every trajectory trapped: the ratio reduces to the stratified mean, and its error to the stratified formula
rng = np.random.default_rng(11)
counts = np.array([5, 9, 3, 12, 7])
atom = np.repeat(np.arange(len(counts)), counts)
w = rng.random(len(counts))
n = rng.exponential(0.02, len(atom))
mu, se, D = (float(v[0]) for v in TR.stratified(n, atom, w, counts))
wn = w / w.sum()
plain = sum(wn[a] * n[atom == a].mean() for a in range(len(counts)))
plain_se = np.sqrt(sum(wn[a] ** 2 * n[atom == a].var(ddof=1) / counts[a] for a in range(len(counts))))
report("every trajectory trapped: the mean and its standard error are those of the stratified mean, the fraction trapped is one",
       close(mu, plain) and close(se, plain_se) and close(D, 1.0), "mean %.6e against %.6e, error %.6e against %.6e" % (mu, plain, se, plain_se))

# a stratum entirely lost, the others partly: the closed form of the definition, and the weight of the lost stratum in the fraction trapped
atom = np.repeat([0, 1, 2], [3, 4, 5])
w = np.array([0.3, 0.45, 0.25])
n = np.array([np.nan, np.nan, np.nan, 1.0, 2.0, np.nan, 5.0, 0.5, np.nan, 0.25, 0.75, 1.0])
got = [float(v[0]) for v in TR.stratified(n, atom, w, [3, 4, 5])]
want = by_definition(n, atom, w, [3, 4, 5])
report("a stratum entirely lost: the mean, its standard error and the fraction trapped follow the definition stratum by stratum",
       close(got, want) and close(got[2], 0.45 * 3 / 4 + 0.25 * 4 / 5), "mean %.6f, error %.6f, trapped %.4f" % tuple(got))

# unequal weights, not normalized: the definition, and the same estimates for the weights scaled by any factor
atom = np.repeat(np.arange(4), [6, 3, 8, 5])
w = np.array([2.0, 7.0, 1.0, 4.0])
n = rng.exponential(0.05, len(atom))
n[rng.random(len(atom)) < 0.3] = np.nan
got = [float(v[0]) for v in TR.stratified(n, atom, w, [6, 3, 8, 5])]
scaled = [float(v[0]) for v in TR.stratified(n, atom, 37.5 * w, [6, 3, 8, 5])]
report("unequal weights: the estimates follow the definition and do not depend on the normalization of the weights",
       close(got, by_definition(n, atom, w, [6, 3, 8, 5])) and close(scaled, got), "mean %.6f, error %.6f, trapped %.4f" % tuple(got))

# the mean is that of the conditional error, digit for digit, over many times
atom = np.repeat(np.arange(30), rng.integers(2, 40, 30))
counts = np.bincount(atom)
w = rng.random(30)
n = rng.exponential(0.02, (12, len(atom)))
n[rng.random(n.shape) < 0.2] = np.nan
new, old = TR.stratified(n, atom, w, counts), conditional(n, atom, w, counts)
report("the mean and the fraction still trapped are those of the estimate conditional on the survivors, digit for digit",
       np.array_equal(new[0], old[0]) and np.array_equal(new[2], old[2]), "%d times, %d trajectories" % n.shape)


# against a stratified bootstrap of whole trajectories: atoms whose survivors have very different <n>, half of them lost
def drawn(seed, strata=8, size=(40, 90)):
    g = np.random.default_rng(seed)
    counts = g.integers(*size, strata)
    atom = np.repeat(np.arange(strata), counts)
    w = g.random(strata) + 0.2
    level = np.where(np.arange(strata) % 2, 0.08, 0.005)[atom]
    a = level * (1 + 0.3 * g.standard_normal(len(atom)))
    a[g.random(len(atom)) < np.where(np.arange(strata) % 3, 0.5, 0.1)[atom]] = np.nan
    b = a + 0.01 * g.standard_normal(len(atom)) + 0.002
    b[g.random(len(atom)) < 0.15] = np.nan
    return atom, counts, w, a, b


atom, counts, w, a, b = drawn(3)
boot = np.random.default_rng(4)
reps = 4000
start = np.concatenate([[0], np.cumsum(counts)[:-1]])
means, diffs = np.zeros(reps), np.zeros(reps)
for r in range(reps):
    pick = np.concatenate([s + boot.integers(0, c, c) for s, c in zip(start, counts)])     # whole trajectories, the pairs kept together
    means[r] = TR.stratified(a[pick], atom, w, counts)[0][0]
    diffs[r] = TR.stratified(b[pick], atom, w, counts)[0][0] - means[r]
mu, se, _ = (float(v[0]) for v in TR.stratified(a, atom, w, counts))
cond = float(conditional(a, atom, w, counts)[1][0])
sd = means.std(ddof=1)
report("against a stratified bootstrap of whole trajectories, the standard error of the mean agrees within 6 percent, while the error "
       "conditional on the survivors misses it by more than 20 percent", abs(se / sd - 1) < 0.06 and abs(cond / sd - 1) > 0.2,
       "linearized %.3e, conditional %.3e, bootstrap %.3e (%d replicates)" % (se, cond, sd, reps))
c = {key: float(v[0]) for key, v in TR.contrast(b, a, atom, w, counts).items()}
sd = diffs.std(ddof=1)
report("against the same bootstrap, the standard error of the difference of the two means of paired runs agrees within 6 percent",
       abs(c["difference_sem"] / sd - 1) < 0.06, "linearized %.3e, bootstrap %.3e" % (c["difference_sem"], sd))
mu_b = float(TR.stratified(b, atom, w, counts)[0][0])
common = TR.stratified(b - a, atom, w, counts)
report("the comparison gives the difference of the two means, each over its own survivors, and the mean difference over the trajectories "
       "trapped in both, with their fractions trapped", close(c["difference"], mu_b - mu) and close(c["common"], common[0][0])
       and close(c["common_sem"], common[1][0]) and close(c["survival_both"], common[2][0])
       and c["survival_both"] <= min(c["survival_a"], c["survival_b"]),
       "difference %+.4e, common %+.4e" % (c["difference"], c["common"]))
same = TR.contrast(a, a, atom, w, counts)
report("a run compared with itself differs by zero with a zero standard error", same["difference"][0] == 0 and same["difference_sem"][0] == 0)

# the undefined cases are flagged
w2, N2 = np.array([0.5, 0.5]), np.array([2, 2])
lost = TR.stratified(np.array([np.nan] * 4), np.array([0, 0, 1, 1]), w2, N2)
absent = TR.stratified(np.array([0.1, 0.2]), np.array([0, 0]), w2, np.array([2, 0]))
weightless = TR.stratified(np.array([0.1, 0.2]), np.array([0, 0]), np.array([1.0, 0.0]), np.array([2, 0]))
single = TR.stratified(np.array([0.1, 0.2, 0.3]), np.array([0, 0, 1]), w2, np.array([2, 1]))
report("undefined estimates are nan: every trajectory lost (no denominator), a stratum of positive weight without a trajectory, and the "
       "standard error with a single trajectory in a stratum; a stratum of zero weight without trajectories is ignored",
       np.isnan(lost[0][0]) and np.isnan(lost[1][0]) and lost[2][0] == 0 and np.isnan(absent[0][0]) and np.isnan(absent[1][0])
       and close(weightless[0][0], 0.15) and np.isfinite(weightless[1][0]) and np.isfinite(single[0][0]) and np.isnan(single[1][0]))
try:
    TR.stratified(np.array([0.1, 0.2, 0.3]), np.array([0, 0, 1]), w2, np.array([2, 2]))
    refused = False
except ValueError:
    refused = True
report("counts that are not the numbers of trajectories of the strata are refused", refused)

# the mean and the estimated variance of the same atoms vary together where a few hot atoms carry the mean: Cov = mu_3 / N, and a mean of clouds weighted with 1 / variance lies too low by mu_3 / (N variance)
rng, hot = np.random.default_rng(12), 0.03
some = rng.binomial(4400, hot, 40000) / 4400                       # the share of hot atoms in clouds of 4400 atoms, which all hold some
x = rng.exponential(size=(5000, 440))
for word, average, variance, skew, excess, over in (("atoms that are cold or hot", some, some * (1 - some), (1 - 2 * hot) / np.sqrt(hot * (1 - hot)), 1 / (hot * (1 - hot)) - 6, np.sqrt((1 - hot) / hot) / 4400),
                                                    ("an exponential distribution", x.mean(axis=1), x.var(axis=1, ddof=1), 2.0, 6.0, 1.0 / 440)):
    rho, told = np.corrcoef(average, variance)[0, 1], skew / np.sqrt(excess + 2)
    low, expected = 1 - np.average(average, weights=1 / variance) / average.mean(), skew * over          # over: the standard deviation of the atoms over their mean and their number
    report("%s: the mean of a cloud and its variance correlate as skewness and kurtosis give, and weights 1 / variance lower the mean of many clouds by mu_3 / (N variance)" % word, abs(rho - told) < 0.02 and abs(low / expected - 1) < 0.15,
           "correlation %.3f and %.3f, %.2f and %.2f percent" % (rho, told, 100 * low, 100 * expected))
finish()
