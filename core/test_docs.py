"""Tests of the pages of the repository: the mathematics is written in the forms that GitHub renders. Display equations are fenced math
blocks numbered with \\qquad (n), never $$ ... $$ or \\tag, inline mathematics is written $`...`$, and no spacing macro is used."""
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


report("the breach finder catches $$, \\tag, spacing macros and bare $ math",
       len(breaches("$$a \\tag{1}$$ and $b\\,c$")) == 4 and not breaches("```math\na \\qquad (1)\n```\nand $`b`$"))
for page in sorted(pages):
    with open(page, encoding="utf-8") as f:
        found = breaches(f.read())
    report("GitHub math in %s" % os.path.relpath(page, ROOT), not found, "; ".join(found))
finish()
