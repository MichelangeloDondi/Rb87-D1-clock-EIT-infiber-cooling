"""Test of the programs at the top of the repository (docs/TESTING.md): minimal.py gives the stationary <n> of chapter 1, simulate.py gives <n> of chapter 14 with few atoms and prints the
tones of its light and what the laboratory sets, experiment.py cools one run of atoms and counts them, sources.py finds the number of its example, and docs/sources.json, which it reads, holds every computed number of the pages with a file and a command that exist."""
import ast
import builtins
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import re
import subprocess
import symtable
import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import optimize as O                                          # noqa: E402
from core.checks import report, finish                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# inputs outside the ranges of core/inputs.py: the program ends with one line that names the range, without a traceback and before any computation
ODD = (("simulate.py", "--purity", "-5"), ("simulate.py", "--purity", "abc"), ("simulate.py", "--returned", "2"), ("simulate.py", "--returned", "0"), ("simulate.py", "--atoms", "0"), ("simulate.py", "--atoms", "2.5"),
       ("simulate.py", "--start", "0", "30"), ("simulate.py", "--power", "nan"), ("simulate.py", "--without", "5"), ("simulate.py", "--settings", "[1, 2"), ("simulate.py", "--settings", "[1, 2]"), ("simulate.py", "--aom", "100", "60", "--optimize"),
       ("simulate.py", "--second-mode", "30"), ("simulate.py", "--second-mode", "1", "--elsewhere"), ("simulate.py", "--field", "3"), ("experiment.py", "--atoms", "10"), ("experiment.py", "--heating", "-1"), ("experiment.py", "--purity", "12"))


def refused(options):
    """the last line that a program writes for such an input, or the reason why it did not refuse it"""
    r = subprocess.run([sys.executable, os.path.join(ROOT, options[0]), *options[1:]], capture_output=True, encoding="utf-8", errors="replace", cwd=ROOT, timeout=60)
    last = (r.stderr.strip().splitlines() or [""])[-1]
    return last if r.returncode == 2 and "error:" in last and "Traceback" not in r.stderr else "NOT REFUSED: exit %d, %s" % (r.returncode, last[:120])


def said(program, *options):
    r = subprocess.run([sys.executable, os.path.join(ROOT, program), *options], capture_output=True, encoding="utf-8", errors="replace", cwd=ROOT)
    return r.stdout if r.returncode == 0 else r.stderr[-600:]


def inner(path):
    """the stages of a run.py that a run of every stage would start by mistake: those whose function needs arguments or reads the environment of a process that another stage starts, and that INNER does not name"""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    tree = ast.parse(text)
    held = {t.id: n.value for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
    functions, stages = {n.name: n for n in tree.body if isinstance(n, ast.FunctionDef)}, held.get("STAGES")
    if not isinstance(stages, ast.Call) or "list(STAGES)" not in text and "*STAGES" not in text and "in STAGES if" not in text and "or STAGES" not in text:
        return []
    named = {e.value for e in getattr(held.get("INNER"), "elts", ())}
    reads = lambda f: any(isinstance(n, ast.Subscript) and isinstance(n.ctx, ast.Load) and ast.unparse(n.value) == "os.environ" or isinstance(n, ast.Call) and ast.unparse(n.func) == "lattices.case" for n in ast.walk(f))
    wrong = []
    for k in stages.keywords:
        f = functions.get(k.value.id) if isinstance(k.value, ast.Name) else None
        if f and k.arg not in named and (len(f.args.args) > len(f.args.defaults) or reads(f)):
            wrong.append(k.arg)
    every = {k.arg for k in stages.keywords}                         # and those that another stage names in the command of a process of its own
    commands = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and ast.unparse(n.func) in ("subprocess.run", "subprocess.Popen") and n.args]
    return wrong + sorted({e.value for n in commands for e in ast.walk(n.args[0]) if isinstance(e, ast.Constant) and e.value in every} - named - set(wrong))


