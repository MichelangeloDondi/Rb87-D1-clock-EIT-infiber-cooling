"""Test of INDEX.md, the index of the repository: its lists of the chapters and their pages, of the pages that answer common questions and of
the figures are those that core.pages.index_content generates from the current pages, and every link of it
leads to a page that exists. And test of core/README.md, which names every module of core/."""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import pages                                                  # noqa: E402
from core.checks import report, finish                                  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
path = os.path.join(ROOT, pages.INDEX)
problems = pages.check(path, *pages.index_content(ROOT))
report("INDEX.md lists the chapters, questions and figures of the current pages", not problems, "; ".join(problems))
with open(path, encoding="utf-8") as f:
    targets = {t.split("#")[0] for t in re.findall(r"\]\(([^)\s]+)\)", f.read()) if "://" not in t}
missing = sorted(t for t in targets if t and not os.path.exists(os.path.join(os.path.dirname(path), t)))
report("every link of INDEX.md leads to a page that exists", not missing, ", ".join(missing))
here = os.path.join(ROOT, "core")
with open(os.path.join(here, "README.md"), encoding="utf-8") as f:
    named = set(re.findall(r"\]\((\w+\.py)\)", f.read()))
unnamed = sorted(n for n in os.listdir(here) if n.endswith(".py") and not n.startswith(("test_", "__")) and n not in named)
report("core/README.md names every module of core/", not unnamed, ", ".join(unnamed))
finish()
