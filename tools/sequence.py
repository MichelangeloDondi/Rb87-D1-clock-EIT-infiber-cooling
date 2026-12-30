"""The sequences of chapter 41 as tables for a control system (core/sequence.py):

    python tools/sequence.py                        the names of the sequences, with their phases and lengths
    python tools/sequence.py measurement_red        the table of one sequence
    python tools/sequence.py measurement_red run.csv        the same table as a file, as CSV or JSON by its ending
    python tools/sequence.py --self-test            the checks of every sequence"""
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")       # one BLAS thread, set before numpy loads: many threads are slower for these small matrices
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from core import sequence as S                                     # noqa: E402


def self_test():
    for name, make in S.ALL.items():
        s = make()
        faults = s.faults()
        print("%s the control system can play %s: %d events in %.4g ms%s" % ("FAIL" if faults else "PASS", name, len(s.rows()), 1e-3 * s.length_us, "".join("; " + f for f in faults[:3])))


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--self-test"]:
        self_test()
    elif not args:
        for name, make in S.ALL.items():
            s = make()
            print("%-20s %8.1f ms  %s" % (name, 1e-3 * s.length_us, ", ".join("%s %.4g ms" % (p.name, 1e-3 * p.length_us) for p in s.phases)))
    else:
        s = S.ALL[args[0]]()
        if len(args) > 1:
            s.write(args[1])
        else:
            for t, phase, e in s.rows():
                print("%14.1f us  %-26s %-32s %10.4g %-4s %s" % (t, phase, e.output, e.value, S.UNIT[e.output], "%s ramp of %g us" % (e.shape, e.ramp_us) if e.ramp_us else ""))
