"""Tests of the structure of every chapter folder, so that a chapter cannot bypass the shared code: it holds the six files of the layout, its
figures are saved through core/figures.py (which records the results they were drawn from) and its level scheme is drawn there, its pages
are synchronized through core/pages.py, its checks call core/chapter.py, and its pages carry the generated parameter and optimum tables.
Its number is that of its folder on the first line of its three pages and in CHAPTER of plots.py. The theory, in the folder theory/,
carries no number: its pages are titled Theory, Theory appendix and Theory validation, and each of its part pages Theory: followed by the
name of the part. The chapters from REFINEMENTS on compare several configurations and carry generated tables of their own.
Every chapter holds its text in README.md, one section per topic with its figures, and its appendix and validation beside it. A chapter
with part pages (core.pages.PART_PAGES) holds an overview in README.md and each part of its text on a page of its own. README.md and the
part pages, read in order, show every figure of images/ in the order of their numbers, and VALIDATION.md the figures of the validation;
every relative link of its pages leads to a file. A chapter whose page is split (a folder details/) keeps its appendix, its validation and
its other pages there, and its README.md shows every figure of images/ in order, in at most README_WORDS words with the captions."""
import ast
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.checks import report, finish
from core import places  # noqa: E402
from core.pages import PART_PAGES, THEORY, part_pages

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = ("README.md", "APPENDIX.md", "VALIDATION.md", "run.py", "plots.py", "checks.py")
MOVED = ("APPENDIX.md", "VALIDATION.md")       # the pages that a split chapter keeps in details/
DETAILS = "details"
# the theory (THEORY): its appendix optional, no optimum, and its checks call pages_and_figures; the others call standard (chapter 1) or
# manifold (the chapters on the D1 manifold)
LINK = re.compile(r"\]\(([^)\s]+)\)")
REFINEMENTS = 11                # the first chapter that compares its configurations with chapter 10 (core.chapter.refinement), with tables of its own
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
        # the theory: its README.md shows its key figures, in order, and every figure is shown on one of its pages, where the text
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


def merged_problems(folder):
    """the problems of a chapter whose text stands in README.md, or in README.md and its part pages: a figure of images/ that these pages
    do not show, or show out of order when read in order, a figure of the validation that VALIDATION.md does not show, and a relative link
    of its pages that leads to no file"""
    p = []
    number = lambda name: int(re.match(r"fig(\d+)", name).group(1))
    images = os.listdir(os.path.join(folder, "images"))
    figures = sorted((f[:-4] for f in images if re.match(r"fig\d+.*\.png$", f)), key=number)
    main = ["README.md"] + part_pages(folder)
    pages = main + [f for f in ("APPENDIX.md", "VALIDATION.md") if os.path.exists(os.path.join(folder, f))]
    text = {f: open(os.path.join(folder, f), encoding="utf-8").read() for f in pages}
    reading = "README.md with its part pages" if main[1:] else "README.md"
    shown = [m.group(1) for f in main for m in re.finditer(r"!\[[^\]]*\]\(images/(fig\d+[^)]*)\.png\)", text[f])]
    p += ["%s does not show %s" % (reading, name) for name in figures if name not in shown]
    if [name for name in shown if name in figures] != figures:
        p.append("%s shows the figures out of order: %s" % (reading, ", ".join(shown)))
    for name in sorted(f[:-4] for f in images if re.match(r"figV\d+.*\.png$", f)):
        if "images/%s.png" % name not in text.get("VALIDATION.md", ""):
            p.append("VALIDATION.md does not show %s" % name)
    for page in pages:
        for target in LINK.findall(re.sub(r"```.*?```", "", text[page], flags=re.S)):
            path = target.split("#")[0]
            if path and "://" not in path and not os.path.exists(os.path.join(folder, path)):
                p.append("%s links to %s, which does not exist" % (page, target))
    return p


HEADINGS = {"README.md": r"# (\d+)\. ", "APPENDIX.md": r"# Appendix (\d+)\. ", "VALIDATION.md": r"# Chapter (\d+) validation"}
THEORY_HEADINGS = {"README.md": "# Theory\n", "APPENDIX.md": "# Theory appendix\n", "VALIDATION.md": "# Theory validation\n"}


