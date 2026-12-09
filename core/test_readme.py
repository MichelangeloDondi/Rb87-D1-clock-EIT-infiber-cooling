"""Test of the README of the repository and of the pages of docs/: their tables and numbers are those generated from the results of the
chapters (core.pages.root_content), which the plots.py of every chapter rewrites; and of the numbers of DESIGN.md that come from the
results of chapter 7 (core.pages.design_content)."""
import os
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
problems = pages.check(os.path.join(ROOT, "DESIGN.md"), *pages.design_content(ROOT))
report("the numbers of DESIGN.md are those of the results of chapter 7 and of core.trap", not problems, "; ".join(problems))
problems = figures.check_manifest(os.path.join(ROOT, "images"))
report("the figure of README.md was drawn from the current results", not problems, "; ".join(problems))
finish()
