"""Test of the README of the repository and of the pages of docs/: their tables and numbers are those generated from the results of the
chapters (core.pages.root_content), which the plots.py of every chapter rewrites; and of the numbers of DESIGN.md that come from the
results of chapter 7 (core.pages.design_content)."""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import pages, figures                                         # noqa: E402
from core.checks import report, finish                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for page, (blocks, values) in pages.root_content(ROOT).items():          # the README and the pages of docs/ with generated parts
    problems = pages.check(os.path.join(ROOT, page), blocks, values)
    report("the generated tables and numbers of %s are those of the results" % page, not problems, ", ".join(problems))
missing = pages.root_missing(ROOT)
report("every generated table and number of the README content is on one of its pages", not missing, ", ".join(missing))
problems = pages.check(os.path.join(ROOT, "docs", "DESIGN.md"), *pages.design_content(ROOT))
report("the numbers of DESIGN.md are those of the results of chapter 7 and of core.trap", not problems, "; ".join(problems))
parts, mixed = pages.PARTS, pages.PARTS[-1]                             # a part that mixes a chapter folder with planned chapters
pages.PARTS = parts[:-1] + ((mixed[0], mixed[1], ("10_trajectories",) + tuple(mixed[2])),)
try:
    pages.chapters_block(ROOT)
    refused = ""
except Exception as e:                                                  # noqa: BLE001, a failure of another kind is reported
    refused = "%s: %s" % (type(e).__name__, e)
finally:
    pages.PARTS = parts
report("the chapters of the README refuse a part that mixes chapter folders and planned chapters, and name it",
       refused.startswith("ValueError") and mixed[0] in refused, refused)
cff = open(os.path.join(ROOT, "CITATION.cff"), encoding="utf-8").read()   # the reference of the README is that of CITATION.cff
field = {k: re.search(r'^%s: "?(.*?)"?$' % k, cff, re.M).group(1) for k in ("title", "version", "date-released")}
readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
cited = re.search(r"^## Citation\n\n- (.*?)$", readme, re.M)
cited = cited.group(1).replace("⁸⁷", "87") if cited else ""
changelog = re.search(r"^## (\S+)", open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8").read(), re.M).group(1)
want = "*%s*, version %s (%s)" % (field["title"], field["version"], field["date-released"][:4])
report("the citation of the README gives the title, version and year of CITATION.cff, and the CHANGELOG opens on that version",
       want in cited and changelog == field["version"], "README: %r, CITATION.cff: %r, CHANGELOG: %s" % (cited[:120], want, changelog))
problems = figures.check_manifest(os.path.join(ROOT, "images"))
report("the figure of README.md was drawn from the current results", not problems, "; ".join(problems))
finish()
