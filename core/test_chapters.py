"""Tests of the structure of every chapter folder, so that a chapter cannot bypass the shared code: it holds the six files of the layout, its
figures are saved through core/figures.py (which records the results they were drawn from) and its level scheme is drawn there, its pages
are synchronized through core/pages.py, its checks call core/chapter.py, and its pages carry the generated parameter and optimum tables.
A chapter whose page is split (core.pages, split=True) keeps its appendix, its validation and its other pages in its folder details/, and its
README.md shows every figure of images/ in the order of their numbers, in at most README_WORDS words with the captions; every relative link
of its pages leads to a file."""
import ast
import os
import re
import shutil
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.checks import report, finish

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ("README.md", "APPENDIX.md", "VALIDATION.md", "run.py", "plots.py", "checks.py")
MOVED = ("APPENDIX.md", "VALIDATION.md")       # the pages that a split chapter keeps in details/
DETAILS = "details"
THEORY = "00_theory"            # the theory chapter: no appendix, no optimum, and its checks call pages_and_figures; the others call
                                # standard (chapter 1) or manifold (the chapters on the D1 manifold)
LINK = re.compile(r"\]\(([^)\s]+)\)")
README_WORDS = 700              # the length of the README.md of a split page, captions and tables included


def words(text):
    """the number of words a reader sees on a page: without the markers of the generated parts, the images and the targets of the links,
    and counting only the tokens with a letter or a digit. The bold title that opens the caption of a figure ("Fig. 7.2. Optimization
    maps.") is a label, like the alt text of the image, and is not counted"""
    text = re.sub(r"__Fig\. [^_]*?\.__", "", text)
    text = re.sub(r"<!--.*?-->", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return sum(1 for w in text.split() if re.search(r"\w", w))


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


def split_problems(folder):
    """the problems of a split page: a README.md longer than README_WORDS, a figure of images/ that it does not show, or shows out of order,
    and a relative link of README.md or of a page of details/ that leads to no file"""
    p = []
    with open(os.path.join(folder, "README.md"), encoding="utf-8") as f:
        readme = f.read()
    if words(readme) > README_WORDS:
        p.append("README.md has %d words, more than %d" % (words(readme), README_WORDS))
    number = lambda name: int(re.match(r"fig(\d+)", name).group(1))
    figures = sorted((f[:-4] for f in os.listdir(os.path.join(folder, "images")) if re.match(r"fig\d+.*\.png$", f)), key=number)
    shown = [m.group(1) for m in re.finditer(r"!\[[^\]]*\]\(images/(fig\d+[^)]*)\.png\)", readme)]
    if os.path.basename(folder) == THEORY:
        # the theory chapter: its README.md shows its key figures, in order, and every figure is shown on one of its pages, where the text
        # that explains it stands
        details = "".join(open(os.path.join(folder, DETAILS, f), encoding="utf-8").read()
                          for f in os.listdir(os.path.join(folder, DETAILS)) if f.endswith(".md"))
        elsewhere = {m.group(1) for m in re.finditer(r"!\[[^\]]*\]\(\.\./images/(fig\d+[^)]*)\.png\)", details)}
        p += ["no page shows %s" % name for name in figures if name not in shown and name not in elsewhere]
        if [name for name in figures if name in shown] != [name for name in shown if name in figures]:
            p.append("README.md shows the figures out of order: %s" % ", ".join(shown))
    else:
        p += ["README.md does not show %s" % name for name in figures if name not in shown]
        if [name for name in shown if name in figures] != figures:
            p.append("README.md shows the figures out of order: %s" % ", ".join(shown))
    pages = ["README.md"] + [os.path.join(DETAILS, f) for f in sorted(os.listdir(os.path.join(folder, DETAILS))) if f.endswith(".md")]
    for page in pages:
        with open(os.path.join(folder, page), encoding="utf-8") as f:
            text = re.sub(r"```.*?```", "", f.read(), flags=re.S)
        for target in LINK.findall(text):
            path = target.split("#")[0]
            if path and "://" not in path and not os.path.exists(os.path.join(folder, os.path.dirname(page), path)):
                p.append("%s links to %s, which does not exist" % (page, target))
    return p


def problems(folder):
    theory = os.path.basename(folder) == THEORY
    split = os.path.isdir(os.path.join(folder, DETAILS))
    files = [f for f in FILES if not (theory and f == "APPENDIX.md")]
    p = []
    where = lambda f: os.path.join(DETAILS, f) if split and f in MOVED else f
    missing = [f for f in files if not os.path.exists(os.path.join(folder, where(f)))]
    p += ["missing %s" % where(f) for f in missing]
    if split:
        p += ["%s lies outside %s/" % (f, DETAILS) for f in MOVED if os.path.exists(os.path.join(folder, f))]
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
        pages = ["README.md"] + ([os.path.join(DETAILS, f) for f in os.listdir(os.path.join(folder, DETAILS)) if f.endswith(".md")] if split else [])
        text = ""
        for page in pages:
            with open(os.path.join(folder, page), encoding="utf-8") as f:
                text += f.read()
        p += ["%s the generated %s table" % ("the pages lack" if split else "README.md lacks", b) for b in ("parameters", "optimum")
              if "<!-- begin %s -->" % b not in text]
    if split and "README.md" not in missing:
        p += split_problems(folder)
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

# and a split page that is too long, hides a figure, shows two out of order, keeps its appendix outside details/ and links to a missing page
plant = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_plant_split")
for sub in ("images", DETAILS):
    os.makedirs(os.path.join(plant, sub), exist_ok=True)
for name in ("fig1_scheme", "fig2_map", "fig3_optimum"):
    open(os.path.join(plant, "images", name + ".png"), "w").close()
tables = "<!-- begin parameters -->\n\n<!-- end parameters -->\n<!-- begin optimum -->\n\n<!-- end optimum -->\n"
for name, text in {"README.md": "![a](images/fig2_map.png)\n![b](images/fig1_scheme.png)\n[c](details/MISSING.md)\n" + "word " * README_WORDS,
                   "APPENDIX.md": "# page\n", os.path.join(DETAILS, "APPENDIX.md"): "# page\n", os.path.join(DETAILS, "VALIDATION.md"): "# page\n",
                   os.path.join(DETAILS, "MODEL.md"): tables + "[d](../README.md)\n", "run.py": "\n", "plots.py": "pages.sync_all(HERE, c)\n",
                   "checks.py": "chapter.manifold(HERE, P, c)\n"}.items():
    with open(os.path.join(plant, name), "w") as f:
        f.write(text)
found = problems(plant)
shutil.rmtree(plant)
report("the structure test refuses a split page that is too long, hides a figure, shows two out of order, keeps its appendix outside "
       "details/ and links to a missing page", len(found) == 5, "; ".join(found))

for chapter in sorted(d for d in os.listdir(ROOT) if d[:2].isdigit() and os.path.isdir(os.path.join(ROOT, d))):
    found = problems(os.path.join(ROOT, chapter))
    report("%s uses the shared code and the layout" % chapter, not found, "; ".join(found))
finish()
