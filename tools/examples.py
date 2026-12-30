"""The commands of docs/TESTING.md, each run once with simulate.py, the numbers of minimal.py, and the figures that set both beside the values of the study.

    python tools/examples.py run           images/examples.json, one command after the other (a minute or two each on eight processes)
    python tools/examples.py               the figures images/examples.png and images/minimal.png
    python tools/examples.py --self-test   the stored runs against the values of the study for the same cases"""
import json
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
STORE = os.path.join(ROOT, "images", "examples.json")
START = 0.617                                                      # <n> of the start at 100/15 uK
# the options of each command, and the configuration and the extinction ratio of the study for the same case (None where the study has no such case)
COMMANDS = (("", ("D2 clock, EOM", None)), ("--purity 10", ("D2 clock, EOM", 10.0)), ("--high-field", ("25 G", None)), ("--high-field --purity 10", ("25 G", 10.0)), ("--pair stretched", ("D2 stretched, EOM", None)),
            ("--pair stretched --purity 10", ("D2 stretched, EOM", 10.0)), ("--light aoms", ("D2 clock, AOMs", None)), ("--line D1", ("D1 clock, EOM", None)),
            ("--line D1 --pair stretched", ("D1 stretched, EOM", None)), ("--partners 1.4", ("D2 clock, EOM", 1.4)), ("--returned 0.25", None), ("--returned 0.25 --optimize", None), ("--aom 60 100 --optimize", None),
            ("--start 100 15", None), ("--power 1 --optimize", None), ("--field-error 200", None))


def study(case):
    """(<n>, its standard error) for a case of COMMANDS, from chapter 14"""
    from core import optimize as O
    name, dB = case
    folder = os.path.join(ROOT, "chapters", "14_polarization", "results")
    if dB == 1.4:
        r = next(r for r in O.load(folder, "occupied.json")["rows"] if r["name"] == name and r["partners"] == dB)
    elif name == "25 G":
        r = next(r for r in O.load(folder, "high_field.json")["rows"] if (r["tag"], r["R"], r["extinction_dB"]) == ("held", 0.5, dB))
    else:
        r = next(r for r in O.load(folder, "equal.json")["rows"] if r["name"] == name and r["extinction_dB"] == dB)
    return r["n_window"], r["sem_window"]


def smallest():
    """what minimal.py computes: the stationary <n> against the detuning, and the cooling at the optimum of chapter 1 from the colder start, which twelve axial levels hold, beside the model of the chapter"""
    import minimal
    from core import optimize as O, threelevel as T
    with open(os.path.join(ROOT, "chapters", "01_three_level", "results", "optimum.json"), encoding="utf-8") as f:
        chapter = json.load(f)
    s = chapter["refinement"]
    MHz, L = [15.0, 25.0, 40.0, 60.0, 100.0, 160.0, 250.0], minimal.liouvillian(s["Delta_MHz"], s["ratio"], s["delta_kHz"], s["placement"])
    times = [0.0, 100.0, 200.0, 500.0, 1000.0, 1500.0, 2000.0, 3000.0, 4000.0, 6000.0, 8000.0, 10000.0]
    return dict(detuning_MHz=MHz, stationary=[float(minimal.stationary(minimal.liouvillian(v, 0.003))) for v in MHz], limit=[(minimal.G / (8 * 3.141592653589793 * v)) ** 2 for v in MHz],
                times_us=times, cooling=[float(n) for n in minimal.cooling(L, START, times)],
                study_us=O.CURVE_TIMES_US.tolist(), study=[float(n) for n in T.Model().curve(T.Settings(s["Delta_MHz"], s["placement"], s["ratio"], s["delta_kHz"]), O.CURVE_TIMES_US, nbar=START)],
                at_the_optimum=float(minimal.stationary(L)), of_the_study=chapter["n_ss"])


def run():
    """the numbers of minimal.py, and every command of COMMANDS that images/examples.json does not hold yet"""
    done = json.load(open(STORE, encoding="utf-8")) if os.path.exists(STORE) else dict(commands={})
    done["minimal"] = smallest()
    for options, _ in COMMANDS:
        if options not in done["commands"]:
            said = subprocess.run([sys.executable, os.path.join(ROOT, "simulate.py")] + options.split(), capture_output=True, encoding="utf-8", check=True).stdout
            n, error, lost = re.search(r"cloud +<n> = (\S+) \+- (\S+) from.*\n +(\S+) percent", said).groups()
            done["commands"][options] = dict(estimate=float(re.search(r"estimate +<n> = (\S+)", said).group(1)), n=float(n), error=float(error), lost_percent=float(lost))
            print("%-32s %s" % (options, done["commands"][options]), flush=True)
        with open(STORE, "w", encoding="utf-8", newline="\n") as f:
            json.dump(done, f, indent=1)


def self_test():
    from core.checks import report, finish
    with open(STORE, encoding="utf-8") as f:
        stored = json.load(f)
    done, small = stored["commands"], stored["minimal"]
    report("minimal.py gives the stationary <n> of chapter 1", abs(small["at_the_optimum"] / small["of_the_study"] - 1) < 1e-3, "%.4e against %.4e" % (small["at_the_optimum"], small["of_the_study"]))
    report("images/examples.json holds every command of the page", set(done) == {o for o, _ in COMMANDS}, ", ".join(sorted(set(done) ^ {o for o, _ in COMMANDS})))
    for options, case in COMMANDS:
        if case and options in done:
            n, sem = study(case)
            away = (done[options]["n"] - n) / (done[options]["error"] ** 2 + sem ** 2) ** 0.5
            report("simulate.py %s agrees with the study" % options, abs(away) < 4, "%.2g against %.2g, %.1f standard errors" % (done[options]["n"], n, away))
    finish()


if __name__ == "__main__":
    if sys.argv[1:] == ["run"]:
        run()
    elif sys.argv[1:] == ["--self-test"]:
        self_test()
    else:
        from core import overview
        overview.examples_figure(ROOT)
        overview.minimal_figure(ROOT)
