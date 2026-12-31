"""A search of the settings that uses few evaluations: a compass search whose rounds also try the step that a parabola along each
coordinate predicts (model_search).

One round evaluates the two neighbors x +- h_i e_i of every coordinate. The three values along each coordinate give a parabola, whose
minimum is that coordinate's share of a joint step, limited to REACH steps. Where the parabola has no minimum the share is REACH steps
downhill, or none at a maximum. The joint step and its half are evaluated too. The best point of all moves the search. Each step length
follows its share: it doubles where the share reaches the limit and halves where the share is small. A round that finds no lower point
halves every step. The search ends when two rounds in a row lower the function by less than tol, or after the given rounds.

The function is the logarithm of the mean occupation. A value that is not finite counts as BAD, so that a failed evaluation is never the lowest value."""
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


def evolution(evaluate, x0, lower, upper, population=24, rounds=120, width=0.15, seed=7, patience=30, tol=2e-3, report=None):
    """(x, f(x), record) from the covariance matrix adaptation of Hansen and Ostermeier, Evol. Comput. 9, 159 (2001), for functions with several valleys. Every round draws population points from a
    normal distribution in the coordinates scaled to the box, and evaluate(points) returns their values, so that a pool of processes works on a whole round. The better half moves the
    mean and shapes the covariance. A point outside the box counts at its edge, with a penalty. The search ends after rounds, or when patience of them lower the best value by less than tol"""
    lower, upper = np.asarray(lower, float), np.asarray(upper, float)
    n, best = len(lower), min(population // 2, population)
    w = np.log(best + 0.5) - np.log(np.arange(1, best + 1))
    w /= w.sum()
    m = 1 / np.sum(w ** 2)
    c_path, c_step = (4 + m / n) / (n + 4 + 2 * m / n), (m + 2) / (n + m + 5)
    c_one = 2 / ((n + 1.3) ** 2 + m)
    c_rank = min(1 - c_one, 2 * (m - 2 + 1 / m) / ((n + 2) ** 2 + m))
    damping = 1 + 2 * max(0.0, np.sqrt((m - 1) / (n + 1)) - 1) + c_step
    length = np.sqrt(n) * (1 - 1 / (4 * n) + 1 / (21 * n ** 2))             # the mean length of a normal vector
    mean, path, turn, C = (np.asarray(x0, float) - lower) / (upper - lower), np.zeros(n), np.zeros(n), np.eye(n)
    rng, found, history = np.random.default_rng(seed), (np.inf, None), []
    for k in range(1, rounds + 1):
        scale, axes = np.linalg.eigh(C)
        scale = np.sqrt(np.maximum(scale, 1e-20))
        steps = rng.standard_normal((population, n)) * scale @ axes.T
        if k == 1:
            steps[0] = 0.0                                                 # the start itself
        points = mean + width * steps
        inside = np.clip(points, 0.0, 1.0)
        values = np.array([finite(v) for v in evaluate(lower + inside * (upper - lower))])
        order = np.argsort(values + 5.0 * np.sum((points - inside) ** 2, axis=1))
        i = int(np.argmin(values))
        if values[i] < found[0]:
            found = (float(values[i]), inside[i].copy())
        move = w @ steps[order[:best]]
        mean = mean + width * move
        turn = (1 - c_step) * turn + np.sqrt(c_step * (2 - c_step) * m) * axes @ (axes.T @ move / scale)
        short = np.linalg.norm(turn) / np.sqrt(1 - (1 - c_step) ** (2 * k)) < (1.4 + 2 / (n + 1)) * length
        path = (1 - c_path) * path + short * np.sqrt(c_path * (2 - c_path) * m) * move
        C = (1 - c_one - c_rank) * C + c_one * (np.outer(path, path) + (1 - short) * c_path * (2 - c_path) * C) + c_rank * (steps[order[:best]].T * w) @ steps[order[:best]]
        width *= np.exp((c_step / damping) * (np.linalg.norm(turn) / length - 1))
        history.append(found[0])
        if report is not None:
            report(k, found[0], lower + found[1] * (upper - lower), width)
        if k > patience and history[-patience - 1] - history[-1] < tol:
            break
    return lower + found[1] * (upper - lower), found[0], dict(evaluations=k * population, rounds=k, values=history, width=float(width))


def descent(evaluate, x0, lower, upper, steps, rounds=30, reach=6.0, tol=5e-3, report=None):
    """(x, f(x), record) by the method of Broyden, Fletcher, Goldfarb and Shanno for smooth functions in one valley, from x0. Every round takes the gradient from a pair of points a tenth of a step apart in each
    coordinate and then eight lengths along the direction of the descent, and evaluate(points) returns the values of a whole batch. The first matrix holds the curvatures of the pairs. Where these lengths lower
    the value by less than tol, a pair half a step apart in each coordinate follows, which finds the way over the narrow resonances of a second dark state. The search ends when these pairs lower it by less
    than tol as well"""
    lower, upper, steps = (np.asarray(v, float) for v in (lower, upper, steps))
    n, eye, small = len(steps), np.eye(len(steps)), 0.1
    low, high = lower / steps, upper / steps
    x, count, path, H, before = np.clip(np.asarray(x0, float) / steps, low, high), 0, [], None, None

    def values(points):
        return np.array([finite(v) for v in evaluate(np.array(points) * steps)])
    f = values([x])[0]
    for k in range(1, rounds + 1):
        # the pairs, one of each at a bound where the box ends
        pairs = [np.clip(x + s * small * eye[i], low, high) for i in range(n) for s in (1, -1)]
        v = values(pairs)
        count += len(pairs)
        up, down = np.array([pairs[2 * i][i] - x[i] for i in range(n)]), np.array([x[i] - pairs[2 * i + 1][i] for i in range(n)])
        g = np.where((up > 0) & (down > 0), (v[0::2] - v[1::2]) / np.maximum(up + down, 1e-12), np.where(up > 0, (v[0::2] - f) / np.maximum(up, 1e-12), (f - v[1::2]) / np.maximum(down, 1e-12)))
        bend = np.where((up > 0) & (down > 0), (v[0::2] + v[1::2] - 2 * f) / small ** 2, 0.0)
        fresh = H is None
        if fresh:
            H = np.diag(1 / np.maximum(np.abs(bend), 0.02))
        elif before is not None:
            s, y = x - before[0], g - before[1]
            if s @ y > 1e-10:
                r = 1 / (s @ y)
                A = eye - r * np.outer(s, y)
                H = A @ H @ A.T + r * np.outer(s, s)
        held = ((x <= low + 1e-9) & (g > 0)) | ((x >= high - 1e-9) & (g < 0))          # coordinates at a bound that the descent would leave
        free = ~held
        d = np.zeros(n)
        d[free] = -H[np.ix_(free, free)] @ g[free]
        if d @ g > 0:
            d = -np.where(held, 0.0, g)
        d *= min(1.0, reach / max(np.abs(d).max(), 1e-12))
        trial = [np.clip(x + t * d, low, high) for t in (2.0, 1.4, 1.0, 0.7, 0.4, 0.2, 0.1, 0.03)]
        w = np.concatenate([values(trial), v])
        count += len(trial)
        trial, before, compass = trial + pairs, (x, g), False
        if f - w.min() < tol:
            wide = [np.clip(x + s * 0.5 * eye[i], low, high) for i in range(n) for s in (1, -1)]
            trial, w, compass = trial + wide, np.concatenate([w, values(wide)]), True
            count += len(wide)
        i = int(np.argmin(w))
        gain = f - w[i]
        if gain > 0:
            x, f = trial[i], w[i]
        if i >= 8:                                                 # not along the descent: the matrix does not fit
            H = None
        path.append(float(f))
        if report is not None:
            report(k, f, x * steps)
        if compass and gain < tol:
            break
    return x * steps, float(f), dict(evaluations=count, rounds=k, values=path)
