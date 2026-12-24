"""The clouds in lattices of other wavelengths and powers and from other initial temperatures, many at once (chapters 28 and 29).

These are values of config.py, which the modules of core read when they load, so that every lattice and every start needs processes of its own. A script of a chapter calls enter() before it
loads core. farm() starts the script again for each of its jobs, workers at a time, with the lattice and the start of the job in the environment. Each of these processes follows one cloud
on one core (Serial), so that it builds the sites of its lattice once."""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

LATTICE, POWER, START, CASE, SHIFTS = "LATTICE_NM", "LATTICE_POWER_W", "START_UK", "LATTICE_CASE", "LATTICE_SHIFTS_NM"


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
    lattice the light shifts of another wavelength (shifts_of). The last line that a
    process prints is its output, and the lines before it are shown. The other jobs go on when one fails, and the failure is raised at the end"""
    folder, failed = os.path.dirname(os.path.abspath(script)), []

    def one(job):
        nm, power_W, start, inputs = job
        env = dict(os.environ, **{LATTICE: repr(float(nm)), POWER: repr(float(power_W)), CASE: json.dumps(inputs)})
        if start:
            env[START] = start
        if inputs.get("shifts_nm"):
            env[SHIFTS] = repr(float(inputs["shifts_nm"]))
        r = subprocess.run([sys.executable, os.path.abspath(script), stage], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, cwd=folder, env=env)
        lines = r.stdout.strip().splitlines()
        if r.returncode or not lines:
            failed.append("%s: %s" % (job, r.stderr.strip().splitlines()[-1:] or "no output"))
            print("FAILED " + failed[-1], flush=True)
            return None
        for text in lines[:-1]:
            print(text, flush=True)
        return json.loads(lines[-1])

    with ThreadPoolExecutor(workers) as pool:
        out = list(pool.map(one, jobs))
    if failed:
        raise RuntimeError("%d of %d jobs failed" % (len(failed), len(jobs)))
    return out
