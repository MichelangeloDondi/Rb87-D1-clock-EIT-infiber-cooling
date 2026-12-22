"""Slow values kept between runs. kept() stores the value of a function of simple arguments in the temporary folder of the computer and reads it back in any later
process. The name of the file holds the arguments, the sources that fix the value and the values of config.py in use, so that a change of any of them computes the
value again. unit() keeps the parts of a stage of a chapter in a folder of the chapter, each with its inputs, so that a stopped stage resumes and a part whose inputs
have changed is computed again."""
import functools
import hashlib
import json
import os
import pickle
import tempfile

import config

HERE = os.path.dirname(os.path.abspath(__file__))


def settings():
    """the values of config.py in use, as text"""
    return repr(sorted((k, v) for k, v in vars(config).items() if k.isupper()))


def unit(folder, name, inputs, compute):
    """the value of compute(), read from folder/name.json when that file holds the same inputs (any value that json writes) and the same config.py, or computed and
    written there. A file with other inputs is set aside as name.old.json"""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name + ".json")
    key = hashlib.sha256((json.dumps(inputs, sort_keys=True) + settings()).encode()).hexdigest()
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            q = json.load(fh)
        if isinstance(q, dict) and q.get("inputs") == key:
            return q["value"]
        os.replace(path, os.path.join(folder, name + ".old.json"))
        print("%s: other inputs than those of the stored part, which is now %s.old.json" % (name, name), flush=True)
    value = compute()
    with open(path + ".tmp", "w", encoding="utf-8", newline="\n") as fh:
        json.dump(dict(inputs=key, value=value), fh)
    os.replace(path + ".tmp", path)
    return value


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
