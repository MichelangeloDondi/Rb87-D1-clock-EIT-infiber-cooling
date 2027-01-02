"""Slow values kept between runs. kept() stores the value of a function of simple arguments in the temporary folder of the computer and reads it back in any later
process. The name of the file holds the arguments, the sources that fix the value and the values of config.py in use, so that a change of any of them computes the
value again. unit() keeps the parts of a stage of a chapter in a folder of the chapter, each with its inputs and with the constants of the chapter that its computation
reads, so that a stopped stage resumes and a part is computed again when one of them has changed."""
import functools
import hashlib
import json
import os
import pickle
import tempfile
import types

import config

HERE = os.path.dirname(os.path.abspath(__file__))


def settings():
    """the values of config.py in use, as text. The polarization of the lattice enters where it is not linear"""
    return repr(sorted((k, v) for k, v in vars(config).items() if k.isupper() and not (k == "LATTICE_CIRCULAR" and v == 0)))


READ, MISSING = "KEEP_READ", 3                                     # the variable of a process that reads stored parts alone, and its exit code when one is missing


def rounded(v):
    """a value that json writes, with every number to nine digits: processors of different kinds differ in the last ones"""
    if isinstance(v, float):
        return float("%.9g" % v) + 0.0
    if isinstance(v, dict):
        return {k: rounded(q) for k, q in v.items()}
    return [rounded(q) for q in v] if isinstance(v, (list, tuple)) else v


APART = ("WORKERS", "PROCESSES", "HERE", "ROOT", "RESULTS", "UNITS", "FILES", "STAGES")          # the ends of the names of constants that no result depends on


def _stable(v, inside=()):
    """a value as text that is the same in every process: a function by its code, an object by its fields, and a value inside of itself by the name of its type"""
    if v is None or isinstance(v, (bool, int, str, bytes)):
        return repr(v)
    if isinstance(v, float):
        return "%.9g" % v
    if isinstance(v, types.ModuleType):
        return v.__name__
    if id(v) in inside:
        return type(v).__name__
    inside = (*inside, id(v))
    if isinstance(v, dict):
        return "{%s}" % ", ".join(sorted("%s: %s" % (_stable(k, inside), _stable(q, inside)) for k, q in v.items()))
    if isinstance(v, (list, tuple, set, frozenset)):
        q = [_stable(q, inside) for q in v]
        return "[%s]" % ", ".join(sorted(q) if isinstance(v, (set, frozenset)) else q)
    if hasattr(v, "tolist"):
        return _stable(v.tolist(), inside)
    if hasattr(v, "__code__"):
        return repr((v.__code__.co_code, v.__code__.co_names, [q for q in v.__code__.co_consts if not hasattr(q, "co_code")]))
    if isinstance(v, type) or not hasattr(v, "__dict__"):
        return getattr(v, "__name__", type(v).__name__)
    return "%s(%s)" % (type(v).__name__, _stable({k: q for k, q in vars(v).items() if not k.startswith("_")}, inside))


def constants(compute):
    """{name: digest of the value} of the constants in capital letters that a function reads from its own module, directly or through the functions and the classes of this module that it calls"""
    while isinstance(compute, functools.partial):                  # its arguments are inputs, which the caller of unit() names
        compute = compute.func
    home, out, seen, todo = compute.__globals__, {}, set(), [compute]
    while todo:
        f = todo.pop()
        if id(f) in seen:
            continue
        seen.add(id(f))
        codes, names = [f.__code__], set()
        while codes:
            c = codes.pop()
            names |= set(c.co_names)
            codes += [q for q in c.co_consts if hasattr(q, "co_code")]
        for cell in f.__closure__ or ():
            try:
                if getattr(cell.cell_contents, "__globals__", None) is home:
                    todo.append(cell.cell_contents)
            except ValueError:                                     # a name that has no value yet
                pass
        for name in names & set(home):
            v = home[name]
            if isinstance(v, types.ModuleType):                    # an imported module is no constant of the chapter
                continue
            if name.isupper() and not name.endswith(APART):
                out[name] = hashlib.sha256(_stable(v).encode()).hexdigest()[:12]
            elif getattr(v, "__globals__", None) is home:
                todo.append(v)
            elif isinstance(v, type) and v.__module__ == home.get("__name__"):
                todo += [q for q in vars(v).values() if getattr(q, "__globals__", None) is home]
    return out


