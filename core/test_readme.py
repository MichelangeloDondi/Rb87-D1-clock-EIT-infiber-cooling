"""Test of the README of the repository and of the pages of docs/: their tables and numbers are those generated from the results of the
chapters (core.pages.root_content), which the plots.py of every chapter rewrites; and of the numbers of DESIGN.md that come from the
results of chapter 7 (core.pages.design_content)."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import figures, overview, pages, places                        # noqa: E402
from core.checks import report, finish                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for page, (blocks, values) in pages.root_content(ROOT).items():          # the README and the pages of docs/ with generated parts
    problems = pages.check(os.path.join(ROOT, page), blocks, values)
    report("the generated tables and numbers of %s are those of the results" % page, not problems, ", ".join(problems))
missing = pages.root_missing(ROOT)
report("every generated table and number of the README content is on one of its pages", not missing, ", ".join(missing))
problems = pages.check(os.path.join(ROOT, "docs", "DESIGN.md"), *pages.design_content(ROOT))
report("the numbers of DESIGN.md are those of the results of chapter 7 and of core.trap", not problems, "; ".join(problems))
listed = [c for _, _, chapters in pages.THEMES for c in chapters]           # every chapter folder stands in one theme, and every theme on the map
folders = [places.THEORY] + [c for c in places.numbered(ROOT) if os.path.exists(os.path.join(places.folder(ROOT, c), "README.md"))]
report("the themes of the map hold every chapter once", sorted(listed) == sorted(folders), ", ".join(sorted(set(listed) ^ set(folders))) or "%d chapters in %d themes" % (len(listed) - 1, len(pages.THEMES)))
bare = [c for c in listed if c != places.THEORY and not (c[3:] in overview.ICONS and c[3:] in overview.TITLES)]
report("every chapter has its drawing and its short title on the map", not bare, ", ".join(bare))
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