def undefined(path):
    """the names that the functions of a program read and that neither the program nor Python defines, as after a constant has been taken out"""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    table, missing = symtable.symtable(text, path, "exec"), set()
    known = {s.get_name() for s in table.get_symbols() if s.is_assigned() or s.is_imported() or s.is_namespace()} | set(dir(builtins)) | {"__file__", "__doc__", "__name__"}
    tables = [table]
    for q in tables:
        tables += q.get_children()
        known |= {s.get_name() for s in q.get_symbols() if s.is_declared_global() and s.is_assigned()}
    for q in tables:
        own = lambda s: q is not table and (s.is_parameter() or s.is_assigned()) and not s.is_declared_global()          # symtable takes the names of a function that is called top for global ones
        missing |= {s.get_name() for s in q.get_symbols() if s.is_referenced() and (s.is_global() or q is table) and not own(s) and s.get_name() not in known}
    return sorted(missing) if "import *" not in text else []


def defined_twice(path):
    """the names that a program assigns or defines twice at its top level. The later one takes the place of the first in every stage, also in those written before it"""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    seen, twice = set(), []
    for node in tree.body:
        names = [n.id for target in node.targets for n in ast.walk(target) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)] if isinstance(node, ast.Assign) else [node.name] if isinstance(node, (ast.FunctionDef, ast.ClassDef)) else []
        twice += [n for n in names if n in seen and n != "_"]
        seen |= set(names)
    return twice


clash, gone = {}, {}
for folder, _, files in os.walk(ROOT):
    here = os.path.relpath(folder, ROOT).split(os.sep)
    if here[0] in (".", "core", "tools", "chapters", "theory") and not any(q.startswith(".") and q != "." or q in ("units", "__pycache__") for q in here):
        clash.update({os.path.relpath(os.path.join(folder, f), ROOT): q for f in files if f.endswith(".py") and not f.startswith("test_") and f != "checks.py" for q in [defined_twice(os.path.join(folder, f))] if q})
        gone.update({os.path.relpath(os.path.join(folder, f), ROOT): q for f in files if f.endswith(".py") for q in [undefined(os.path.join(folder, f))] if q})
