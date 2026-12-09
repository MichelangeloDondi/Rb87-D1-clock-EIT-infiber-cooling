"""Test of the README of the repository: its table of the optimum through the chapters is the one generated from the results of the
chapters (core.pages.headline_content), which the plots.py of every chapter rewrites; and of the numbers of DESIGN.md that come from the
results of chapter 7 (core.pages.design_content)."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import pages, figures                                         # noqa: E402
from core.checks import report, finish                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
problems = pages.check(os.path.join(ROOT, "README.md"), *pages.headline_content(ROOT))
report("the table of the optimum through the chapters in README.md is that of the results", not problems, "; ".join(problems))
problems = pages.check(os.path.join(ROOT, "DESIGN.md"), *pages.design_content(ROOT))
report("the numbers of DESIGN.md are those of the results of chapter 7 and of core.trap", not problems, "; ".join(problems))
problems = figures.check_manifest(os.path.join(ROOT, "images"))
report("the figure of README.md was drawn from the current results", not problems, "; ".join(problems))
finish()