def numbering_problems(folder):
    """the places that carry the number of a chapter and disagree with its folder NN_name: the first line of each of its three pages, and
    CHAPTER in plots.py, which numbers its figures. A chapter copied from another keeps all of them, and no other check sees it. PREVIOUS in
    run.py names the chapter whose optimum it starts from, which need not be chapter NN - 1, so it is not checked here"""
    number = int(os.path.basename(folder)[:2])
    p = []
    for page, pattern in HEADINGS.items():
        if os.path.exists(os.path.join(folder, page)):
            with open(os.path.join(folder, page), encoding="utf-8") as f:
                m = re.match(pattern, f.readline())
            if not m or int(m.group(1)) != number:
                p.append("the first line of %s does not carry the number %d" % (page, number))
    if os.path.exists(os.path.join(folder, "plots.py")):
        with open(os.path.join(folder, "plots.py"), encoding="utf-8") as f:
            m = re.search(r"^CHAPTER = (\d+)\s*$", f.read(), re.M)
        if m and int(m.group(1)) != number:
            p.append("plots.py gives CHAPTER = %s for chapter %d" % (m.group(1), number))
    return p


def theory_title_problems(folder):
    """the first lines of the pages of the theory that do not name it: Theory, Theory appendix, Theory validation, and Theory: followed
    by the name of the part on each part page"""
    p = []
    first = lambda page: open(os.path.join(folder, page), encoding="utf-8").readline()
    for page, line in THEORY_HEADINGS.items():
        if os.path.exists(os.path.join(folder, page)) and first(page) != line:
            p.append("the first line of %s is not %r" % (page, line.strip()))
    p += ["the first line of %s does not open with '# Theory: '" % page for page in part_pages(folder)
          if not first(page).startswith("# Theory: ")]
    return p


def problems(folder):
    theory = os.path.basename(folder) == THEORY
    refinement = os.path.basename(folder)[:2].isdigit() and int(os.path.basename(folder)[:2]) >= REFINEMENTS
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
    required = {"chapter.pages_and_figures"} if theory else {"chapter.refinement"} if refinement else \
        {"chapter.standard", "chapter.manifold", "chapter.trajectories"}
    called = calls(os.path.join(folder, "checks.py")) if "checks.py" not in missing else set()
    if "checks.py" not in missing:
        with open(os.path.join(folder, "checks.py"), encoding="utf-8") as f:
            if '"plots.py"), "check"' in f.read():                 # a chapter on another atom checks its pages in a process of its own
                called |= calls(os.path.join(folder, "plots.py"))
    if "checks.py" not in missing and not required & called:
        p.append("checks.py does not call core.%s" % " or core.".join(sorted(required)))
    if "README.md" not in missing and not theory and not refinement:
        pages = ["README.md"] + ([os.path.join(DETAILS, f) for f in os.listdir(os.path.join(folder, DETAILS)) if f.endswith(".md")] if split else [])
        text = ""
        for page in pages:
            with open(os.path.join(folder, page), encoding="utf-8") as f:
                text += f.read()
        p += ["%s the generated %s table" % ("the pages lack" if split else "README.md lacks", b) for b in ("parameters", "optimum")
              if "<!-- begin %s -->" % b not in text]
    if os.path.basename(folder)[:2].isdigit():
        p += numbering_problems(folder)
    elif theory:
        p += theory_title_problems(folder)
    if split and "README.md" not in missing:
        p += split_problems(folder)
    elif "README.md" not in missing and os.path.isdir(os.path.join(folder, "images")):
        p += merged_problems(folder)
    return p


# the test itself refuses a folder that bypasses the shared code
plant = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_plant_chapter")
os.makedirs(plant, exist_ok=True)
for name in FILES:
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write({"plots.py": "import matplotlib\nfig.savefig('x.png')\n", "checks.py": "print(1)\n"}.get(name, "# page\n"))
with open(os.path.join(plant, "model.py"), "w", encoding="utf-8", newline="\n") as f:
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
    open(os.path.join(plant, "images", name + ".png"), "w", encoding="utf-8", newline="\n").close()
tables = "<!-- begin parameters -->\n\n<!-- end parameters -->\n<!-- begin optimum -->\n\n<!-- end optimum -->\n"
for name, text in {"README.md": "![a](images/fig2_map.png)\n![b](images/fig1_scheme.png)\n[c](details/MISSING.md)\n" + "word " * README_WORDS,
                   "APPENDIX.md": "# page\n", os.path.join(DETAILS, "APPENDIX.md"): "# page\n", os.path.join(DETAILS, "VALIDATION.md"): "# page\n",
                   os.path.join(DETAILS, "MODEL.md"): tables + "[d](../README.md)\n", "run.py": "\n", "plots.py": "pages.sync_all(HERE, c)\n",
                   "checks.py": "chapter.manifold(HERE, P, c)\n"}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
found = problems(plant)
shutil.rmtree(plant)
report("the structure test refuses a split page that is too long, hides a figure, shows two out of order, keeps its appendix outside "
       "details/ and links to a missing page", len(found) == 5, "; ".join(found))

