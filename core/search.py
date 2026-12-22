"""A search of the settings that uses few evaluations: a compass search whose rounds also try the step that a parabola along each
coordinate predicts (model_search).

One round evaluates the two neighbors x +- h_i e_i of every coordinate. The three values along each coordinate give a parabola, whose
minimum is that coordinate's share of a joint step, limited to REACH steps. Where the parabola has no minimum the share is REACH steps
downhill, or none at a maximum. The joint step and its half are evaluated too. The best point of all moves the search. Each step length
follows its share: it doubles where the share reaches the limit and halves where the share is small. A round that finds no lower point
halves every step. The search ends when two rounds in a row lower the function by less than tol, or after the given rounds.

The function is the logarithm of the mean occupation. A value that is not finite counts as BAD, so that a failed evaluation never wins."""
import numpy as np

BAD = 10.0         # the value of a point whose evaluation failed: e^10 quanta
REACH = 2.0        # the largest share of a coordinate in the joint step, in units of its step


def finite(value):
    """the value, or BAD where it is not finite"""
    return float(value) if np.isfinite(value) else BAD


def shares(fx, lower, upper):
    """the share of one coordinate in the joint step, in units of its step, from the values at x, x - h and x + h"""
    slope, curvature = 0.5 * (upper - lower), upper + lower - 2 * fx
    if curvature > 1e-12:
        return float(np.clip(-slope / curvature, -REACH, REACH))
    return REACH * float(np.sign(lower - upper)) if min(lower, upper) < fx else 0.0


def share(center, lower, upper):
    """shares(), and a whole step to the other side when the model refuses one neighbor (None) and the other one lies below the center"""
    if lower is not None and upper is not None:
        return shares(center, lower, upper)
    return next((sign for v, sign in ((lower, -1.0), (upper, 1.0)) if v is not None and v < center), 0.0)


def model_search(f, x0, steps, lower, upper, rounds=12, tol=0.01, free=None, evaluate=None):
    """(x, f(x), record) from the start x0. free lists the coordinates searched (all by default), and evaluate(f, points) returns the values
    at a list of points, one after the other by default. The record holds the evaluations, the rounds, the path of the best points and
    whether the search ended by tol"""
    evaluate = evaluate or (lambda g, points: [g(p) for p in points])
    x, h = np.array(x0, float), np.array(steps, float)
    lower, upper = np.array(lower, float), np.array(upper, float)
    free = list(range(len(x))) if free is None else list(free)
    clip = lambda y: np.clip(y, lower, upper)
    x = clip(x)
    fx = finite(evaluate(f, [x])[0])
    count, small, path = 1, 0, [(x.tolist(), fx)]
    k = 0
    while k < rounds and small < 2:
        k += 1
        points = [clip(x + s * h[i] * np.eye(len(x))[i]) for i in free for s in (-1, 1)]
        values = [finite(v) for v in evaluate(f, points)]
        d = np.zeros(len(x))
        for j, i in enumerate(free):
            d[i] = shares(fx, values[2 * j], values[2 * j + 1])
        joint = [clip(x + a * d * h) for a in (1.0, 0.5)]
        points += joint
        values += [finite(v) for v in evaluate(f, joint)]
        count += len(points)
        best = int(np.argmin(values))
        gain = fx - values[best]
        if gain > 0:
            x, fx = points[best], values[best]
            for i in free:
                h[i] *= 2.0 if abs(d[i]) >= REACH else 0.5 if abs(d[i]) < 0.3 else 1.0
        else:
            h[free] = h[free] / 2
        small = small + 1 if gain < tol else 0
        path.append((x.tolist(), fx))
    return x, fx, dict(evaluations=count, rounds=k, converged=small >= 2, path=path, steps=h.tolist())
