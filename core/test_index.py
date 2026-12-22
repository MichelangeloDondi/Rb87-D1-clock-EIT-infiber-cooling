"""Test of INDEX.md, the index of the repository: its lists of the chapters and their pages, of the pages that answer common questions, of
the figures and tables and of the headings are those that core.pages.index_content generates from the current pages, and every link of it
leads to a page that exists."""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import pages                                                  # noqa: E402
from core.checks import report, finish                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, pages.INDEX)
problems = pages.check(path, *pages.index_content(ROOT))
report("INDEX.md lists the chapters, questions, figures, tables and headings of the current pages", not problems, "; ".join(problems))
with open(path, encoding="utf-8") as f:
    targets = {t.split("#")[0] for t in re.findall(r"\]\(([^)\s]+)\)", f.read()) if "://" not in t}
missing = sorted(t for t in targets if t and not os.path.exists(os.path.join(os.path.dirname(path), t)))
report("every link of INDEX.md leads to a page that exists", not missing, ", ".join(missing))
finish()