# and a chapter whose text stands in README.md that hides a figure, shows two out of order, hides a figure of its validation and links to a
# missing page
plant = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_plant_merged")
os.makedirs(os.path.join(plant, "images"), exist_ok=True)
for name in ("fig1_scheme", "fig2_map", "fig3_optimum", "figV1_truncation"):
    open(os.path.join(plant, "images", name + ".png"), "w", encoding="utf-8", newline="\n").close()
for name, text in {"README.md": tables + "![a](images/fig2_map.png)\n![b](images/fig1_scheme.png)\n[c](MISSING.md)\n", "APPENDIX.md": "# page\n",
                   "VALIDATION.md": "# page\n", "run.py": "\n", "plots.py": "pages.sync_all(HERE, c)\n",
                   "checks.py": "chapter.manifold(HERE, P, c)\n"}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
found = problems(plant)
shutil.rmtree(plant)
report("the structure test refuses a chapter page that hides a figure, shows two out of order, hides a figure of its validation and links to "
       "a missing page", len(found) == 4, "; ".join(found))

# and a chapter with part pages whose overview shows no figure, whose parts show two figures out of order and hide a third, whose validation
# hides its figure and whose part links to a missing page; the same chapter passes with its figures in order across its pages
plant = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_plant_parts", THEORY)
os.makedirs(os.path.join(plant, "images"), exist_ok=True)
for name in ("fig1_scheme", "fig2_map", "fig3_optimum", "figV1_truncation"):
    open(os.path.join(plant, "images", name + ".png"), "w", encoding="utf-8", newline="\n").close()
first, second = PART_PAGES[THEORY][:2]
for name, text in {"README.md": "# Theory\n", first: "![a](images/fig2_map.png)\n[c](MISSING.md)\n", second: "![b](images/fig1_scheme.png)\n",
                   "VALIDATION.md": "# page\n"}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
found = merged_problems(plant)
for name, text in {first: "![a](images/fig1_scheme.png)\n", second: "![b](images/fig2_map.png)\n![c](images/fig3_optimum.png)\n",
                   "VALIDATION.md": "![d](images/figV1_truncation.png)\n"}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
ordered = merged_problems(plant)
shutil.rmtree(os.path.dirname(plant))
report("the structure test refuses a chapter with part pages that shows two figures out of order across its pages, hides a figure, hides a "
       "figure of its validation and links to a missing page, and accepts its figures in order across the pages",
       len(found) == 4 and not ordered, "; ".join(found + ordered))

# and a chapter copied from chapter 10 into a folder 11_ that keeps the number 10 on its three pages and in CHAPTER
plant = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_plant_numbering", "11_copy")
os.makedirs(plant, exist_ok=True)
for name, text in {"README.md": "# 10. Quantum trajectories\n", "APPENDIX.md": "# Appendix 10. Quantum trajectories\n",
                   "VALIDATION.md": "# Chapter 10 validation\n", "plots.py": "CHAPTER = 10\n",
                   "run.py": 'PREVIOUS = os.path.join(os.path.dirname(HERE), "09_radial_motion", "results")\n'}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
found = numbering_problems(plant)
for name, text in {"README.md": "# 11. Two tones\n", "APPENDIX.md": "# Appendix 11. Two tones\n", "VALIDATION.md": "# Chapter 11 validation\n",
                   "plots.py": "CHAPTER = 11\n", "run.py": 'PREVIOUS = os.path.join(os.path.dirname(HERE), "10_trajectories", "results")\n'}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
renumbered = numbering_problems(plant)
shutil.rmtree(os.path.dirname(plant))
report("the structure test refuses a copied chapter that keeps the number of its source on its three pages and in CHAPTER, and accepts "
       "it renumbered", len(found) == 4 and not renumbered, "; ".join(found + renumbered))

# and a theory whose pages keep a chapter number in their titles, and the same theory titled as the theory
plant = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_plant_titles", THEORY)
os.makedirs(plant, exist_ok=True)
first = PART_PAGES[THEORY][0]
for name, text in {"README.md": "# 0. EIT cooling theory\n", "APPENDIX.md": "# Appendix 0. EIT cooling theory\n",
                   "VALIDATION.md": "# Chapter 0 validation\n", first: "# Motivation\n"}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
