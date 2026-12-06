"""Tests of the structure of every chapter folder, so that a chapter cannot bypass the shared code: it holds the six files of the layout, its
figures are saved through core/figures.py (which records the results they were drawn from) and its level scheme is drawn there, its pages
are synchronized through core/pages.py, its checks call core/chapter.py, and its page carries the generated parameter and optimum tables."""
import ast
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.checks import report, finish

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ("README.md", "APPENDIX.md", "VALIDATION.md", "run.py", "plots.py", "checks.py")
THEORY = "00_theory"            # the theory chapter: no appendix, no optimum, and its checks call pages_and_figures; the others call
                                # standard (chapter 1) or manifold (the chapters on the D1 manifold)


def calls(path):
    """the dotted names of every function called in a Python file, as 'module.function' or 'function'"""
    with open(path, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name):
                out.add("%s.%s" % (fn.value.id, fn.attr))
            elif isinstance(fn, ast.Name):
                out.add(fn.id)
    return out


def problems(folder):
    theory = os.path.basename(folder) == THEORY
    files = [f for f in FILES if not (theory and f == "APPENDIX.md")]
    p = []
    missing = [f for f in files if not os.path.exists(os.path.join(folder, f))]
    p += ["missing %s" % f for f in missing]
    extra = [f for f in os.listdir(folder) if f.endswith(".py") and f not in files]
    p += ["%s is not part of the layout; models belong in core/" % f for f in extra]
    if "plots.py" not in missing:
        c = calls(os.path.join(folder, "plots.py"))
        p += ["plots.py saves a figure with %s instead of core.figures.save" % s for s in c & {"style.save", "LS.save", "savefig", "fig.savefig"}]
        p += ["plots.py draws a level scheme with %s instead of core.figures, which composes every scheme through core.level_scheme.figure"
              % s for s in c & {"LS.draw", "LS.table", "LS.legend", "LS.zoom", "LS.figure"}]
        if "pages.sync_all" not in c:
            p.append("plots.py does not synchronize its pages through core.pages.sync_all")
    required = {"chapter.pages_and_figures"} if theory else {"chapter.standard", "chapter.manifold", "chapter.trajectories"}
    if "checks.py" not in missing and not required & calls(os.path.join(folder, "checks.py")):
        p.append("checks.py does not call core.%s" % " or core.".join(sorted(required)))
    if "README.md" not in missing and not theory:
        with open(os.path.join(folder, "README.md"), encoding="utf-8") as f:
            text = f.read()
        p += ["README.md lacks the generated %s table" % b for b in ("parameters", "optimum") if "<!-- begin %s -->" % b not in text]
    return p


# the test itself refuses a folder that bypasses the shared code
plant = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_plant_chapter")
os.makedirs(plant, exist_ok=True)
for name in FILES:
    with open(os.path.join(plant, name), "w") as f:
        f.write({"plots.py": "import matplotlib\nfig.savefig('x.png')\n", "checks.py": "print(1)\n"}.get(name, "# page\n"))
with open(os.path.join(plant, "model.py"), "w") as f:
    f.write("\n")
found = problems(plant)
for name in os.listdir(plant):
    os.remove(os.path.join(plant, name))
os.rmdir(plant)
report("the structure test refuses a chapter with its own model, its own figure saving, unsynchronized pages and no standard checks",
       len(found) == 6, "; ".join(found))

for chapter in sorted(d for d in os.listdir(ROOT) if d[:2].isdigit() and os.path.isdir(os.path.join(ROOT, d))):
    found = problems(os.path.join(ROOT, chapter))
    report("%s uses the shared code and the layout" % chapter, not found, "; ".join(found))
finish()
