"""Where a number of a page comes from: the file of results that holds it, and the command that computes this file.

    python sources.py docs/RESULTS.md                              every computed number of a page
    python sources.py docs/RESULTS.md 0.016                        those of the page that read 0.016
    python sources.py chapters/14_polarization/README.md 0.0089    a number on the page of a chapter
    python sources.py --build                                      docs/sources.json written again, once a page quotes a new number (a quarter of an hour)
    python sources.py --build pages chapters/14_polarization       the same for the pages of the repository and of one chapter alone

Every computed number of a page stands between two comments in its source, <!--v:NAME-->...<!--/v-->, and core/pages.py writes it there from the files in results/. The list
docs/sources.json holds the files of each number. It is found by a test: the content of every page is generated again with one file changed at random, and the numbers that move
come from this file. A number without a file follows from config.py and the modules of core/ alone."""
import ast
import fnmatch
import importlib.machinery
import importlib.util
import json
import os
import random
import re
import sys
import textwrap
import warnings

ROOT = os.path.dirname(os.path.abspath(__file__))
LIST = os.path.join(ROOT, "docs", "sources.json")
VALUE = re.compile(r"<!--v:(\S+?)-->(.*?)<!--/v-->")
STAGE = re.compile(r"^ +python run\.py ?(\S*) +(results/\S+) *(.*)$")
TOOLS = {"images/worth.json": "tools/worth.py run", "images/estimates.json": "tools/estimates.py", "images/cloud_cases.json": "tools/cloud_cases.py run",
         "images/optics.json": "tools/optics.py --collect", "images/examples.json": "tools/examples.py run",
         "images/apparatus/profiles/10W__3_widths.json": "tools/fiber_figures.py profile 10W__3", "images/apparatus/profiles/6.5W__20_widths.json": "tools/fiber_figures.py profile 6.5W__20"}
# the passes of the test: by what factor at most the numbers of a file move, with how many digits a number of the file counts as computed, and whether the pages write twelve digits. The round
# numbers of a file name the cases, so that they move in the last pass alone. Each pass takes the numbers of the pages that the passes before it left as they are
PASSES = ((1.01, 5, True), (1.25, 5, False), (2.5, 5, False), (2.5, 1, False))
DIGITS = (re.compile(r"(%[-+ #0]*)(\.\*|\.\d+)?([feg])"), re.compile(r"(\{[^{}]*:[^{}.]*)\.\d+([feg]\})"), re.compile(r"^([^.]*)\.\d+([feg])$"))          # the formats of a number in a module: "%.2f" or "%.*f", "{:.2f}" and that of an f-string


def below(path):
    """a path from the top of the repository, with / between the folders, or the path itself where it lies on another drive"""
    try:
        return os.path.relpath(os.path.abspath(path), ROOT).replace(os.sep, "/")
    except ValueError:
        return path


# the command that computes a file ---------------------------------------------------------------------------------------------------------------
def command(path):
    """(the folder in which the command runs, the command, what it computes) of a file of results"""
    if path in TOOLS:
        with open(os.path.join(ROOT, TOOLS[path].split()[0]), encoding="utf-8") as f:
            what = " ".join(f.read().split('"""')[1].split("\n\n")[0].split())
        return "", "python " + TOOLS[path], what
    folder, name = path.split("/results/") if "/results/" in path else (None, None)
    run = os.path.join(ROOT, folder, "run.py") if folder else ""
    if not os.path.exists(run):
        return "", "", ""
    with open(run, encoding="utf-8") as f:
        lines = f.read().split('"""')[1].splitlines()
    found = []
    for k, line in enumerate(lines):
        m = STAGE.match(line)
        if m and fnmatch.fnmatch(name, m.group(2)[8:]):
            more = []
            for after in lines[k + 1:]:
                if not after.startswith(" " * 12) or STAGE.match(after):
                    break
                more.append(after.strip())
            found.append(("python run.py " + m.group(1), " ".join([m.group(3).strip()] + more).strip()))
    return (folder,) + (found[0] if found else ("python run.py", "every file of results/ in this folder"))


# the numbers of the pages, and the test that finds their files -----------------------------------------------------------------------------------
class Loader(importlib.machinery.SourceFileLoader):
    """loads a module of the study for the test. The pages compare their numbers with each other and stop at a contradiction, which a changed file would be: these stops are left out. With twelve
    digits in every format of a number a change of one percent shows in each number that follows from it, and the modules that draw keep their formats"""
    twelve = False

    def get_code(self, name):
        path = self.get_filename(name)
        tree, file = ast.parse(self.get_data(path)), os.path.basename(path)
        if file in ("pages.py", "plots.py"):
            tree = ast.fix_missing_locations(Unstopped().visit(tree))
        for node in ast.walk(tree) if self.twelve and file not in ("figures.py", "level_scheme.py", "overview.py", "style.py") else ():
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                old = lambda m: ("%.0s" if m.group(2) == ".*" else "") + m.group(1) + ".12" + m.group(3)          # %.0s takes the argument of the star and prints nothing
                node.value = DIGITS[1].sub(r"\1.12\2", DIGITS[0].sub(old, node.value))
            elif isinstance(node, ast.FormattedValue) and node.format_spec:
                for part in node.format_spec.values:
                    if isinstance(part, ast.Constant):
                        part.value = DIGITS[2].sub(r"\1.12\2", part.value)
        return compile(tree, path, "exec")


