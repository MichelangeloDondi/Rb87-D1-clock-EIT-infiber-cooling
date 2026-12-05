"""The reporting of every test and check: one line PASS or FAIL per check, with its numbers, and an exit code of 1 if any failed."""
import sys

_results = []


def report(name, ok, detail=""):
    ok = bool(ok)
    _results.append(ok)
    print("%s %s%s" % ("PASS" if ok else "FAIL", name, (": " + detail) if detail else ""))
    return ok


def finish():
    sys.exit(0 if all(_results) else 1)