report("every name that a program reads is defined", not gone, "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in gone.items()))
report("no program defines a name twice", not clash, "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in clash.items()))
with ThreadPoolExecutor(6) as side_by_side:
    for options, last in zip(ODD, side_by_side.map(refused, ODD)):
        report("%s refuses this input in one line" % " ".join(options), not last.startswith("NOT REFUSED"), last)
found = {c: inner(os.path.join(ROOT, "chapters", c, "run.py")) for c in sorted(os.listdir(os.path.join(ROOT, "chapters"))) if os.path.exists(os.path.join(ROOT, "chapters", c, "run.py"))}
report("python run.py without a stage starts no stage that another one calls", not any(found.values()), "%d chapters" % len(found) if not any(found.values()) else str({c: v for c, v in found.items() if v}))


def unlisted(path):
    """the stages of a run.py that its docstring, which --help prints, does not name. INNER holds those that only another stage starts"""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    tree = ast.parse(text)
    held = {t.id: n.value for n in tree.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
    stages = held.get("STAGES")
    names = [k.arg.rstrip("_") for k in stages.keywords if k.arg] if isinstance(stages, ast.Call) else []
    named = {e.value for e in getattr(held.get("INNER"), "elts", ())}
    return [n for n in names if n not in named and re.search(r"\b%s\b" % n, ast.get_docstring(tree)) is None]


bare = {c: q for c in found for q in [unlisted(os.path.join(ROOT, "chapters", c, "run.py"))] if q}
report("the docstring of every run.py names each of its stages", not bare, str(bare) if bare else "%d chapters" % len(found))
silent = [c for c in found if 'if sys.argv[1:] in (["-h"], ["--help"]):' not in open(os.path.join(ROOT, "chapters", c, "run.py"), encoding="utf-8").read()]
listed = said(os.path.join("chapters", "02_lattice_motion", "run.py"), "--help")
report("python run.py --help prints the stages of a chapter and computes nothing", not silent and "python run.py" in listed and "done in" not in listed, ", ".join(silent) or "%d chapters" % len(found))

text = said("minimal.py")
found = re.search(r"stationary <n> = (\S+), and (\S+) from the code of the study", text)
report("minimal.py gives the stationary <n> of chapter 1", bool(found) and abs(float(found.group(1)) / float(found.group(2)) - 1) < 2e-3, found.group(0) if found else text)

row = next(r for r in O.load(os.path.join(ROOT, "chapters", "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 stretched, EOM" and r["extinction_dB"] is None)
text = said("simulate.py", "--pair", "stretched", "--atoms", "56", "--processes", "4")
found = re.search(r"estimate +<n> = (\S+).*?cloud +<n> = (\S+) \+- (\S+) from", text, re.S)
near = found and abs(float(found.group(2)) - row["n_window"]) < 5 * float(found.group(3)) and abs(float(found.group(1)) / row["estimate"] - 1) < 0.02 if "estimate" in row else \
    found and abs(float(found.group(2)) - row["n_window"]) < 5 * float(found.group(3))
report("simulate.py gives <n> of the stretched pair of chapter 14 with 56 atoms", bool(near), "%s +- %s against %.4f" % (found.group(2), found.group(3), row["n_window"]) if found else text)

one = O.load(os.path.join(ROOT, "chapters", "24_tolerances", "results"), "single.json")["clouds"]["87 D2 clock, EOM"]["ideal"]["estimate"]
text = said("simulate.py", "--second-mode", "1", "--atoms", "56", "--processes", "4")
found = re.search(r"estimate +<n> = (\S+).*?cloud +<n> = (\S+) \+- (\S+) from", text, re.S)
report("simulate.py puts a percent of the light in LP02, which raises <n> of the light for one mode", bool(found) and 1.1 < float(found.group(1)) / one < 2.0 and float(found.group(2)) < 0.06, "estimate %s, cloud %s +- %s, and an estimate of %.3f in one mode" % (*found.groups(), one) if found else text)

text = said("simulate.py", "--tones")
tones = re.findall(r"^(\S.*?) +([+-][\d.]+) +([\d.e+-]+) +sigma[+-] +(?:forward|backward)$", text, re.M)
report("simulate.py prints the tones of its light", len(tones) >= 5, ", ".join(t[0].strip() for t in tones) or text)
drives = re.findall(r"(first|second) drive of the EOM +([\d.]+) MHz, modulation index ([\d.]+)", text)
report("simulate.py prints what the laboratory sets", len(drives) == 2 and all(6000 < float(f) < 7700 and 0 < float(b) < 1 for _, f, b in drives), ", ".join("%s drive %s MHz, index %s" % d for d in drives) or text)

text = said("experiment.py", "--atoms", "96", "--processes", "4")
found = re.search(r"cooling +<n> = (\S+) \+- (\S+) after 10 ms.*?analysis +<n> = (\S+) \+- (\S+) at the end", text, re.S)
n, error, read, read_error = map(float, found.groups()) if found else (1.0,) * 4
report("experiment.py cools 96 atoms and reads <n> from their counts", bool(found) and n < 0.3 and abs(read - n) < max(0.15, 5 * (read_error ** 2 + error ** 2) ** 0.5), "<n> = %.2g +- %.1g, from the counts %.2g +- %.1g" % (n, error, read, read_error) if found else text)

import sources as trace                                                 # noqa: E402
with open(trace.LIST, encoding="utf-8") as f:
    sources = json.load(f)
with open(os.path.join(ROOT, "docs", "TESTING.md"), encoding="utf-8") as f:
    page, number = re.search(r"python sources\.py (\S+) (\S+)\n", f.read()).groups()
text = said("sources.py", page, number)
report("the example of sources.py in docs/TESTING.md finds its number", ">%s<" % number in text, text.strip().split("\n")[0][-70:])
missing = ["%s: %s" % (page, name) for page in sources for name in trace.marked(page) if name not in sources[page]]
report("docs/sources.json holds every computed number of its pages (python sources.py --build adds them)", not missing, "%d numbers on %d pages" % (sum(map(len, sources.values())), len(sources)) if not missing
       else ", ".join(missing[:8]))
files = sorted({path for names in sources.values() for paths in names.values() for path in paths})
lost = [path for path in files if not os.path.exists(os.path.join(ROOT, path)) or not trace.command(path)[1]]
report("every file of docs/sources.json exists and has a command that computes it", not lost, "%d files" % len(files) if not lost else ", ".join(lost[:8]))
finish()
