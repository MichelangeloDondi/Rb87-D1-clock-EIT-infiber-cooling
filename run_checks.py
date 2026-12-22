"""Every test and check of the study in one command:

    python run_checks.py          all of them
    python run_checks.py core     the tests of the shared code in core/ and the self-tests of the tools in tools/
    python run_checks.py theory   the checks of the theory, in the folder theory/
    python run_checks.py 01       the checks of the chapters whose folder starts with 01

The files run side by side, one on each core of the computer (CHECK_JOBS sets their number), and their results are printed in a fixed order.
Each test prints one line PASS or FAIL per check, with its numbers. A file that stops on an error prints the last lines of its traceback.
The command ends with the number of files (test files and chapters) that failed, and exits with 1 if there is any.
"""
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.abspath(__file__))
# one thread of linear algebra per process, as in run.py, so that a check never competes with a computation for every core. The tests
# write and read their output in UTF-8 on every system, Windows included, whose default encoding is that of the locale
ENV = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", VECLIB_MAXIMUM_THREADS="1", PYTHONIOENCODING="utf-8")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
TRACEBACK = 20          # the lines of stderr printed for a file that stops on an error
JOBS = int(os.environ.get("CHECK_JOBS", os.cpu_count() or 1))
only = sys.argv[1:]
tasks = []


def run(label, path, cwd, *args):
    tasks.append((label, path, cwd, args))


def result(task):
    """(whether the file failed, the lines to print) of one file, run in its own process"""
    label, path, cwd, args = task
    t = time.time()
    r = subprocess.run([sys.executable, path, *args], cwd=cwd, capture_output=True, encoding="utf-8", errors="replace", env=ENV)
    lines = [l for l in r.stdout.splitlines() if l.startswith(("PASS", "FAIL"))]
    bad = r.returncode != 0 or not lines or any(l.startswith("FAIL") for l in lines)
    out = ["%s %s (%.0f s)" % ("FAIL" if bad else "PASS", label, time.time() - t)] + ["    " + l for l in lines]
    if r.returncode != 0 and not any(l.startswith("FAIL") for l in lines):      # the end of the traceback of a file that stopped
        out += ["    " + l for l in (r.stderr.strip().splitlines() or ["no output"])[-TRACEBACK:]]
    return bad, out


core = os.path.join(ROOT, "core")
if not only or "core" in only:
    for name in sorted(f for f in os.listdir(core) if f.startswith("test_") and f.endswith(".py")):
        run("core/" + name, os.path.join(core, name), ROOT)
    tools = os.path.join(ROOT, "tools")
    for name in sorted(f for f in os.listdir(tools) if f.endswith(".py")):
        run("tools/" + name, os.path.join(tools, name), ROOT, "--self-test")
# the theory first, then the numbered chapters NN_name
for chapter in ["theory"] + sorted(d for d in os.listdir(ROOT) if d[:2].isdigit() and os.path.isdir(os.path.join(ROOT, d))):
    if only and not any(chapter.startswith(o) for o in only):
        continue
    if os.path.exists(os.path.join(ROOT, chapter, "checks.py")):
        run(chapter if chapter == "theory" else "chapter " + chapter, "checks.py", os.path.join(ROOT, chapter))
failed = 0
with ThreadPoolExecutor(max(1, JOBS)) as pool:
    for bad, out in pool.map(result, tasks):
        failed += bad
        print("\n".join(out), flush=True)
print("all checks passed" if not failed else "%d of %d files failed" % (failed, len(tasks)))
sys.exit(1 if failed else 0)
