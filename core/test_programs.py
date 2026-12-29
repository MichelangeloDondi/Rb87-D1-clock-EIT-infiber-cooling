"""Test of the programs at the top of the repository (docs/TESTING.md): minimal.py gives the stationary <n> of chapter 1, simulate.py gives <n> of chapter 14 with few atoms and prints the
tones of its light and what the laboratory sets, experiment.py cools one run of atoms and counts them, sources.py finds the number of its example, and docs/sources.json, which it reads, holds every computed number of the pages with a file and a command that exist."""
import ast
import json
import os
import re
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import optimize as O                                          # noqa: E402
from core.checks import report, finish                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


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
    return wrong


found = {c: inner(os.path.join(ROOT, "chapters", c, "run.py")) for c in sorted(os.listdir(os.path.join(ROOT, "chapters"))) if os.path.exists(os.path.join(ROOT, "chapters", c, "run.py"))}
report("python run.py without a stage starts no stage that another one calls", not any(found.values()), "%d chapters" % len(found) if not any(found.values()) else str({c: v for c, v in found.items() if v}))

text = said("minimal.py")
found = re.search(r"stationary <n> = (\S+), and (\S+) from the code of the study", text)
report("minimal.py gives the stationary <n> of chapter 1", bool(found) and abs(float(found.group(1)) / float(found.group(2)) - 1) < 2e-3, found.group(0) if found else text)

row = next(r for r in O.load(os.path.join(ROOT, "chapters", "14_polarization", "results"), "equal.json")["rows"] if r["name"] == "D2 stretched, EOM" and r["extinction_dB"] is None)
text = said("simulate.py", "--pair", "stretched", "--atoms", "56", "--processes", "4")
found = re.search(r"estimate +<n> = (\S+).*?cloud +<n> = (\S+) \+- (\S+) from", text, re.S)
near = found and abs(float(found.group(2)) - row["n_window"]) < 5 * float(found.group(3)) and abs(float(found.group(1)) / row["estimate"] - 1) < 0.02 if "estimate" in row else \
    found and abs(float(found.group(2)) - row["n_window"]) < 5 * float(found.group(3))
report("simulate.py gives <n> of the stretched pair of chapter 14 with 56 atoms", bool(near), "%s +- %s against %.4f" % (found.group(2), found.group(3), row["n_window"]) if found else text)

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
