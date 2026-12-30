"""Test of the rule of the prose (core/prose.py): each rule refuses a text that breaks it and passes one that keeps it, notation is not
counted as punctuation, and every page of the repository keeps the limits. The warnings of each page are counted and printed, since each is
weighed case by case and not refused."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import prose                                                  # noqa: E402
from core.checks import report, finish                                  # noqa: E402

rules = lambda text: [c[:2] for c in prose.check(text)[0]]
para = "Word " + " ".join(["word"] * 19) + ". "
report("a sentence of 41 words is over the limit, and one of 30 words passes",
       rules(" ".join(["word"] * 41) + ".") == [("limit", "words")] and rules(" ".join(["word"] * 30) + ".") == [])
report("a sentence of 31 words is a warning", rules(" ".join(["word"] * 31) + ".") == [("warning", "words")])
report("three commas are over the limit, and two are a warning",
       rules("It holds red, green, blue, gray and white.") == [("limit", "commas")] and rules("One, two, three.") == [("warning", "commas")])
report("commas of notation are not counted: kets, math, numbers, lists of numbers and of references, a publisher and year",
       rules("The atom in |1,-1⟩ and $x, y$ with 20,050 atoms at 0, 0.3, 1, 3 and 10 ms [1, 2] (Wiley, New York, 1992) cools.") == [])
report("an abbreviation does not end a sentence, and a figure number at its end does",
       len(prose.sentences(prose.clean("As in Fig. 3 the rate is high. It is shown in Fig. 7.1. The next one follows."))) == 3)
report("the title of a figure and the label of a table are not counted",
       rules("*__Fig. 7.1. The manifold, with its paths, and more.__ It is small.*") == [] and
       rules("*Table 7.1. The optima of chapters 6 and 7.*") == [])
report("401 words without a visual element are over the limit", rules(para * 20 + "One.") == [("limit", "gap")])
report("a figure, a table and a displayed equation each break a run",
       rules(para * 15 + "\n\n![x](a.png)\n\n" + para * 15) == [] and rules(para * 15 + "\n\n| a | b |\n|---|---|\n\n" + para * 15) == [] and
       rules(para * 15 + "\n\n```math\nx = y\n```\n\n" + para * 15) == [])
report("a sentence of 41 words inside a table cell is over the limit",
       rules("| a | b |\n|---|---|\n| x | " + " ".join(["word"] * 41) + ". |") == [("limit", "words")])
report("a bibliographic reference and a line of links are not sentences, and neither counts in a run",
       rules(para * 19 + "\n\n" + "- G. Morigi, J. Eschner, C. H. Keitel, Phys. Rev. Lett. 85, 4458 (2000).\n" * 9 + "\n" + "Contents: " + " · ".join(["one long title of a section"] * 9)) ==
       [("warning", "gap")] and
       rules("- G. Morigi, J. Eschner, C. H. Keitel, Phys. Rev. Lett. 85, 4458 (2000).") == [] and
       rules("Contents: " + " · ".join(["one long title of a section"] * 9)) == [])
report("items that hold links alone do not count in a run, and an item with a word beside its links does",
       rules("- [one long title of a chapter](a.md): [appendix](b.md) · [validation](c.md)\n" * 60) == [] and rules("- [one long title of a chapter](a.md) and [appendix](b.md)\n" * 60) == [("limit", "gap")])
warnings = 0
for page in prose.pages():
    with open(os.path.join(prose.ROOT, page), encoding="utf-8") as f:
        cases = prose.check(f.read())[0]
    over = [c for c in cases if c[0] == "limit"]
    warnings += len(cases) - len(over)
    report("%s keeps the limits of the prose" % page, not over,
           "; ".join("line %d: %s %d" % (c[2], c[1], c[3]) for c in over[:5]))
print("%d warnings in %d pages, each weighed case by case" % (warnings, len(prose.pages())))
finish()
