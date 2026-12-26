"""The clouds in lattices of other wavelengths and powers and from other initial temperatures, many at once (chapters 28 and 29).

These are values of config.py, which the modules of core read when they load, so that every lattice and every start needs processes of its own. A script of a chapter calls enter() before it
loads core. farm() starts the script again for each of its jobs, workers at a time, with the lattice and the start of the job in the environment. Each of these processes follows one cloud
on one core (Serial), so that it builds the sites of its lattice once."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

LATTICE, POWER, START, CASE, SHIFTS, LINES, SCALAR = "LATTICE_NM", "LATTICE_POWER_W", "START_UK", "LATTICE_CASE", "LATTICE_SHIFTS_NM", "LATTICE_LINES", "LATTICE_SCALAR"


def enter(config):
    """gives config the wavelength (nm) and the power (W) of the lattice and the temperatures of the start (uK, radial/axial) that the environment of this process names"""
    if os.environ.get(LATTICE):
        config.TRAP_WAVELENGTH_NM = float(os.environ[LATTICE])
    if os.environ.get(POWER):
        config.TRAP_POWER_W = float(os.environ[POWER])
    if os.environ.get(START):
        config.STARTS = dict(config.STARTS, default=tuple(float(q) for q in os.environ[START].split("/")))
    if os.environ.get(SHIFTS):
        shifts_of(float(os.environ[SHIFTS]))
    if os.environ.get(LINES):
        lines_as(float(os.environ[LINES]))
    if os.environ.get(SCALAR):
        scalar_alone()


def scalar_alone():
    """leaves out the tensor part of the light shift of 5P3/2 in the lattice of this process"""
    from . import polarizability as PZ
    here = PZ.at()._replace(P32_tensor=0.0)
    PZ.at = lambda wavelength_nm=None: here


def lines_as(factor):
    """shifts and splits both D lines in the lattice of this process as in one that is factor times as deep, while its axial frequency stays"""
    from . import polarizability as PZ
    here = PZ.at()
    mixed = PZ.Alpha(here.S, *[here.S * (1 - factor * (1 - a / here.S)) for a in (here.P12, here.P32)], here.P32_tensor * factor)
    PZ.at = lambda wavelength_nm=None: mixed


def shifts_of(wavelength_nm):
    """gives the levels 5P in the lattice of this process the light shifts, relative to its depth, that they have in a lattice of another wavelength (nm)"""
    from . import polarizability as PZ
    there, here = PZ.at(wavelength_nm), PZ.at()
    mixed = PZ.Alpha(*[a * here.S / there.S for a in there])
    PZ.at = lambda wavelength_nm=None: mixed


def case():
    """the inputs of the job of this process"""
    return json.loads(os.environ[CASE])


class Serial:
    """takes the place of a pool of processes in a process that runs one job"""
    _processes = 1

    def map(self, function, jobs, chunksize=1):
        return [function(job) for job in jobs]


def farm(script, jobs, workers, stage="case"):
    """the outputs of the jobs, each (wavelength in nm, power in W, start as "200/30" or None, inputs that json writes), from processes of script that run the stage. The input shifts_nm gives a
    lattice the light shifts of another wavelength (shifts_of), and the input lines those of another depth (lines_as). The last line that a
    process prints is its output, and the lines before it are shown. The other jobs go on when one fails, and the failure is raised at the end.
    Several computers can share a stage: with keep.PART in the environment a process computes its part of the jobs, takes the stored parts of the others and stops the run where some are missing. The next run goes on from there"""
    from . import keep
    folder, failed, missing = os.path.dirname(os.path.abspath(script)), [], []
    mine, parts = (int(v) for v in os.environ.get(keep.PART, "0/1").split("/"))

    def one(job, other=False):
        nm, power_W, start, inputs = job
        env = dict(os.environ, **{LATTICE: repr(float(nm)), POWER: repr(float(power_W)), CASE: json.dumps(inputs)}, **({keep.READ: "1"} if other else {}))
        if start:
            env[START] = start
        if inputs.get("shifts_nm"):
            env[SHIFTS] = repr(float(inputs["shifts_nm"]))
        if inputs.get("lines"):
            env[LINES] = repr(float(inputs["lines"]))
        if inputs.get("scalar"):
            env[SCALAR] = "1"
        r = subprocess.run([sys.executable, os.path.abspath(script), stage], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=folder, env=env)
        lines = r.stdout.strip().splitlines()
        if other and r.returncode == keep.MISSING:
            missing.append(job)
            return None
        if r.returncode or not lines:
            failed.append("%s: %s" % (job, r.stderr.strip().splitlines()[-1:] or "no output"))
            print("FAILED " + failed[-1], flush=True)
            return None
        for text in lines[:-1] if not other else ():
            print(text, flush=True)
        return json.loads(lines[-1])

    out = [None] * len(jobs)
    with ThreadPoolExecutor(workers) as pool:
        own, others = list(range(mine, len(jobs), parts)), [i for i in range(len(jobs)) if i % parts != mine]
        for i, q in zip(own, pool.map(lambda i: one(jobs[i]), own)):
            out[i] = q
        for i, q in zip(others, pool.map(lambda i: one(jobs[i], True), others)):
            out[i] = q
    if missing and not failed:
        print("part %d of %d done, %d of %d jobs belong to other parts and are not stored yet" % (mine, parts, len(missing), len(jobs)), flush=True)
        raise SystemExit(0)
    if failed:
        raise RuntimeError("%d of %d jobs failed" % (len(failed), len(jobs)))
    return out