class Unstopped(ast.NodeTransformer):
    def visit_Raise(self, node):
        return ast.Pass()


def finder(folder):
    """the finder of the modules of the study, which loads them through Loader"""
    if os.path.abspath(folder) != ROOT and not below(folder).startswith(("core", "chapters", "theory", "tools")):
        raise ImportError(folder)
    return importlib.machinery.FileFinder(folder, (Loader, [".py"]))


def content(folder):
    """{page: {name: the number as the page writes it}} of the pages that one plots.py writes, or of the pages of the repository for the folder "". The scripts of another folder are
    forgotten first. The modules of core/ stay, with the physics that they have computed"""
    if ROOT not in sys.path:
        sys.path.insert(0, ROOT)
    for name, module in list(sys.modules.items()):
        if below(getattr(module, "__file__", None) or ROOT).startswith(("chapters/", "theory/")):
            del sys.modules[name]
    sys.path[:] = [q for q in sys.path if not below(q or ROOT).startswith(("chapters", "theory"))]
    from core import pages
    if not folder:
        out = {page: values for page, (_, values) in pages.root_content(ROOT).items()}
        return dict(out, **{"docs/DESIGN.md": pages.design_content(ROOT)[1]})
    here = os.path.join(ROOT, folder)
    sys.path.insert(0, here)
    os.chdir(here)
    spec = importlib.util.find_spec("plots")
    plots = importlib.util.module_from_spec(spec)
    sys.modules["plots"] = plots
    spec.loader.exec_module(plots)
    return {folder + "/" + page: values for page, (_, values) in plots.page_content().items()}


def shaken(q, chance, by, digits, only=None, here=True):
    """the data of a file with its numbers of this many digits or more moved, each by its own factor between by^0.4 and by or its inverse. With only, the numbers below the entries of this name alone"""
    if isinstance(q, dict):
        return {k: shaken(v, chance, by, digits, only, here if only is None else k == only or (here and only != "")) for k, v in q.items()}
    if isinstance(q, list):
        return [shaken(v, chance, by, digits, only, here) for v in q]
    computed = isinstance(q, float) and here and len(("%.12g" % abs(q)).split("e")[0].replace(".", "").strip("0")) >= digits
    return q * by ** (chance.uniform(0.4, 1.0) * chance.choice((-1, 1))) if computed else q


def entries(q):
    """the names of the entries of a file that hold a number, directly or in lists"""
    if isinstance(q, dict):
        held = lambda v: isinstance(v, float) or isinstance(v, list) and any(held(w) for w in v)
        return {k for k, v in q.items() if held(v)}.union(*(entries(v) for v in q.values()))
    return set().union(*(entries(v) for v in q)) if isinstance(q, list) else set()


def prepare(twelve):
    """a process of the test, whose modules write twelve digits or those of the pages"""
    warnings.simplefilter("ignore")
    Loader.twelve = twelve
    sys.path_hooks.insert(0, finder)
    sys.path_importer_cache.clear()


def generate(job):
    """the content of a folder with one file shaken (none for the file None), or one kind of its entries, and the files that it reads"""
    folder, target, only, by, digits = job
    real, read, chance = json.load, set(), random.Random(7)

    def load(f, **kw):
        q, path = real(f, **kw), below(getattr(f, "name", ""))
        read.add(path)
        return shaken(q, chance, by, digits, only, only is None) if path == target else q
    json.load = load
    try:
        return job, {page: {k: str(v) for k, v in values.items()} for page, values in content(folder).items()}, sorted(read)
    except Exception as e:                                         # noqa: BLE001, a content that refuses the shaken file is generated again with one kind of its entries shaken at a time
        return job, None, repr(e)
    finally:
        json.load = real