found = theory_title_problems(plant)
for name, text in {**THEORY_HEADINGS, first: "# Theory: Motivation\n"}.items():
    with open(os.path.join(plant, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
titled = theory_title_problems(plant)
shutil.rmtree(os.path.dirname(plant))
report("the structure test refuses a theory whose pages keep the number 0 in their titles, and accepts them titled as the theory",
       len(found) == 4 and not titled, "; ".join(found + titled))

for chapter in [THEORY] + places.numbered(ROOT):
    found = problems(places.folder(ROOT, chapter))
    report("%s uses the shared code and the layout" % chapter, not found, "; ".join(found))

# the value of a chapter on the map of the chapters (images/chapters.png): the stage headline of its run.py gives the stored one again, so that no value stays behind when the results move, and the page of the chapter states it
AGAIN = """import json, os, sys
sys.path[:0] = [os.getcwd(), os.path.dirname(os.path.dirname(os.getcwd()))]
import run                                                          # first, since it may set the isotope before core reads config.py
from core import optimize as O
O.save = lambda folder, name, data: print("HEADLINE" + json.dumps(data)) if name == "headline.json" else None
run.headline()"""


def headline_problems(chapter):
    """the problems of results/headline.json of a chapter, or None where the chapter has none"""
    from core import overview
    folder = places.folder(ROOT, chapter)
    path = os.path.join(folder, "results", "headline.json")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        q = json.load(f)
    found = []
    with open(os.path.join(folder, "run.py"), encoding="utf-8") as f:
        stage = "headline=headline" in f.read()
    if stage:
        r = subprocess.run([sys.executable, "-c", AGAIN], cwd=folder, capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONIOENCODING="utf-8"))
        line = next((s for s in r.stdout.splitlines() if s.startswith("HEADLINE")), None)
        if line is None:
            found.append("the stage headline fails: " + (r.stderr.strip().splitlines() or ["no output"])[-1])
        else:
            new = json.loads(line[len("HEADLINE"):])
            same = lambda a, b: abs(a - b) <= 1e-9 * max(abs(a), abs(b)) if isinstance(a, float) and isinstance(b, (int, float)) else a == b
            old = sorted(k for k in set(new) | set(q) if k not in new or k not in q or not same(new[k], q[k]))
            found += ["%s: %s is stored and %s follows from the results" % (k, q.get(k), new.get(k)) for k in old if not isinstance(q.get(k), dict)][:2]
    with open(os.path.join(folder, "README.md"), encoding="utf-8") as f:
        page = re.sub(r"<!--.*?-->", "", f.read())
    printed = " ".join(words for _, words in overview.on_map(chapter, q))
    number = re.search(r"\d[\d.]*(?: × 10[⁻⁰¹²³⁴-⁹]+)?", printed.replace("⟨n⟩ = ", ""))
    n = 100 * q.get("n_10ms", q.get("n_window", 0.0))
    forms = [number.group(0).rstrip(".")] + ["(%.*f ±" % (k, n) for k in (1, 2)] if number else []          # the second form is that of (4.7 ± 0.1) × 10⁻²
    if number and "error" not in printed and "µK" not in printed and not any(s in page for s in forms):
        found.append("the map prints %r, which the page does not state" % printed)
    return found


def threaded(text):
    """whether a program loads numpy without one BLAS thread set before it. Many threads are slower for the small matrices of the study, above all beside other work"""
    loads = [at for at in (text.find("\nimport numpy"), text.find("\nfrom core")) if at >= 0]
    return bool(loads) and not 0 <= text.find('"VECLIB_MAXIMUM_THREADS"') < min(loads)


programs = [os.path.join(folder, name) for folder in [os.path.join(ROOT, "theory")] + [os.path.join(ROOT, "chapters", c) for c in places.numbered(ROOT)] for name in ("run.py", "plots.py", "checks.py")]
programs += [os.path.join(ROOT, d, name) for d in ("core", "tools") for name in sorted(os.listdir(os.path.join(ROOT, d))) if name.endswith(".py") and (d == "tools" or "test_" in name)]
late = []
for path in filter(os.path.exists, programs):
    with open(path, encoding="utf-8") as f:
        late += [os.path.relpath(path, ROOT)] if threaded(f.read()) else []
report("a program that loads numpy before it sets one BLAS thread is found", threaded("import os\nimport numpy as np\n") and not threaded('os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")\nimport numpy as np\n'))
report("every program of the chapters, the tests and the tools sets one BLAS thread before numpy loads", not late, ", ".join(late))

with ThreadPoolExecutor(6) as side_by_side:
    chapters = [c for c in places.numbered(ROOT) if int(c[:2]) > 10]
    for chapter, found in zip(chapters, side_by_side.map(headline_problems, chapters)):
        if found is not None:
            report("the value of %s on the map follows from its results and stands on its page" % chapter, not found, "; ".join(found))
finish()