def unit(folder, name, inputs, compute):
    """the value of compute(), read from folder/name.json when that file holds the same inputs (any value that json writes, the numbers to nine digits) and the same config.py, or computed and
    written there. The file also holds the constants of the chapter that compute() reads (constants). A file with other inputs or constants is set aside as name.old.json. A process with READ in its environment computes nothing and
    leaves with the code MISSING where the file does not hold these inputs"""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name + ".json")
    exact, key = (hashlib.sha256((json.dumps(v, sort_keys=True) + settings()).encode()).hexdigest() for v in (inputs, rounded(inputs)))
    now = constants(compute)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            q = json.load(fh)
        same, before = isinstance(q, dict) and q.get("inputs") in (key, exact), q.get("constants") if isinstance(q, dict) else None          # parts stored before hold every digit, or no constants
        changed = sorted(k for k in set(now) | set(before) if now.get(k) != before.get(k)) if before is not None else []
        if same and not changed:
            return q["value"]
        if os.environ.get(READ):
            raise SystemExit(MISSING)
        os.replace(path, os.path.join(folder, name + ".old.json"))
        print("%s: other %s than those of the stored part, which is now %s.old.json" % (name, "values of " + ", ".join(changed) if same else "inputs", name), flush=True)
    if os.environ.get(READ):
        raise SystemExit(MISSING)
    value = compute()
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(dict(inputs=key, constants=now, value=value), fh)
    os.replace(path + ".tmp", path)
    return value


PART = "FARM_PART"                                                 # "2/5": of the jobs of a stage this process computes every fifth one, from the third, and other computers the others


def _stored(args):
    """the stored value of one job, or None where it is missing"""
    function, job = args
    os.environ[READ] = "1"
    try:
        return function(job)
    except SystemExit:
        return None
    finally:
        del os.environ[READ]


def parts(pool, function, jobs):
    """function(job) of every job, each of which it keeps with unit(): with PART in the environment this process computes its part, takes the stored values of the others and stops the run where some are missing"""
    mine, count = (int(v) for v in os.environ.get(PART, "0/1").split("/"))
    own, others, out = list(range(mine, len(jobs), count)), [i for i in range(len(jobs)) if i % count != mine], [None] * len(jobs)
    for i, q in zip(own, pool.imap(function, [jobs[i] for i in own], chunksize=1)):
        out[i] = q
    for i, q in zip(others, pool.imap(_stored, [(function, jobs[i]) for i in others], chunksize=1)):
        out[i] = q
    missing = sum(q is None for q in out)
    if missing:
        print("part %d of %d done, %d of %d jobs belong to other parts and are not stored yet" % (mine, count, missing, len(jobs)), flush=True)
        raise SystemExit(0)
    return out


def kept(*sources):
    """a decorator: the value kept in memory and in a file named by the function, its arguments and the given source files of core/"""
    def wrap(function):
        @functools.lru_cache(maxsize=None)
        def digest():
            h = hashlib.sha256()
            for name in sources:
                with open(os.path.join(HERE, name), "rb") as fh:
                    h.update(fh.read())
            h.update(settings().encode())                               # tools/mode_radius.py sets them
            return h.hexdigest()

        @functools.lru_cache(maxsize=None)
        @functools.wraps(function)
        def call(*args):
            name = hashlib.sha256(repr((function.__module__, function.__qualname__, args, digest())).encode()).hexdigest()[:24]
            path = os.path.join(tempfile.gettempdir(), "eit_%s_%s.pickle" % (function.__name__.strip("_"), name))
            if os.path.exists(path):
                try:
                    with open(path, "rb") as fh:
                        return pickle.load(fh)
                except (EOFError, OSError, pickle.UnpicklingError):
                    pass
            value = function(*args)
            part = "%s.%d" % (path, os.getpid())
            with open(part, "wb") as fh:
                pickle.dump(value, fh)
            try:
                os.replace(part, path)
            except PermissionError:                   # Windows refuses while another process reads the file, which holds the same value
                os.remove(part)
            return value
        return call
    return wrap


SITE_SOURCES = ("motion.py", "trap.py", "cloud.py", "parameters.py", "constants.py", "../config.py")      # what fixes the sites and the start