def build(asked=()):
    """docs/sources.json: for every page the files of each of its numbers, or for the pages of the folders asked"""
    from multiprocessing import get_context
    here = os.path.join(ROOT, "chapters")
    folders = ["" if d == "pages" else d for d in asked] or \
        ["", "theory"] + ["chapters/" + d for d in sorted(os.listdir(here)) if re.match(r"\d\d_", d) and os.path.exists(os.path.join(here, d, "plots.py"))]
    known = json.load(open(LIST, encoding="utf-8")) if asked and os.path.exists(LIST) else {}
    out, files = {}, {}
    for by, digits, twelve in PASSES:
        with get_context("spawn").Pool(int(os.environ.get("RUN_WORKERS", "8")), prepare, (twelve,)) as pool:
            still = {}
            for (folder, *_), values, read in pool.imap_unordered(generate, [(folder, None, None, 1.0, 5) for folder in folders]):
                if values is None and not twelve:
                    raise SystemExit("the content of %s fails: %s" % (folder or "the pages of the repository", read))
                if values is None:                                  # a figure of this folder has no space for twelve digits: the next passes test it
                    print("%s keeps its digits: %s" % (folder, read), flush=True)
                    continue
                still[folder], files[folder] = values, [path for path in read if path.endswith(".json") and "manifest" not in path]
                for page in values:
                    out.setdefault(page, {k: [] for k in marked(page)})
            left = {(page, k) for page, names in out.items() for k, paths in names.items() if not paths}
            folders = [folder for folder in folders if folder not in still or any((page, k) in left for page, names in still[folder].items() for k in names)]
            jobs = [(folder, path, None, by, digits) for folder in folders if folder in still for path in files[folder]]
            while jobs:
                again = []
                for k, ((folder, path, only, *_), values, why) in enumerate(pool.imap_unordered(generate, sorted(jobs, key=str), chunksize=4), 1):
                    if k % 200 == 0 or k == len(jobs):
                        print("%d of %d" % (k, len(jobs)), flush=True)
                    if values is None:
                        if only is None:
                            with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                                again += [(folder, path, name, by, digits) for name in sorted(entries(json.load(f)))]
                        continue
                    for page, names in values.items():
                        for name, v in names.items():
                            if (page, name) in left and v != still[folder][page].get(name):
                                out[page][name].append(path)
                jobs = again
    out = {**known, **{page: {k: sorted(set(v)) for k, v in names.items()} for page, names in out.items() if names}}
    with open(LIST, "w", encoding="utf-8", newline="\n") as f:
        json.dump(out, f, indent=0, sort_keys=True)
    numbers = [v for names in out.values() for v in names.values()]
    print("%d numbers on %d pages, %d of them from a file of results" % (len(numbers), len(out), sum(bool(v) for v in numbers)))


def marked(page):
    """the names of the computed numbers of a page, with what the page writes and the words before it"""
    with open(os.path.join(ROOT, page), encoding="utf-8") as f:
        text = f.read()
    out = {}
    for m in VALUE.finditer(text):
        before = VALUE.sub(r"\2", text[max(0, m.start() - 400):m.start()]).split("\n")[-1]
        out.setdefault(m.group(1), (m.group(2), re.sub(r"\[([^\]]*)\]\([^)]*\)|[*_]", r"\1", before)[-70:].lstrip()))
    return out


# --------------------------------------------------------------------------------------------------------------------------------------------------
def loaded(folder, run):
    """the files of results that the stage of a run reads, by the names in its function"""
    stage, path = run.split()[-1].split(":")[0], os.path.join(ROOT, folder, "run.py")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.search(r"^def %s\(.*?(?=^\S)" % re.escape(stage), text, re.S | re.M)
    return sorted(set(re.findall(r'"(\w+\.json)"', m.group(0))) - {stage + ".json"}) if m else []


def show(page, asked):
    page = below(page)
    with open(LIST, encoding="utf-8") as f:
        sources = json.load(f)
    if page not in sources:
        raise SystemExit("%s holds no computed number. The pages that do: %s" % (page, ", ".join(sources)))
    names = {k: v for k, v in marked(page).items() if not asked or k == asked or asked in v[0]}
    if not names:
        raise SystemExit("no computed number of %s reads %s" % (page, asked))
    for name, (number, before) in names.items():
        print("\n%s \033[1m%s\033[0m   [%s]" % (before, number, name) if sys.stdout.isatty() else "\n%s >%s<   [%s]" % (before, number, name))
        files = sources[page].get(name)
        if files is None:
            print("    not in docs/sources.json: python sources.py --build")
        elif not files:
            print("    no file of results: it follows from config.py and the modules of core/")
        for path in files or ():
            folder, run, what = command(path)
            print("    %s\n        %s%s\n%s" % (path, "cd %s && " % folder if folder else "", run, textwrap.fill(what, 100, initial_indent=" " * 8, subsequent_indent=" " * 8)))
            others = loaded(folder, run) if run.endswith(" headline") else []
            if others:
                print("        It reads %s in results/, which other stages of this run.py write." % ", ".join(others))


if __name__ == "__main__":
    for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ.setdefault(variable, "1")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    if sys.argv[1:2] == ["--build"]:
        build(sys.argv[2:])
    elif len(sys.argv) in (2, 3) and not sys.argv[1].startswith("-"):
        try:
            show(sys.argv[1], sys.argv[2] if len(sys.argv) == 3 else "")
        except BrokenPipeError:                                     # the reader of the output has seen enough, as head does
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    else:
        print(__doc__)
