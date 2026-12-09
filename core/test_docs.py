"""Tests of the pages of the repository: the mathematics is written in the forms that GitHub renders. Display equations are fenced math
blocks numbered with \\qquad (n), never $$ ... $$ or \\tag, inline mathematics is written $`...`$, and no spacing macro is used. And the
prose keeps the terms of the study: the acousto-optic frequency shift, the initial temperature (default, colder, hotter), the light shift of
the narrow dressed state; no padded contrast ("rather than", "not only", "not just"); and no reference to a chapter that does not exist.
The table of the atomic data that the pages quote states the constants the model uses."""
import os
import re
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core.checks import report, finish

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pages = [os.path.join(ROOT, f) for f in subprocess.run(["git", "ls-files", "*.md"], cwd=ROOT, capture_output=True, text=True).stdout.split()]
pages += [os.path.join(ROOT, f) for f in subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "*.md"], cwd=ROOT,
                                                        capture_output=True, text=True).stdout.split()]


def breaches(text):
    out = []
    if "$$" in text:
        out.append("$$ display math")
    if "\\tag" in text:
        out.append("\\tag")
    for macro in ("\\,", "\\;", "\\!"):
        if macro in text:
            out.append("spacing macro %s" % macro)
    outside = re.sub(r"```math\n.*?\n```", "", text, flags=re.S)
    outside = re.sub(r"\$`.*?`\$", "", outside)
    outside = re.sub(r"```.*?```", "", outside, flags=re.S)
    if "$" in outside:
        out.append("inline math not written as $`...`$")
    return out


LAST_CHAPTER = max(int(d[:2]) for d in os.listdir(ROOT) if re.match(r"\d\d_", d) and os.path.isdir(os.path.join(ROOT, d)))
BANNED = [(re.compile(p, re.I), why) for p, why in (
    (r"\brather than\b", "padded contrast"), (r"\bnot only\b", "padded contrast"), (r"\bnot just\b", "padded contrast"),
    (r"\bacoustic shift\b", "the acousto-optic frequency shift"), (r"\bacousto-optic shift\b", "the acousto-optic frequency shift"),
    (r"\bplacement\b", "the light shift of the narrow dressed state"),
    (r"\b(default|colder|hotter|each|every|three) starts?\b", "the initial temperature"))]


def term_breaches(text):
    """the banned expressions of a page, and its references to chapters beyond the last one"""
    text = re.sub(r"```.*?```|`[^`]*`|<!--.*?-->|\]\([^)]*\)", " ", text, flags=re.S)     # code, comments and link targets are not prose
    out = ["%s (%s)" % (m.group(0), why) for rx, why in BANNED for m in rx.finditer(text)]
    # a chapter, or a list or range of them ("chapters 8 to 10 and 14"), beyond the last one
    out += ["%s (no such chapter)" % m.group(0) for m in re.finditer(r"\b[Cc]hapters? \d+(?:(?:,| and| to| or|–)\s*\d+\b)*", text)
            if any(int(n) > LAST_CHAPTER for n in re.findall(r"\d+", m.group(0)))]
    return out


report("the breach finder catches $$, \\tag, spacing macros and bare $ math",
       len(breaches("$$a \\tag{1}$$ and $b\\,c$")) == 4 and not breaches("```math\na \\qquad (1)\n```\nand $`b`$"))
report("the term finder catches each banned expression and a chapter beyond the last, and passes the allowed ones",
       len(term_breaches("rather than; not only; not just; the acoustic shift; the acousto-optic shift; the placement; the default start; "
                         "three starts; Chapter %d includes them; chapters 8 to %d address it" % (LAST_CHAPTER + 5, LAST_CHAPTER + 2))) == 10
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
gi = table["nuclear spin I; nuclear g-factor g_I"].split(";")[1].strip()
if abs(float(re.sub(r"\(\d+\)", "", gi).replace(" ", "").replace("−", "-")) - K.G_I) > 1e-15:
    bad.append("g_I against G_I")
if "2.537 × 10⁻²⁹" not in table["reduced dipole matrix element ⟨J = 1/2‖er‖J′ = 1/2⟩"] or abs(K.D1["dipole_Cm"] - 2.537e-29) > 1e-33:
    bad.append("the D1 dipole as used")
report("the table of the atomic data quotes the constants of the model (mass, Γ, A(5P₁/₂), g-factors, g_I, dipole, polarizabilities)",
       not bad, "; ".join(bad))
for page in sorted(pages):
    with open(page, encoding="utf-8") as f:
        text = f.read()
    found = breaches(text)
    report("GitHub math in %s" % os.path.relpath(page, ROOT), not found, "; ".join(found))
    terms = term_breaches(text)
    report("terms of the study in %s" % os.path.relpath(page, ROOT), not terms, "; ".join(terms[:5]))
finish()
