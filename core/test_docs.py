"""Tests of the pages of the repository: the mathematics is written in the forms that GitHub renders. Display equations are fenced math
blocks numbered with \\qquad (n), never $$ ... $$ or \\tag, inline mathematics is written $`...`$, and no spacing macro is used. And the
prose keeps the terms of the study: the acousto-optic frequency shift, the initial temperature (default, colder, hotter), the light shift of
the narrow dressed state; no banned phrasing ("rather than", "not only", "not just"); and no reference to a chapter that does not exist.
The table of the atomic data that the pages quote states the constants the model uses, and every relative link of a page leads to a
file."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import re
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import places                                                 # noqa: E402
from core.checks import report, finish

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def git_files(*args):
    """the files that git lists, relative to the root; none where git is absent or the folder is not a repository"""
    try:
        r = subprocess.run(["git", "ls-files", *args], cwd=ROOT, capture_output=True, encoding="utf-8")
    except OSError:
        return []
    return r.stdout.split() if r.returncode == 0 else []


def files_on_disk():
    """in a copy without git, such as a ZIP file: every file outside the hidden folders and the virtual environments, relative to
    the root with / between folders, as git writes them"""
    found = []
    for d, dirs, names in os.walk(ROOT):
        dirs[:] = [x for x in dirs if not x.startswith(".") and not os.path.exists(os.path.join(d, x, "pyvenv.cfg"))]
        found += [os.path.relpath(os.path.join(d, n), ROOT).replace(os.sep, "/") for n in names]
    return sorted(found)


TRACKED = git_files()
UNTRACKED = git_files("--others", "--exclude-standard") if TRACKED else []
TRACKED, UNTRACKED = ([f for f in files if "/_plant_" not in f] for files in (TRACKED or files_on_disk(), UNTRACKED))          # core/test_chapters.py writes chapters of its own while it runs
pages = [os.path.join(ROOT, f) for f in TRACKED + UNTRACKED if f.endswith(".md")]
report("the pages are listed, README.md and docs/MEASUREMENT.md among them (%d pages)" % len(pages),
       {"README.md", "docs/MEASUREMENT.md"} <= set(TRACKED))

HELD = re.compile(r"<!--v:(\w+)-->\s*\?\s*<!--/v-->")                     # a generated value held as "?" until its result exists
held = []
for page in pages:
    with open(page, encoding="utf-8") as f:
        keys = HELD.findall(f.read())
    if keys:
        held.append("%s: %s" % (os.path.relpath(page, ROOT), ", ".join(keys)))
report("the placeholder finder catches a value held as a question mark and passes a number",
       bool(HELD.search("are <!--v:x-->?<!--/v--> percent")) and not HELD.search("are <!--v:x-->17<!--/v--> percent? Yes"))
report("no page shows a generated value held as a question mark", not held, "; ".join(held))


REFUSED = ("operatorname", "DeclareMathOperator", "newcommand", "renewcommand", "def", "href", "url", "class", "cssId", "style", "unicode",
           "require", "bbox", "html", "mathchoice", "label", "ref", "eqref")


def breaches(text):
    text = re.sub(r"```(?!math)\w*\n.*?```", "", text, flags=re.S)         # code, such as an example in LaTeX, is shown as it is written
    out = []
    if "$$" in text:
        out.append("$$ display math")
    if "\\tag" in text:
        out.append("\\tag")
    for macro in ("\\,", "\\;", "\\!"):
        if macro in text:
            out.append("spacing macro %s" % macro)
    # macros that the math renderer of GitHub refuses ("The following macros are not allowed"), or that it does not resolve
    for macro in REFUSED:
        if re.search(r"\\%s(?![A-Za-z])" % macro, text):
            out.append("macro \\%s, which GitHub refuses" % macro)
    outside = re.sub(r"```math\n.*?\n```", "", text, flags=re.S)
    outside = re.sub(r"\$`.*?`\$", "", outside)
    outside = re.sub(r"```.*?```", "", outside, flags=re.S)
    if "$" in outside:
        out.append("inline math not written as $`...`$")
    return out


# the last chapter of the tracked tree, which a tracked page may name; a page not yet tracked may also name the chapters on disk
LAST_CHAPTER = max([int(f.split("/")[1][:2]) for f in TRACKED if re.match(r"chapters/\d\d_[^/]+/", f)] or [0])
LAST_ON_DISK = max([LAST_CHAPTER] + [int(d[:2]) for d in places.numbered(ROOT)])
BANNED = [(re.compile(p, re.I), why) for p, why in (
    (r"\brather than\b", "banned phrasing"), (r"\bnot only\b", "banned phrasing"), (r"\bnot just\b", "banned phrasing"),
    (r"\binstead of\b", "banned phrasing"), (r"\bin a nutshell\b", "banned phrasing"), (r"\bbottom line\b", "banned phrasing"), (r"\bknobs?\b", "a parameter"), (r"\blevers?\b", "a parameter"), (r"\bsanity checks?\b", "a test"),
    (r"\bacoustic shift\b", "the acousto-optic frequency shift"), (r"\bacousto-optic shift\b", "the acousto-optic frequency shift"),
    (r"\bplacement\b", "the light shift of the narrow dressed state"),
    (r"\b(default|colder|hotter|each|every|three) starts?\b", "the initial temperature"))]


def term_breaches(text, last=LAST_CHAPTER):
    """the banned expressions of a page, and its references to chapters beyond the chapter last"""
    text = re.sub(r"```.*?```|`[^`]*`|<!--.*?-->|\]\([^)]*\)", " ", text, flags=re.S)     # code, comments and link targets are not prose
    out = ["%s (%s)" % (m.group(0), why) for rx, why in BANNED for m in rx.finditer(text)]
    # a chapter, or a list or range of them ("chapters 8 to 10 and 14"), beyond the last one
    out += ["%s (no such chapter)" % m.group(0) for m in re.finditer(r"\b[Cc]hapters? \d+(?:(?:,| and| to| or|–)\s*\d+\b)*", text)
            if any(int(n) > last for n in re.findall(r"\d+", m.group(0)))]
    return out


report("the breach finder catches $$, \\tag, spacing macros and bare $ math",
       len(breaches("$$a \\tag{1}$$ and $b\\,c$")) == 4 and not breaches("```math\na \\qquad (1)\n```\nand $`b`$"))
report("the breach finder catches a macro that GitHub refuses, and passes the allowed ones",
       len(breaches("```math\nS = -2\\operatorname{Im}A \\qquad (1)\n```")) == 1 and not breaches("```math\nS = -2\\mathrm{Im}[A] \\qquad (1)\n```"))
report("the term finder catches each banned expression and a chapter beyond the last, and passes the allowed ones",
       len(term_breaches("rather than; not only; not just; instead of; in a nutshell; the bottom line; a knob; two levers; a sanity check; the acoustic shift; the acousto-optic shift; the placement; the default start; "
                         "three starts; Chapter %d includes them; chapters 8 to %d address it" % (LAST_CHAPTER + 5, LAST_CHAPTER + 2))) == 16
       and not term_breaches("a displacement of the atom; each atom starts in |1,-1>; the acousto-optic frequency shift; chapter %d; "
                             "chapters 8 to %d and %d; `placement` in code" % (LAST_CHAPTER, LAST_CHAPTER, LAST_CHAPTER)))
# the table of the atomic data on the pages (core.constants.ATOMIC_DATA) quotes the values the model uses: each number of the table, its digits
# ungrouped, against the constant it states
from core import constants as K  # noqa: E402
table = {q: v for q, v, _ in K.ATOMIC_DATA}
expect = [("mass of ⁸⁷Rb", lambda: K.MASS / K.AMU, 1e-12),
          ("natural linewidth Γ/2π of 5P₁/₂", lambda: K.D1["gamma_MHz"], 1e-9),
          ("hyperfine constant A(5P₁/₂)", lambda: K.LEVELS["5P1/2"]["A_MHz"], 1e-9),
          ("scalar polarizability α(5S₁/₂) at 1064 nm", lambda: K.ALPHA_5S_1064, 1e-9),
          ("scalar polarizability α(5P₁/₂) at 1064 nm", lambda: round(K.ALPHA_5P12_1064), 1e-9)]
bad = []
for q, f, tol in expect:
    v = re.sub(r"\(\d+\)", "", table[q]).replace("−", "-")
    num = float(re.match(r"-?[\d ]+\.?[\d ]*", v).group(0).replace(" ", ""))
    if abs(num - f()) > tol * max(1.0, abs(f())):
        bad.append("%s: %s against %r" % (q, table[q], f()))
g = table["electronic g-factors g_J(5S₁/₂) and g_J(5P₁/₂)"].replace(" ", "").split("and")
if abs(float(re.sub(r"\(\d+\)", "", g[0])) - K.LEVELS["5S1/2"]["g_J"]) > 1e-12 or abs(float(g[1]) - K.LEVELS["5P1/2"]["g_J"]) > 1e-12:
    bad.append("g_J against LEVELS")
gi = table["nuclear g-factor g_I"].strip()
if abs(float(re.sub(r"\(\d+\)", "", gi).replace(" ", "").replace("−", "-")) - K.G_I) > 1e-15:
    bad.append("g_I against G_I")
if "2.537 × 10⁻²⁹" not in table["reduced dipole matrix element ⟨J = 1/2‖er‖J′ = 1/2⟩"] or abs(K.D1["dipole_Cm"] - 2.537e-29) > 1e-33:
    bad.append("the D1 dipole as used")
report("the table of the atomic data quotes the constants of the model (mass, Γ, A(5P₁/₂), g-factors, g_I, dipole, polarizabilities)",
       not bad, "; ".join(bad))
LINK = re.compile(r"\]\(([^)\s]+)\)|<img src=\"([^\"]+)\"")


def dead_links(text, page):
    """the relative links and images of a page, outside code, that lead to no file"""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`\n]*`", "", text)
    out = []
    for m in LINK.finditer(text):
        target = (m.group(1) or m.group(2)).split("#")[0]
        if target and "://" not in target and not target.startswith("mailto:") and \
                not os.path.exists(os.path.join(os.path.dirname(page), target)):
            out.append(target)
    return out


report("the link finder catches a link to a missing file and passes one to an existing file and a web address",
       dead_links("[a](missing/README.md) [b](core/pages.py) [c](https://x.org/a) <img src=\"none.png\">", os.path.join(ROOT, "x.md"))
       == ["missing/README.md", "none.png"])


def raw_lines(text):
    """the lines outside code blocks that begin with a comment and hold a link or an emphasis: GitHub takes such a line as HTML and shows its Markdown as typed"""
    out, code = [], False
    for number, line in enumerate(text.split("\n"), 1):
        if line.startswith("```"):
            code = not code
        if not code and re.match(r" {0,3}<!--.*?-->", line) and re.search(r"\]\([^)]+\)|\*\*", re.sub(r"<!--.*?-->", "", line)):
            out.append(number)
    return out


report("a line that begins with a comment and holds a link is caught, and one that begins with a word passes",
       raw_lines("<!--v:a-->See [b](c.md).<!--/v-->\nSee <!--v:a-->[b](c.md)<!--/v-->.\n<!-- begin x -->") == [1])
for page in sorted(pages):
    with open(page, encoding="utf-8") as f:
        text = f.read()
    if not page.startswith(os.path.join(ROOT, "notes")):
        dead = dead_links(text, page)
        report("relative links of %s" % os.path.relpath(page, ROOT), not dead, ", ".join(dead[:5]))
    raw = raw_lines(text)
    report("the Markdown of every line of %s renders" % os.path.relpath(page, ROOT), not raw, "lines %s" % raw[:5])
    found = breaches(text)
    report("GitHub math in %s" % os.path.relpath(page, ROOT), not found, "; ".join(found))
    terms = term_breaches(text, LAST_CHAPTER if os.path.relpath(page, ROOT).replace(os.sep, "/") in TRACKED else LAST_ON_DISK)
    report("terms of the study in %s" % os.path.relpath(page, ROOT), not terms, "; ".join(terms[:5]))
finish()
